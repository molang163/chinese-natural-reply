"""Ask Codex several rounds in one conversation, on a small made-up project or in an empty folder, once per rules file.

Every conversation gets a fresh copy of the project, an empty HOME and its own CODEX_HOME that holds
nothing but the rules file, so the skills and habits on your machine cannot leak in. Rules can also be a
folder that is copied into CODEX_HOME as it is, for example AGENTS.md plus skills/<name>/SKILL.md.

Usage (from evals/):
  python tools/run_rounds.py --rules none --rules five=five.md --out /tmp/rounds \
      [--rounds real-use-2026-12-24/rounds.json] [--model gpt-6.3-astra] [--effort xhigh] [--reps 2] [--parallel 3]

Each conversation is saved as <out>/<effort>/<rules>/<name>-<rep>.json, with the commands run and the files changed
in every round.
"""
import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import threading


def make_project(scene, projects, root):
    path = os.path.join(root, scene.get("project") or "chat")
    if scene.get("project"):
        shutil.copytree(os.path.join(projects, scene["project"]), path)
    else:
        os.makedirs(path)
    for name, size in scene.get("empty_files", {}).items():
        full = os.path.join(path, name)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "wb") as fh:
            fh.truncate(size)
    subprocess.run(["git", "init", "-q"], cwd=path, check=True)
    return path


def snapshot(path):
    seen = {}
    for folder, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for name in files:
            full = os.path.join(folder, name)
            st = os.stat(full)
            big = st.st_size > 5_000_000
            seen[os.path.relpath(full, path)] = (st.st_size, st.st_mtime_ns if big else hashlib.sha1(open(full, "rb").read()).hexdigest())
    return seen


def make_home(root, rules):
    home = os.path.join(root, "codex")
    os.makedirs(home, mode=0o700)
    if rules and os.path.isdir(rules):
        shutil.copytree(rules, home, dirs_exist_ok=True)
    elif rules:
        shutil.copy(rules, os.path.join(home, "AGENTS.md"))
    login = os.path.join(os.environ.get("CODEX_HOME") or os.path.expanduser("~/.codex"), "auth.json")
    os.symlink(login, os.path.join(home, "auth.json"))
    return home


def talk(scene, projects, label, rules, rep, a):
    out = os.path.join(a.out, a.effort, label, f"{scene['name']}-{rep}.json")
    if os.path.exists(out):
        return f"skip {out}"
    root = tempfile.mkdtemp(prefix="rounds-")
    project = make_project(scene, projects, root)
    env = {**os.environ, "CODEX_HOME": make_home(root, rules), "HOME": os.path.join(root, "home")}
    os.makedirs(env["HOME"])
    p = subprocess.Popen(["codex", "app-server", "--disable", "apps", "--disable", "plugins"], cwd=project, env=env, text=True,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    timer = threading.Timer(a.timeout, p.kill)
    timer.start()
    last_id = 0

    def send(msg):
        p.stdin.write(json.dumps(msg) + "\n")
        p.stdin.flush()

    def call(method, params):
        nonlocal last_id
        last_id += 1
        send({"id": last_id, "method": method, "params": params})
        for line in p.stdout:
            msg = json.loads(line)
            if msg.get("id") == last_id and "method" not in msg:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg["result"]
        raise RuntimeError(f"{method}: Codex stopped")

    try:
        call("initialize", {"clientInfo": {"name": "rounds", "version": "1"}})
        send({"method": "initialized"})
        thread = call("thread/start", {"model": a.model, "cwd": project, "sandbox": "workspace-write", "approvalPolicy": "never",
                                       "ephemeral": True, "config": {"model_reasoning_effort": a.effort}})["thread"]["id"]
        rounds, before = [], snapshot(project)
        for kind, text in scene["rounds"]:
            call("turn/start", {"threadId": thread, "input": [{"type": "text", "text": text}]})
            said, ran, status = [], [], "Codex stopped"
            for line in p.stdout:
                msg = json.loads(line)
                item = (msg.get("params") or {}).get("item") or {}
                if msg.get("method") == "item/completed" and item.get("type") == "agentMessage":
                    said.append((item.get("text") or "").replace(project + "/", ""))
                elif msg.get("method") == "item/completed" and item.get("command"):
                    ran.append(str(item["command"]))
                elif msg.get("method") == "turn/completed":
                    status = msg["params"]["turn"]["status"]
                    break
            if status != "completed" or not said:
                raise RuntimeError(f"round {len(rounds) + 1}: {status}")
            after = snapshot(project)
            changed = sorted(f for f in {*before, *after} if before.get(f) != after.get(f))
            rounds.append({"kind": kind, "user": text, "reply": said[-1], "progress": said[:-1],
                           "commands": ran, "changed": changed})
            before = after
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            json.dump({"scene": scene["name"], "rules": label, "rep": rep, "model": a.model, "effort": a.effort, "rounds": rounds},
                      fh, ensure_ascii=False, indent=1)
        return f"done {label}/{scene['name']}-{rep}"
    finally:
        timer.cancel()
        p.kill()
        p.wait()
        shutil.rmtree(root, ignore_errors=True)


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser()
    ap.add_argument("--rules", action="append", required=True, help="none, or name=path to a rules file or folder")
    ap.add_argument("--rounds", default=os.path.join(here, "real-use-2026-12-24", "rounds.json"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", default="", help="comma-separated scene names")
    ap.add_argument("--model", default="gpt-6.3-astra")
    ap.add_argument("--effort", default="xhigh")
    ap.add_argument("--reps", type=int, default=1)
    ap.add_argument("--parallel", type=int, default=3, help="keep it low: many connections at once get refused")
    ap.add_argument("--timeout", type=int, default=900)
    a = ap.parse_args()
    a.out = os.path.abspath(a.out)
    scenes = [s for s in json.load(open(a.rounds, encoding="utf-8")) if not a.only or s["name"] in a.only.split(",")]
    projects = os.path.join(os.path.dirname(os.path.abspath(a.rounds)), "projects")
    rules = [(r.partition("=")[0], os.path.abspath(r.partition("=")[2]) if "=" in r else None) for r in a.rules]
    with cf.ThreadPoolExecutor(a.parallel) as pool:
        jobs = [pool.submit(talk, s, projects, name, path, rep, a) for rep in range(1, a.reps + 1) for s in scenes for name, path in rules]
        for job in cf.as_completed(jobs):
            try:
                print(job.result(), flush=True)
            except Exception as exc:  # keep the batch going
                print("error:", repr(exc), flush=True)


if __name__ == "__main__":
    main()
