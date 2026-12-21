# Nature Review Pro · 多语言使用教程

**v1.0.0**　[下载技能 · Skill ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip)　·　[下载离线教程 · Offline HTML](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0-guide.html)　·　[README](README.md)

第一次使用可从[一句话快评](docs/usage/zh-CN.md#p01)开始。每个语言版本包含 8 节和 12 条可直接复制的指令。下载离线版后，用浏览器打开 HTML 文件即可切换语言、复制指令、阅读练习材料或打印当前语言版本。示例材料采用英文，便于对照不同语言的讲解。

Start with the [one-sentence exercise](docs/usage/en.md#p01). Each edition has eight sections and twelve ready-to-use prompts. Download the HTML and open it in a browser to switch languages, copy prompts, read the English practice files or print the selected edition. Running the skill itself requires a compatible environment.

| Language | 01 | 03 | 06 | 08 |
| --- | --- | --- | --- | --- |
| [简体中文](docs/usage/zh-CN.md) | [安装与试用](docs/usage/zh-CN.md#install) | [完整审读](docs/usage/zh-CN.md#review) | [回复与复核](docs/usage/zh-CN.md#response) | [常见问题](docs/usage/zh-CN.md#help) |
| [繁體中文](docs/usage/zh-TW.md) | [安裝與試用](docs/usage/zh-TW.md#install) | [完整審讀](docs/usage/zh-TW.md#review) | [回覆與複核](docs/usage/zh-TW.md#response) | [常見問題](docs/usage/zh-TW.md#help) |
| [English](docs/usage/en.md) | [First run](docs/usage/en.md#install) | [Full review](docs/usage/en.md#review) | [Replies and revisions](docs/usage/en.md#response) | [Troubleshooting](docs/usage/en.md#help) |
| [日本語](docs/usage/ja.md) | [初回の設定](docs/usage/ja.md#install) | [全体の査読](docs/usage/ja.md#review) | [回答と改訂](docs/usage/ja.md#response) | [よくある質問](docs/usage/ja.md#help) |
| [한국어](docs/usage/ko.md) | [설치와 첫 실행](docs/usage/ko.md#install) | [종합 심사](docs/usage/ko.md#review) | [답변과 수정](docs/usage/ko.md#response) | [문제 해결](docs/usage/ko.md#help) |
| [Español](docs/usage/es.md) | [Primer uso](docs/usage/es.md#install) | [Revisión completa](docs/usage/es.md#review) | [Respuestas y revisión](docs/usage/es.md#response) | [Solución de problemas](docs/usage/es.md#help) |
| [Français](docs/usage/fr.md) | [Premiers pas](docs/usage/fr.md#install) | [Relecture complète](docs/usage/fr.md#review) | [Réponse et révision](docs/usage/fr.md#response) | [Dépannage](docs/usage/fr.md#help) |
| [Deutsch](docs/usage/de.md) | [Erster Test](docs/usage/de.md#install) | [Begutachtung](docs/usage/de.md#review) | [Antwort und Prüfung](docs/usage/de.md#response) | [Fehlerbehebung](docs/usage/de.md#help) |
| [Português (Brasil)](docs/usage/pt-BR.md) | [Primeiro uso](docs/usage/pt-BR.md#install) | [Avaliação completa](docs/usage/pt-BR.md#review) | [Resposta e revisão](docs/usage/pt-BR.md#response) | [Solução de problemas](docs/usage/pt-BR.md#help) |

## 练习材料 · Practice files

这套虚构材料描述了学生自选参加工作坊与按时交作业的关系。先自行复算，再查看示例报告。模拟来信由教学案例编写，未涉及真实稿件或真实外审。

This fictional study compares on-time submission between students who chose to attend a workshop and those who did not. Try the calculation before reading the sample answers. All correspondence is illustrative.

| 步骤 · Step | 输入 · Read first | 输出 · Compare your result | 结构化记录 · Input for the script |
| --- | --- | --- | --- |
| 1　模拟审稿 · Review | [原稿 · Original](docs/examples/original.md) | [审稿报告 · Review](docs/examples/review-report.md) | [review.json](docs/examples/review.json) |
| 2　逐条回复 · Respond | [模拟来信 · Letter](docs/examples/comments.md) + [原稿 · Original](docs/examples/original.md) | [回复草案 · Draft response](docs/examples/response-report.md) | [response.json](docs/examples/response.json) |
| 3　修订复核 · Recheck | [模拟来信 · Letter](docs/examples/comments.md) + [原稿 · Original](docs/examples/original.md) + [修订稿 · Revision](docs/examples/revised.md) | [复核结果 · Revision check](docs/examples/recheck-report.md) | [recheck.json](docs/examples/recheck.json) |

<details>
<summary>核对练习答案 · Check your reasoning</summary>

- `42 ÷ 60 = 70%`，`30 ÷ 60 = 50%`。相差 20 个百分点。以 50% 为参照，`(70% − 50%) ÷ 50% = 40%`。学生自行选择是否参加，不能据此断定工作坊提高了提交率。
- 修订稿更正了摘要，结论仍有因果措辞。`C1.1` 已核实，`C1.2` 只解决了一部分。寄送回复前还要检查结论。
- The absolute difference is 20 percentage points. The relative difference is 40% with the nonattendees as the reference. Self-selection limits a causal interpretation.
- The revised abstract addresses `C1.1`. The conclusion still makes a causal claim, so `C1.2` is only partly addressed.

</details>

## 使用范围 · Scope

- 九种语言均提供完整教程。v1.0.0 报告脚本的固定栏目支持中文 `zh` 和英文 `en`。可另行指定解释和替换句的语言。
- All nine editions cover the same tasks. The v1.0.0 scripts use English (`en`) or Chinese (`zh`) headings. You can request commentary and replacement text in different languages.
- [技能安装包](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip)保留最初的 8 个技能文件。若要运行第 7 节的命令，请下载含练习材料的 [main 分支源代码](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip)。真实稿件和审稿信请保存在获准使用的非公开位置。
- The [skill ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) contains the original eight skill files. For section 7, use the [main branch source](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip), which includes the examples. Keep real submissions and correspondence in an approved private workspace.

[技能说明 · Skill](SKILL.md)　·　[报告格式 · Report format](references/output.md)　·　[Codex 技能文档 · Codex skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
