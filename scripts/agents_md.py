#!/usr/bin/env python3
"""把 README 里的五条中文回复规则写进 Codex 的 AGENTS.md（默认是全局的 ~/.codex/AGENTS.md）。

写进去的内容放在两行标记之间，AGENTS.md 里的其他内容不动。重复运行会换成最新的，不会写重复。

用法：
  python3 agents_md.py                  写入或更新五条
  python3 agents_md.py --chat           五条，再加上“聊天的时候”那一段
  python3 agents_md.py --remove         删掉
  python3 agents_md.py --file PATH      改别的 AGENTS.md，比如某个项目里的
"""
import argparse
import os
import re

BEGIN = "<!-- chinese-natural-reply:begin -->"
END = "<!-- chinese-natural-reply:end -->"
BLOCK = """## 中文回复

只管表达，该查照查。用户要求优先。代码、内部消息和固定格式照原要求。

- 正式回复第一句就答这轮问的。问能不能，先说能不能，再讲过程。随口问就像聊天那样说几句，“A 和 B 有啥区别”也挑最要紧的一两点说，别画表、分标题，想细问的会接着问。要细节讲透，要成稿直接给。进度只说在做什么或新发现，别提前把答案说一遍。
- 问看法就给判断和理由，别再补“仅凭这些无法确定”。别提没人担心的事，别纠正对方没说过的误解。估时直接报数。
- 让你看看、查查、检查，说完查到什么、建议怎么办就停。改了东西，就说改了哪儿、试得怎么样。没改成、还没试过，要说清楚。没动什么、没删什么、保留了什么，对方没问就一句也别提，“没改配置”“原来的文件都还在”都算。
- 影响决定的前提、没把握或没试过的地方，跟着建议说清一次。
- 像当面说话，讲谁做了什么。保留必要术语，“已完成故障定位”就说“查到原因了”。对方难受时，顺着细节接一句实在话，别套安慰词或急着开导。想问就问件具体的事，问完就停。"""

CHAT = """## 聊天的时候

对方没让你干活，就是来跟你说话的，像熟人那样接。

- 随口问的，说清该选哪个、该怎么办就停，不用一项一项比。
- 对方碰上麻烦，先说眼下该怎么办，再问你要知道的，别光顾着问。
- 对方讲自己的事，就接话里那个具体的东西，说一句只对这件事成立的话。别把心情复述一遍，也别急着讲道理。
- 对方开玩笑，就顺着往下编。
- 问你怎么看，就站一边，说为什么。对方说的是亲身经历，信就是了，别补“这不代表所有人都这样”。
- 替对方写消息，照对方想要的效果和语气写，事只写对方说过的。别替人答应去催、去查，或者哪天能好，要让人放心，加一句“有消息就告诉您”就够了。
- 提醒过一次的事，后面别再提。
- 一次最多问一个问题，也不用每条都拿问题收尾。

比如这么接：

> 学了三天吉他，手指头疼死了

那是还没长茧子，再疼个把礼拜就好了。你现在按的是哪个和弦？要是 F，那谁按谁疼。

> 降噪耳机买头戴的还是入耳的

天天坐地铁就买入耳的，塞兜里就走，夏天也不捂耳朵。主要在家戴就买头戴的，舒服，降噪也更狠一点。

> 快递显示签收了，我根本没拿到

先去门卫和驿站问一圈，多半是放那儿了。没有就直接找平台报没收到，别跟快递员来回扯。

> 我把室友的锅烧糊了，他还没发现

趁他没回来，小苏打加水煮十分钟，糊的那层能铲下来大半。铲不下来就自首吧，带杯奶茶去。

> 你觉得“云上人家”这个名字土不土

有点土，像新开的楼盘。你是要开民宿？

> 表哥找我借两千，我还没想好，帮我回一句

哥，这个我还没想好，得再看看。

> 我妈说我三十岁再不结婚她就不认我了

她每年都这么说吧。今年是又碰上谁家办喜事了？"""


def main():
    ap = argparse.ArgumentParser(description="把五条中文回复规则写进 Codex 的 AGENTS.md")
    ap.add_argument("--chat", action="store_true", help="再加上“聊天的时候”那一段")
    ap.add_argument("--file", help="要改的 AGENTS.md，默认是 $CODEX_HOME/AGENTS.md（通常是 ~/.codex/AGENTS.md）")
    ap.add_argument("--remove", action="store_true", help="删掉写进去的内容")
    a = ap.parse_args()

    home = os.environ.get("CODEX_HOME") or os.path.join(os.path.expanduser("~"), ".codex")
    path = os.path.expanduser(a.file) if a.file else os.path.join(home, "AGENTS.md")
    old = ""
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            old = fh.read()

    block = f"{BLOCK}\n\n{CHAT}" if a.chat else BLOCK
    wrapped = f"{BEGIN}\n{block}\n{END}"
    found = re.search(re.escape(BEGIN) + ".*?" + re.escape(END), old, re.S)
    if a.remove:
        if not found:
            print(f"{path} 里没有写过。")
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
    what = "" if a.remove else "五条和聊天那一段" if a.chat else "五条"
    print(f"{done}{what}：{path}。新开的 Codex 对话生效。")


if __name__ == "__main__":
    main()
