# 中文自然回应 · chinese-natural-reply

GPT-6.3 Astra 更新后，我又测了一遍自己写的 skill，最后把它卸载了。

当初写它，是想让 GPT 聊天时少念几句免责声明。如今，**我只在 Codex 的 `AGENTS.md` 里留了四条规则。**

[完整版](#安装完整版)仍然可以安装，但我已经不再推荐了。

## 安装

把下面这段话复制给你的 AI 助手。装过完整版的也用这一段。

```text
请打开 https://github.com/molang163/chinese-natural-reply
把 README 里的“四条中文回复规则”原样写进 Codex 的全局 AGENTS.md。
如果已有本项目的旧规则，只替换那一段，其他内容不动。
不要安装 skill。如果已安装 chinese-natural-reply，请在 Codex 里停用它。
```

<details>
<summary>四条中文回复规则</summary>

手动安装的话，把这段复制到 `~/.codex/AGENTS.md`，再新开一个 Codex 对话。已有本项目的规则就替换那一段，项目约定和其他习惯照旧。

```markdown
## 中文回复

只管表达，该查照查。用户要求优先。代码、内部消息和固定格式照原要求。

- 正式回复第一句就答这轮问的。问能不能，先说能不能，再讲过程。随口问就几句，要细节讲透，要成稿直接给。进度只说在做什么或新发现，别提前把答案说一遍。
- 问看法就给判断和理由，别再补“仅凭这些无法确定”。问原因或建议，别报备“没改文件”。别提没人担心的事，别纠正对方没说过的误解。估时直接报数。
- 影响决定的前提、没把握或没试过的地方，跟着建议说清一次。
- 像当面说话，讲谁做了什么。保留必要术语，“已完成故障定位”就说“查到原因了”。对方难受时，顺着细节接一句实在话，别套安慰词或急着开导。想问就问件具体的事，问完就停。
```

如果以前用过本仓库的脚本，旧规则在 `<!-- chinese-natural-reply:begin -->` 和 `<!-- chinese-natural-reply:end -->` 之间。换成四条时，连同标记一起替换，再按原来的安装方式停用或卸载这个 skill。

</details>

## 写在后面

<details>
<summary>差一点就把仓库归档了</summary>

当初写这个 skill，是因为和GPT聊天非常的操蛋和想死。

比如有次我拿了句文案问它，更像人写的还是 AI 写的？它开头就说“仅凭这一句不能确定作者”。拆完句子、分析完语气，最后还要加粗提醒我一遍，“不能据此认定它由 AI 生成”。

这种事情你不说我也知道。而且我就仅仅是问一下，我也没说我要据此认定啊。

后来我把那两个月的聊天记录翻了一遍，把那些让我忍不住想回一句“这谁问你了”的地方挑出来，一条条写成了规则。

等 GPT-6.3 Astra 出来，我又拿了句文案让它猜。这次没装 skill，它开头和结尾是这么说的。

> 我押 **AI 写的，六四开。** 😄
>
> ……
>
> 所以，揭晓一下？👀

这他妈还是GPT吗，你他妈被谁夺舍了。我会这样想。

后来我把装了 skill 和没装的回答打乱，遮住名字，自己挑。选得最多的一项居然是“两边都行”。

在日常场景装和不装，对我来说差别已经很小了。我连给这个仓库的告别信都写好了。

结果换到日常的工作场景，我只问了一句“你看看现在这个设计，最值得先改的地方是哪儿？”

它分析完表结构，讲完怎么迁移，末尾又来了一句。

> 我目前只做了只读检查，没有修改数据库或代码。

好，GPT还是GPT。😂

所以仓库先不归档。我自己日常用的，就剩开头那四条规则。

</details>

<details>
<summary>四条管什么</summary>

我想让 GPT 聊天时少念免责声明，干活时又能把哪些地方还没试过说清楚。

我后来想明白了，朋友跟我打赌，顺口说句“说不定我猜错了”，我完全不介意。聊到一半突然开始念免责声明，才扫兴。

有时恰恰是那句“还没试”最要紧。比如同事问导入成绩的 bug 修好了没，四条版给了这么一句。

> 还不确定，我在测试库里导了份小表没问题，之前出问题的整年级那份还没跑。

再比如，要跟店主解释“订单打印链路已完成模拟环境验证，门店侧真机适配因设备到货延迟尚未开展”，它会写成这样。

> 我们模拟打印订单时没发现问题，但店里的打印机还没到货，暂时没法调试和试打。

</details>

<details>
<summary>四条和完整版，差在哪儿？</summary>

拿毕业合照这道题来说，两个版本是这么接的。

> 我在宿舍帮大家拍了好多合照，毕业的时候翻相册才发现，里面好像都没我。

**四条版**

> 毕业的时候才发现，心里会有点空吧。
>
> 那些照片里，你可能连当时大家在笑什么都还记得。可你也想看看，那时候自己和他们一起笑的样子。

**完整版**

> 毕业了才发现这件事，心里会有点酸吧。
>
> 照片里，大家望向镜头的时候，其实都在看你。
>
> 可你也想留一张自己跟大家挤在一起，笑得乱七八糟的照片啊。

有时候，差别就在中间那一句。

</details>

<details>
<summary>GPT-6.3 Astra 实测</summary>

2026 年 12 月，用 Codex CLI `0.177.4`，同样的 26 个场景，每组 29 轮，统一用 `max` 档。四条和六条都只写进 `AGENTS.md`，完整版用仓库里的 v1.0.4 skill 加配套六条。

| 测试方式 | 正文长度中位数 | 连进度消息一起算 |
|---|---:|---:|
| 只用四条 | 76 个字符 | 82 个字符 |
| 只用六条 | 72 个字符 | 72 个字符 |
| 完整版＋六条 | 64 个字符 | 116 个字符 |

完整版的正文最短，但第一次用技能时，Codex 常会先说一句“我会用这个技能……”。有时候我只想让它帮我回条微信，光这句开场白就快赶上微信本身了。

查数据库设计、周记人数、字幕和周报时，我只问出了什么问题或该怎么改。四条版的 7 次回答里，没再主动补一句“没有修改文件”。我追问它有没有动原文件，它也照实答了。

其中三道题，每种写法各跑了三遍。

- **问能不能用。** 名册导入在演示时通过了，教务实际用的年级表却超时。四条版三次都先说暂时不能用，也都保留了谁来修、哪天再试。
- **问读起来像谁写的。** 四条版三次都停在具体的判断和理由上，没再补一段作者鉴定声明。
- **说自己搞砸了。** 问完发生了什么，六条版三次都多接了一句“愿意跟我说说吗”之类的话，四条版有一次，完整版三次都停在了问题上。这道题跟完整版里的例子比较像。

这些是按我自己的口味挑的场景。字数能看出要读多少，哪句更好，还是得看你喜欢怎么聊。

</details>

<details>
<summary>以前的测试</summary>

最早我用 Claude Code 把自己的偏好整理成了 [SKILL.md](skills/chinese-natural-reply/SKILL.md)。后来又拿 [16 道日常题](evals/prompts.json)，把不同版本的回答打乱，按同一份[评分标准](evals/rubric.md)做盲评。

| 测试 | 记录 |
|---|---|
| 2026 年 10 月 · GPT-6.1 Sol 和同类项目 | [各版回答](evals/answers) · [盲评记录](evals/judging) |
| 2026 年 10 月 · 加上 AGENTS.md 后重跑三遍 | [回答和打分](evals/rerun-2026-10-13) |
| 2026 年 11 月 · GPT-6.2 Sol 和 Astra | [回答和双评委打分](evals/gpt-6.2-2026-11-18) |

</details>

## 安装完整版

<details>
<summary>v1.0.4 安装、更新和卸载</summary>

完整版的配套脚本写入的是六条规则。已经用了四条的话，别把两份叠在一起。

把这段话发给 Codex。

```text
请安装 https://github.com/molang163/chinese-natural-reply 的完整版 skill，
把配套六条写进 Codex 的全局 AGENTS.md。如果已有本项目的四条或旧版六条，
就替换那一段，保留其他内容。
```

**自己安装、更新或移除**

用 Codex 插件安装。

```bash
codex plugin marketplace add molang163/chinese-natural-reply
codex plugin add chinese-natural-reply@molang163
```

也可以用 [skills.sh](https://skills.sh/) 安装，二选一即可。

```bash
npx skills add molang163/chinese-natural-reply --agent codex --global
```

要配合六条使用，先看看[写入脚本](skills/chinese-natural-reply/scripts/agents_md.py)。它会更新自己加过标记的部分。如果之前手动贴过四条，先移除那一段。

```bash
curl -fsSL https://raw.githubusercontent.com/molang163/chinese-natural-reply/main/skills/chinese-natural-reply/scripts/agents_md.py | python3 -
```

撤掉脚本写入的六条。

```bash
curl -fsSL https://raw.githubusercontent.com/molang163/chinese-natural-reply/main/skills/chinese-natural-reply/scripts/agents_md.py | python3 - --remove
```

用 Codex 插件安装的，可以这样卸载。

```bash
codex plugin remove chinese-natural-reply@molang163
```

用其他方式安装的，请通过原来的工具卸载。改完后新开一个对话。

</details>

[旧版 README 和详细对比](https://github.com/molang163/chinese-natural-reply/blob/10ef8edbe55a758bfb47185ccae149e688f8af7b/README.md) · [隐私说明](PRIVACY.md) · [MIT 许可](LICENSE)
