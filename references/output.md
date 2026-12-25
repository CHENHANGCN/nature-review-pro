# 用同一份记录生成报告

在当前项目的临时工作目录组织 UTF-8 JSON。复用评审原文，避免手抄。用技能目录中的 `scripts/report.py` 构建，不把中间 JSON、原稿或图件存回技能目录。用户只要聊天快评时无需生成文件。

## 完整审稿

用以下形状表达已形成的主评判断。这里只演示有一条可通过文字解决的主要问题，编号必须替换为实际评审的 ID。

```json
{
  "mode": "review",
  "language": "zh",
  "title": "稿件标题及版本",
  "setup": "isolated",
  "scope": "审阅了哪些正文、附件和图表",
  "impact": "major",
  "assessment": "稿件的具体贡献和支持判断的关键结果",
  "first": "应优先做的修改及原因",
  "consensus": [],
  "ruling": "不同意见如何取舍及证据",
  "audit": [
    {"id":"A1","status":"checked","where":"表 1 与结果段","detail":"干预组完成随访 43/50（86%），对照组 36/50（72%）。"}
  ],
  "tasks": [
    {"id":"T1","refs":["R1-M1"],"priority":"P1","kind":"text","status":"drafted",
     "target":"摘要结果","action":"把模糊趋势改成表 1 中两组的实际完成率。",
     "check":"组别顺序和百分比与表 1 一致。","replacement":"干预组和对照组的随访完成率分别为86%和72%。"}
  ]
}
```

- `language` 取 `zh` 或 `en`。每份 [评审文件](reviewer.md) 用一个 `--review` 传入，或将对象放入 `reviews` 数组。单份设 `single`，确实隔离时设 `isolated`，其余设 `shared`。`consensus` 可空，非空项为 `{"refs":["R1-M1","R2-m1"],"finding":"对同一问题的共同判断"}`。`ruling` 可选，优先讲分歧及不宜照用的建议。
- `scope` 简记实际审读的材料和核查深度，全报告写一次。局部缺口就近写在相关 `audit` 或任务的 `need`。仅在影响整体判断时加 `limits`，指出受影响的结论和原因。个别评审另有阅读障碍可在其记录中加 `limits`。相同说明合并显示，原始记录保留。无内容的可选字段直接省略。
- `audit` 至少有一项，包括实际核算或材料局限。`id` 用 A1、A2 递增。`status` 为 `checked / confirmed / uncertain / missing`，含义见 [核对与裁决](adjudication.md)。可选 `sources` 数组，每项含 `label` 和 `url`，就近标为有意义的引文标签与公开 HTTPS 链接，不猜测链接。核查不计作评审共识。
- `tasks` 一行一个动作，可为空。`refs` 可含多个不同的评审意见、来信条目或核查编号。所有评审意见、来信条目和确认问题均须对应处置。`priority` 取 P0、P1、P2。`kind` 取 `text / figure / analysis / evidence / confirm / retain`。表内位置、动作、验收条件务求简洁，详细替换文字放 `replacement`。引文与菌名可用一对星号标斜体。不要重复抄录评审中已经适用的替换句。
- `status` 取 `pending` 待处理、`drafted` 有草案、`check` 待确认、`partial` 部分解决、`verified` 已核实、`retained` 有据保留或 `deferred` 暂缓。待确认、部分解决和暂缓写 `need`。已核实和有据保留写 `proof`，前者还需 `--revised` 指向实际核对的修订稿。原先阻断核心论证的意见被降级时，以 `ruling` 和 `proof` 解释。自动校验只检查结构，证据的真实性仍需审读。
- `impact` 取未解决任务的最高影响，P0 对应 `critical`，P1 对应 `major`，仅 P2 对应 `local`。这三种情况须用 `first` 写首要动作。没有待处理问题用 `clear`，无需填写 `first`。材料不足以整体判断时用 `unknown`，须在 `limits` 说明具体缺口，`assessment` 写仍能确定的内容，`first` 可省略。修订难度另看 `kind`。

## 回复与复核

`mode` 改为 `response` 或 `recheck`。沿用总评、范围、优先级与任务。去掉 `reviews`、`setup`、`consensus` 和 `--review`，`audit` 可选。用 `comments` 数组替代模拟评审，按真实意见顺序给每一项 `{"id":"C1.1","original":"外部编号及意见原意","reply":"拟回复或复核结果","where":"实际证据位置或未提供"}`。内部 ID 避开 A1、T1 等核查与任务编号。回应模式可在 `letter` 放致编辑草稿。脚本输出供作者核对的工作文件，单独的寄送版本按 [回复规范](response.md) 另行准备。

## 运行

使用装有 `python-docx` 的 Python 3.9 或更高版本，优先使用 Codex 随附的 Python。只校验或生成 Markdown 仅需标准库。用实际技能目录、工作目录和用户输出路径替换下方示意路径。现有同名文件会被保护，请选新文件名。

```text
python -B scripts/report.py case.json --review r1.json --review r2.json --review r3.json --check
python -B scripts/report.py case.json --review r1.json --review r2.json --review r3.json --out outputs/review.docx
python -B scripts/report.py response.json --revised revised.docx --out outputs/response.docx
```

默认生成同名 DOCX 和 Markdown。按用户格式偏好可用 `--md-only --out outputs/review.md`。若 Word 依赖缺失，先找可用的本地运行时。最终检查文字、分组、编号、状态、表格和分页。脚本不会检索文献、读懂稿件、执行研究或替代学术判断。
