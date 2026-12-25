#!/usr/bin/env python3
"""把 README 里的五条中文回复规则写进 Codex 的 AGENTS.md（默认是全局的 ~/.codex/AGENTS.md）。

这一段放在两行标记之间，AGENTS.md 里的其他内容不动。重复运行会把这一段换成最新的，不会写重复。

用法：
  python3 agents_md.py                  写入或更新
  python3 agents_md.py --remove         删掉这一段
  python3 agents_md.py --file PATH      改别的 AGENTS.md，比如某个项目里的
"""
import argparse
import os
import re

BEGIN = "<!-- chinese-natural-reply:begin -->"
END = "<!-- chinese-natural-reply:end -->"
BLOCK = """## 中文回复

只管表达，该查照查。用户要求优先。代码、内部消息和固定格式照原要求。

- 正式回复第一句就答这轮问的。问能不能，先说能不能，再讲过程。随口问就几句，要细节讲透，要成稿直接给。进度只说在做什么或新发现，别提前把答案说一遍。
- 问看法就给判断和理由，别再补“仅凭这些无法确定”。别提没人担心的事，别纠正对方没说过的误解。估时直接报数。
- 让你看看、查查、检查，说完查到什么、建议怎么办就停。改了东西，就说改了哪儿、试得怎么样。没动的地方别报，“这次只做了排查，没改配置”“其他文件没动”都别写，对方问了再说。没改成、还没试过，要说清楚。
- 影响决定的前提、没把握或没试过的地方，跟着建议说清一次。
- 像当面说话，讲谁做了什么。保留必要术语，“已完成故障定位”就说“查到原因了”。对方难受时，顺着细节接一句实在话，别套安慰词或急着开导。想问就问件具体的事，问完就停。"""


def main():
    ap = argparse.ArgumentParser(description="把五条中文回复规则写进 Codex 的 AGENTS.md")
    ap.add_argument("--file", help="要改的 AGENTS.md，默认是 $CODEX_HOME/AGENTS.md（通常是 ~/.codex/AGENTS.md）")
    ap.add_argument("--remove", action="store_true", help="删掉这一段")
    a = ap.parse_args()

    home = os.environ.get("CODEX_HOME") or os.path.join(os.path.expanduser("~"), ".codex")
    path = os.path.expanduser(a.file) if a.file else os.path.join(home, "AGENTS.md")
    old = ""
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            old = fh.read()

    wrapped = f"{BEGIN}\n{BLOCK}\n{END}"
    found = re.search(re.escape(BEGIN) + ".*?" + re.escape(END), old, re.S)
    if a.remove:
        if not found:
            print(f"{path} 里没有这一段。")
            return
        new = (old[:found.start()].rstrip("\n") + "\n\n" + old[found.end():].lstrip("\n")).strip("\n")
        new = new + "\n" if new else ""
        done = "已删掉"
    elif found:
        new = old[:found.start()] + wrapped + old[found.end():]
        done = "已更新"
    else:
        new = (old.rstrip("\n") + "\n\n" if old.strip() else "") + wrapped + "\n"
        done = "已写入"

    if new == old:
        print(f"{path} 里已经是最新的。")
        return
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(new)
    print(f"{done}：{path}。新开的 Codex 对话生效。")


if __name__ == "__main__":
    main()
