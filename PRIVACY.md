# 隐私说明

中文自然回应（chinese-natural-reply）是写给 AI 的说话规则，就是几段文字，写进 `AGENTS.md` 或者当 skill 装都行。

- 它不收集、不保存、不上传任何数据。
- 规则本身只是文字，不联网，也不会自己运行程序。
- 仓库里有一个可选的小脚本 [agents_md.py](scripts/agents_md.py)，你自己运行它才会起作用。它只在你电脑上的 `AGENTS.md` 里写入、更新或删掉这份规则，不联网。
- `evals/tools` 里的脚本是作者测试时用的，安装和使用都用不到。
- 你和 AI 的对话怎么处理，由你使用的 AI 产品（比如 Codex）自己的隐私政策决定，跟这份规则无关。

有问题请在 [GitHub Issues](https://github.com/molang163/chinese-natural-reply/issues) 留言。
