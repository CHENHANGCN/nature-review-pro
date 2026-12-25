# Nature Review Pro · 从模拟审稿到修订复核

[使用教程](../../USAGE.md) · [v1.1.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0.zip) · [离线版](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0-guide.html)

**简体中文** · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Español](es.md) · [Français](fr.md) · [Deutsch](de.md) · [Português (Brasil)](pt-BR.md)

用一组虚构数据试跑，再选择适合自己稿件的指令。初次使用只需完成前两节。已有审稿信的作者可直接看第 6 节。以下指令可单独复制，附件名请按实际文件替换。


[01 安装与试用](#install) · [02 准备材料](#prepare) · [03 完整审读](#review) · [04 专项核查](#checks) · [05 解读报告](#report) · [06 回复与复核](#response) · [07 脚本练习](#scripts) · [08 常见问题](#help)

<details>
<summary>指令索引 · 01–12</summary>

- [01 用一句摘要试跑](#p01)
- [02 原始研究](#p02)
- [03 叙述性综述](#p03)
- [04 系统综述或荟萃分析](#p04)
- [05 分母、百分比与单位](#p05)
- [06 图表单独阅读](#p06)
- [07 论断与引文是否匹配](#p07)
- [08 限定一个视角](#p08)
- [09 只落实已同意的修改](#p09)
- [10 起草逐条回复](#p10)
- [11 检查回复承诺是否落实](#p11)
- [12 分开准备外发稿与内部记录](#p12)

</details>

<a name="install"></a>

## 01　安装与第一次试用

1. 下载 [v1.1.0 安装包](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0.zip)，解压后保留整个 `nature-review-pro` 文件夹。按 [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) 选择一个安装位置。个人目录或项目目录任选其一。
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - 项目目录　`.agents/skills/nature-review-pro/SKILL.md`
2. 确认 `SKILL.md` 直接位于该文件夹下，旁边有 `agents`、`references` 和 `scripts`。已有 `~/.codex/skills` 或 `$CODEX_HOME/skills` 下的可用副本时，继续使用即可，避免装两份。
3. 在新对话中输入 `$nature-review-pro`。若列表中找不到，检查是否多套了一层同名目录，再重启 Codex。下面的试用无需附件，也无需运行 Python。

<a name="p01"></a>

### 01　用一句摘要试跑

```text
$nature-review-pro 请用中文在聊天中快评这句虚构摘要，不生成文件。
学生自选是否参加工作坊，参加组 42/60 人按时交作业，未参加组 30/60 人。
原句为 “The workshop increased on-time submission by 20%.” 请复算数字、
判断因果措辞是否成立，并给一句英文替换稿。
```

**如何判断结果是否合理**　两组按时提交率为 70% 和 50%，相差 20 个百分点。以 50% 为参照，相对差异为 40%。学生自行选择参加，原有学习动机也可能影响提交情况。仅凭这两组比例无法把差异归因于工作坊。

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　准备材料与选择任务

| 想解决的问题 | 建议提供 | 预期得到 |
| --- | --- | --- |
| 摘要或图注是否准确 | 原句、对应表格或原图及图注 | 指定范围内的判断和替换句 |
| 投稿前完整审稿 | 一份定稿、图表、补充材料、目标期刊要求（如有） | 模拟评审、核查记录、修订清单 |
| 回复已有意见 | 保留编号的来信、原稿、已有修改 | 逐条回复草案与待确认事项 |
| 复核返修稿 | 来信、原稿、修订稿、回复信（如有） | 每条意见的完成状态与证据位置 |

有多个版本时写清文件名和日期。首次独立审读时把历史意见单独存放。只在获准的工作环境中使用脱敏材料，勿把稿件、审稿信或个人数据放进公开仓库或 Issues。模拟意见不代表期刊决定。

聊天解释可指定语言。v1.1.0 的报告脚本仅支持中文 `zh` 和英文 `en` 两套固定标题。可要求中文解释、英文替换句，并指定报告模板语言。

<a name="review"></a>

## 03　按稿件类型做完整审读

默认三个视角分别关注证据与统计、原创贡献与替代解释、表达与图表。各方读同一版本，先固定各自意见，再核对和裁决。只有在隔离上下文中独立提出同一问题的至少两个视角才可形成共识。共用上下文时须说明这一点。单个视角发现的关键问题也值得优先处理。

<a name="p02"></a>

### 02　原始研究

```text
$nature-review-pro 请对所附原始研究做投稿前完整模拟评审。先说明研究设计、
独立分析单位和主结局，核查主要比较与结论是否一致。
分别列出最值得保留的贡献和最影响解释的缺口。保留原稿，输出中文 Word 和 Markdown 报告，
替换句沿用原稿语言。
```

<a name="p03"></a>

### 03　叙述性综述

```text
$nature-review-pro 请审读这篇叙述性综述。指出哪一段真正解释了研究间差异，
哪一段只在罗列文献。围绕核心论点各找一条直接证据和一条反例，找不到时写明范围。
给出一版重组后的段落提纲，保留阴性结果。
```

<a name="p04"></a>

### 04　系统综述或荟萃分析

```text
$nature-review-pro 请对照所附方案、筛选流程、纳入表和森林图，核对筛选人数或篇数、
重复队列、效应量方向和异质性解释。区分可复算项目、缺失材料和需要重新分析的项目。
没有底表时不要声称复现了模型。
```

<a name="checks"></a>

## 04　只查最容易出错的地方

<a name="p05"></a>

### 05　分母、百分比与单位

```text
$nature-review-pro 请逐项核对摘要、结果和表 1 中与主结论有关的数值。列出原值、分子、
分母、算式、舍入和单位，区分人数与观测次数。若分母改变，先查缺失数据和随访时点，
再判断是否矛盾。
```

<a name="p06"></a>

### 06　图表单独阅读

```text
$nature-review-pro 请先只看图 2 和图注，写下读者能直接读出的结论。再与方法和正文比对，
检查坐标、单位、组别、时间零点、误差线与箭头含义。分开列出需要重绘和仅需改图注的问题，
并给新版图注。
```

<a name="p07"></a>

### 07　论断与引文是否匹配

```text
$nature-review-pro 请选出最能改变结论的三处引用，逐条核对研究对象、比较、
终点与原文限定语。优先用我提供的全文。允许检索时只用公开标识符或非敏感关键词。
注明查到全文、摘要还是题录，并给出证据支持的最强措辞。
```

<a name="p08"></a>

### 08　限定一个视角

```text
$nature-review-pro 仅从跨学科读者视角审读标题、摘要和结论。指出最容易误解的一句，
说明误读会怎样改变主结论，给出最小改写。只在聊天中答复，不组织多视角评审。
```

<a name="report"></a>

## 05　从报告到修改稿

先看总评与首要修改，再追溯来源。打开[审稿示例](../examples/review-report.md)可见，`R1-M1` 是第一位模拟评审的主要意见，`A1` 记录复算，`A2` 确认措辞问题。`T1` 把 `R1-M1` 与 `A2` 合为一个修改任务。小写 `m` 表示次要意见。

| 标记 | 读法与下一步 |
| --- | --- |
| `P0` | 核心论证尚有障碍，先确认需要的证据或缩小结论。 |
| `P1` | 影响主要解释。示例中改一句话就属于这一级。 |
| `P2` | 局部用词、标注或版式问题。 |
| `checked / confirmed` | 分别表示核对相符、问题得到确认。 |
| `uncertain / missing` | 证据有歧义、材料不足。两者均应写明原因。 |

清单中 `pending` 为待处理，`drafted` 表示已有草稿。`check`、`partial`、`deferred` 分别表示待确认、部分解决、暂缓，都要写明还缺什么。`verified` 须有修订稿中的依据，`retained` 须说明保留原文的证据。

<a name="p09"></a>

### 09　只落实已同意的修改

```text
$nature-review-pro 请固定现有评审意见，只在新副本中落实我同意的 T1。原稿保持不变。
同步检查摘要、正文、结论和图表，列出改前、改后和位置。
凡需新增数据或作者判断的内容单列，保留未完成状态。
```

<a name="response"></a>

## 06　逐条回复与返修复核

用[虚构来信](../examples/comments.md)和[原稿](../examples/original.md)练习第 10 条，再加上[修订稿](../examples/revised.md)练习第 11 条。三个文件均为教学材料。实际回复时保留编辑、轮次、审稿人和原编号，独立保存真实来信。

<a name="p10"></a>

### 10　起草逐条回复

```text
$nature-review-pro 请按附件来信的顺序和编号逐条起草英文回复。
一条意见含多个问题时分别回应。区分已经核实的改动与计划中的行动，
标明修改位置或待补证据。另列中文作者确认清单，禁止虚构页码、行号或新增结果。
```

<a name="p11"></a>

### 11　检查回复承诺是否落实

```text
$nature-review-pro 请对照来信、原稿和修订稿，逐条注明已解决、部分解决、未解决或待确认，
给出修订稿位置和仍有冲突的原句。特别检查摘要改后，结论和图注是否同步。若缺初稿，
只判断现稿覆盖范围。
```

对照[回复草案](../examples/response-report.md)和[复核报告](../examples/recheck-report.md)。`C1.1` 要求摘要补全数字，已核实。`C1.2` 要求全文收敛因果措辞，结论仍写着 “increased”，因此只解决了一部分。

<a name="p12"></a>

### 12　分开准备外发稿与内部记录

```text
$nature-review-pro 请只把有证据的改动写进致编辑的简短信和逐条回复草稿，沿用来信语言，
保留尚有异议的理由。把内部优先级、任务表和待确认项另存给作者，
提醒我哪些问题仍妨碍寄送。不要署名、发送或投稿。
```

<a name="scripts"></a>

## 07　用示例记录生成报告（可选）

一般用户在对话中提供材料即可。若要复现示例，请从 [main 分支源代码](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip) 解压后的仓库根目录运行下列命令。安装包只含技能，教学文件位于仓库的 `docs/examples`。使用 Python 3.9 或以上版本，必要时将 `python` 换为 `python3`。前三条只用标准库，后两条需要 `python-docx`。

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

首条校验结构，第二条导出 Markdown，第三条校验回复。后两条分别生成同名 Word 与 Markdown。`--revised` 指向已实际核对的修订稿。脚本只检查文件存在、非空及记录结构，内容需由审读者核实。示例使用内嵌 `reviews`，不要再传 `--review`。真实记录保存在公开仓库之外。

<a name="help"></a>

## 08　常见问题与交付前检查

- **找不到 Word 文件。** 在运行脚本的同一环境中执行 `python -m pip install python-docx`，或先用 `--md-only` 配合 `.md` 输出。
- **输出文件已存在。** 换一个新文件名，同时检查同名 `.md` 和 `.docx`。脚本会保护已有文件。
- **出现 `No disposition`。** 按提示检查 `tasks[].refs`，让每条评审意见、来信条目和已确认问题都有处置记录。
- **只收到摘要或无法看到图片。** 缩小评估范围，列明待补原图、表格或原文，避免把材料缺失误判为研究缺陷。
- **寄送前。** 重新打开最终文件，逐项核对数字、引文、图表、分页与修改位置。确认每一项完成声明都有依据，清除内部批注，最后由作者决定是否寄送。

---

[目录](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
