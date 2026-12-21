# Nature Review Pro · Nature 综合审稿

面向科研作者的 Codex 技能，可用于投稿前模拟审稿、起草逐条回复和复核修订稿。报告将每条意见对应到稿件位置、证据、建议改法和验收条件，便于作者决定先改什么。

[下载 v1.0.0 安装包](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) · [技能说明](SKILL.md) · [English](#english)

## 安装

下载上方 ZIP 并解压，将整个 `nature-review-pro` 文件夹放入 Codex 的 `skills` 目录。使用默认目录时，请确认文件路径如下。

- Windows　`%USERPROFILE%\.codex\skills\nature-review-pro\SKILL.md`
- macOS / Linux　`~/.codex/skills/nature-review-pro/SKILL.md`

如果已设置 `CODEX_HOME`，请使用该目录下的 `skills` 文件夹。完成后重新启动 Codex，在新对话中输入 `$nature-review-pro` 并提供材料。

## 使用示例

**投稿前审读**

> $nature-review-pro 请审读所附英文稿和图表。用中文报告最影响结论的问题，核对摘要与表格中的数字，给出可直接替换的英文句子。请保留原稿，输出 Word 和 Markdown。

**逐条回复**

> $nature-review-pro 请按所附审稿信的原编号起草英文回复。标明哪些修改已经能从修订稿核实，哪些还需要作者补充材料。

**复核修订稿**

> $nature-review-pro 请对照原稿、审稿信和修订稿复核每条意见，重点检查摘要、正文和图注是否同步更新。

完整审读默认从证据与推断、原创贡献与替代解释、表达与图表三个角度展开。只有各视角在独立上下文中完成时，报告才会标注独立评审共识。也可只提交一段摘要或一张图，指定局部审读。

## 报告与核查

| 文件 | 用途 |
| --- | --- |
| [独立审读](references/reviewer.md) | 评审侧重、意见编号与记录示例 |
| [核对与裁决](references/adjudication.md) | 核对证据、复算数值和处理分歧 |
| [逐条回复与复核](references/response.md) | 对照来信、修改位置和完成状态 |
| [报告格式与运行示例](references/output.md) | 从结构化记录生成 Word 和 Markdown |

报告脚本需要 Python 3.9 或更高版本。校验和 Markdown 导出只使用标准库。导出 Word 还需要在运行脚本的 Python 环境中安装 `python-docx`。

```shell
python -m pip install python-docx
```

脚本负责校验记录和生成文件，科学判断与关键引文仍需人工核实。请勿将未公开稿件或个人信息提交到本公开仓库或 Issues。

本项目独立开发，与 Nature 期刊及其出版方无隶属关系。模拟评审仅供作者参考，不能预测录用结果。

## English

Nature Review Pro is a Codex skill for mock peer review, point-by-point responses and revision checks. It links each concern to a manuscript location, an action and a way to verify the change.

Download the [v1.0.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip), extract the `nature-review-pro` folder into `~/.codex/skills/` or `$CODEX_HOME/skills/`, then restart Codex. Attach your materials in a new conversation and try this prompt.

> $nature-review-pro Review this manuscript and its figures. Check the main claims against the reported results, flag any evidence you could not verify, and suggest replacement wording in order of priority. Write the report in English.

The report scripts use Python 3.9+. Word export also requires `python-docx`. Keep unpublished materials out of this public repository and its issues. This independent project has no journal affiliation and provides simulated feedback only.
