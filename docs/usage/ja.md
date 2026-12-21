# Nature Review Pro · 模擬査読から改訂稿の確認まで

[使い方](../../USAGE.md) · [v1.0.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) · [オフライン版](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0-guide.html)

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · **日本語** · [한국어](ko.md) · [Español](es.md) · [Français](fr.md) · [Deutsch](de.md) · [Português (Brasil)](pt-BR.md)

まず架空の抄録を一文だけ試してみましょう。初めての方は第1節と第2節を、すでに査読コメントを受け取った方は第6節をご覧ください。各プロンプトは、必要な資料を添えて単独で使えます。


[01 初回の設定](#install) · [02 資料の準備](#prepare) · [03 全体の査読](#review) · [04 個別の確認](#checks) · [05 報告書の読み方](#report) · [06 回答と改訂](#response) · [07 スクリプト](#scripts) · [08 よくある質問](#help)

<details>
<summary>指示の一覧 · 01–12</summary>

- [01 抄録の一文を試す](#p01)
- [02 原著論文](#p02)
- [03 ナラティブレビュー](#p03)
- [04 システマティックレビューとメタ解析](#p04)
- [05 分母と単位](#p05)
- [06 図と図説](#p06)
- [07 主張と引用](#p07)
- [08 一つの視点に絞る](#p08)
- [09 合意した修正だけを反映する](#p09)
- [10 項目別の回答案](#p10)
- [11 約束した変更の確認](#p11)
- [12 送付用と著者用を分ける](#p12)

</details>

<a name="install"></a>

## 01　インストールと動作確認

1. [v1.0.0 の ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) を展開し、`nature-review-pro` フォルダーを丸ごと配置します。[Codex のスキルガイド](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) を参考に、個人用かプロジェクト用のどちらか一方を選びます。
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - プロジェクトのルート　`.agents/skills/nature-review-pro/SKILL.md`
2. `SKILL.md` と同じ階層に `agents`、`references`、`scripts` があることを確認します。`~/.codex/skills` や `$CODEX_HOME/skills` にあるコピーをすでに使えている場合は、そのままお使いください。
3. 新しい会話で `$nature-review-pro` と入力します。候補に出ないときは同名フォルダーが二重になっていないか確認し、Codex を再起動します。最初の例では添付ファイルも Python の操作も不要です。

<a name="p01"></a>

### 01　抄録の一文を試す

```text
$nature-review-pro 次の架空の抄録を日本語で短く講評し、チャットだけで回答してください。
学生は自分で講習会への参加を選びました。期限内に課題を提出したのは参加者の42/60人、
不参加者の30/60人です。
原文は “The workshop increased on-time submission by 20%.” です。
計算と因果表現を確認し、英文の修正案を一文示してください。
```

**確認の目安**　提出率は70%と50%で、差は20パーセントポイントです。50%を基準にした相対差は40%です。参加の選択と期限内提出の両方に学習意欲が関係する可能性があり、この比較だけで講習会の効果を断定できません。

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　目的に合わせて資料をそろえる

| 目的 | 用意するもの | 得られるもの |
| --- | --- | --- |
| 一部の確認 | 対象の文章と対応する表または図・図説 | 範囲を限定した評価と修正文 |
| 投稿前の査読 | 版を指定した原稿、図表、補足資料、必要に応じて投稿規定 | 模擬査読、検証記録、修正リスト |
| 査読への回答 | 番号付きの通知、原稿、修正済みの箇所 | 項目別の回答案と著者への確認事項 |
| 改訂稿の確認 | 通知、初稿、改訂稿、あれば回答書 | コメントごとの対応状況と根拠箇所 |

版が複数あればファイル名と日付を明記します。新たな独立査読では過去のコメントを分けて保管します。許可された環境で匿名化した資料を使い、未公開原稿や査読通知、個人情報を公開リポジトリや Issues に載せないでください。模擬査読から採否を予測することはできません。

解説は日本語、修正文は原稿の言語で依頼できます。v1.0.0 の出力スクリプトで固定見出しに使える言語は英語 `en` と中国語 `zh` の2種類です。

<a name="review"></a>

## 03　論文の種類に応じて査読する

標準では、根拠と統計、独創性と別の解釈、文章と図表の三つの観点から同じ版を読みます。各評価を確定してから根拠を再確認します。互いの意見を参照できない環境で、少なくとも二者が同じ問題を独立に指摘した場合に限って共通見解とします。文脈を共有した場合はその旨を明示します。一人だけの指摘でも重大な場合があります。

<a name="p02"></a>

### 02　原著論文

```text
$nature-review-pro 添付論文の投稿前模擬査読を行ってください。研究デザイン、
独立した解析単位、主要評価項目を特定し、主な比較が結論を裏付けるか確認してください。
残すべき貢献と解釈を最も左右する弱点を示してください。原稿を保存したまま、
日本語の解説と原稿の言語での修正案を、
英語見出しの Word と Markdown で出力してください。
```

<a name="p03"></a>

### 03　ナラティブレビュー

```text
$nature-review-pro 研究間の違いを説明した段落と、
文献の列挙にとどまる段落を一つずつ挙げてください。
中心的な主張を直接支える根拠と反例を探し、見つからなければ確認範囲を示してください。
否定的な結果も残した段落構成を提案してください。
```

<a name="p04"></a>

### 04　システマティックレビューとメタ解析

```text
$nature-review-pro 研究計画書、選定フロー、採用研究一覧、
フォレストプロットを照合してください。件数、コホートの重複、効果量の方向、
異質性の説明を確認し、
再計算できる項目と追加資料や再解析が必要な項目を区別してください。
```

<a name="checks"></a>

## 04　気になる箇所だけを確認する

<a name="p05"></a>

### 05　分母と単位

```text
$nature-review-pro 抄録、結果、表1で主要な数値を照合し、記載値、分子、分母、計算式、
丸め方、単位を示してください。人数と観測回数を区別し、
分母が異なる場合は欠測や追跡時点を先に確認してください。
```

<a name="p06"></a>

### 06　図と図説

```text
$nature-review-pro まず図2と図説だけから読み取れる内容を示してください。
次に方法と本文を参照し、軸、単位、群、時間の起点、誤差線、矢印を確認してください。
描き直しと図説の修正を分け、図説案を添えてください。
```

<a name="p07"></a>

### 07　主張と引用

```text
$nature-review-pro 結論を最も左右する引用を3件選び、提供した全文を優先して、対象、
比較、評価項目、留保条件を照合してください。
検索が許可されていれば公開識別子か機密性のない語だけを使い、全文、抄録、
書誌情報のどこまで確認したかと、裏付けられる表現を示してください。
```

<a name="p08"></a>

### 08　一つの視点に絞る

```text
$nature-review-pro 専門分野の異なる読者の立場だけで、題名、抄録、結論を読んでください。
最も誤解されやすい一文を挙げ、結論の受け止め方がどう変わるかを説明し、
最小限の修正案をチャットで示してください。
```

<a name="report"></a>

## 05　報告書から修正につなげる

総評と最優先事項を読んでから番号をたどります。[査読例](../examples/review-report.md) の `R1-M1` は査読者1の主要な指摘です。小文字の `m` は軽微な指摘を表します。`A1` は再計算の記録、`A2` は表現上の問題の確認です。`T1` に `R1-M1` と `A2` の対応をまとめています。

| 記号 | 対応の考え方 |
| --- | --- |
| `P0` | 中心的主張に必要な根拠を補うか、結論を限定します。 |
| `P1` | 主要な解釈に関わります。一文の修正で済む場合もあります。 |
| `P2` | 局所的な表現、表示、体裁を直します。 |
| `checked / confirmed` | 順に、照合結果が一致、問題を確認済みです。 |
| `uncertain / missing` | 解釈が定まらない場合と、資料不足の場合です。理由を記します。 |

`pending` は未対応、`drafted` は案の作成済みです。`check`（要確認）、`partial`（一部対応）、`deferred`（保留）には残る課題を記します。`verified` には改訂稿の根拠箇所、`retained` には原文を残す理由が必要です。

<a name="p09"></a>

### 09　合意した修正だけを反映する

```text
$nature-review-pro 査読記録を確定し、合意した T1 だけを新しいコピーに反映してください。
原稿は変更せず、抄録、本文、結論、図表を照合し、
修正箇所と変更前後の文を示してください。
追加データや著者判断が必要な項目は未完了のまま残してください。
```

<a name="response"></a>

## 06　査読への回答と改訂稿の確認

[架空の通知](../examples/comments.md)と[初稿](../examples/original.md)で手順10を試し、手順11では[改訂稿](../examples/revised.md)を追加します。実際の通知は別に保管し、編集者、査読者、査読回、番号の対応を維持します。

<a name="p10"></a>

### 10　項目別の回答案

```text
$nature-review-pro 通知の言語、順序、番号を保って回答案を作成してください。
一つの指摘に複数の質問があれば個別に答えてください。確認済みの変更と予定を区別し、
該当箇所や不足する根拠を記してください。著者への確認事項は別にまとめ、ページや行番号、
結果を推測で補わないでください。
```

<a name="p11"></a>

### 11　約束した変更の確認

```text
$nature-review-pro 通知、初稿、改訂稿を照合し、各項目を対応済み、一部対応、未対応、
要確認に分けてください。該当箇所と残る矛盾を原文で示し、
抄録の修正が結論や図説に反映されたか確認してください。
初稿がない場合は現稿で確認できる範囲に限ってください。
```

[回答案](../examples/response-report.md)と[確認結果](../examples/recheck-report.md)を比べましょう。`C1.1` の人数は抄録に追記されています。`C1.2` は結論に “increased” が残るため一部対応です。

<a name="p12"></a>

### 12　送付用と著者用を分ける

```text
$nature-review-pro 通知の言語で、編集者への短い手紙と項目別の回答案を作ってください。
根拠のある変更と異論の理由を示し、内部の優先度、作業表、
未確認事項は著者用に分けてください。送付を妨げる点を明記し、署名や送信、
投稿は行わないでください。
```

<a name="scripts"></a>

## 07　必要に応じて報告書を再現する

通常は会話に資料を添えるだけで使えます。例を再現するには [main のソース](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip) を展開し、リポジトリ直下で実行します。`docs/examples` は教材用で、スキルの ZIP には含まれません。Python 3.9 以上を使い、必要なら `python` を `python3` に変更します。最初の3行は標準ライブラリで動作し、最後の2行には `python-docx` が必要です。

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

順に査読記録の検証、Markdown 出力、回答記録の検証を行います。最後の2行はそれぞれ Word と Markdown を出力します。`--revised` には実際に確認した改訂稿を渡します。スクリプトが確認するのは記録の構造とファイルの有無・サイズです。内容は人が照合してください。例では `reviews` を内包するため `--review` を付けません。実際の記録は公開リポジトリの外で管理してください。

<a name="help"></a>

## 08　困ったときと送付前の確認

- **Word を作れない場合**　同じ環境で `python -m pip install python-docx` を実行するか、`--md-only` と `.md` を使います。
- **同名ファイルがある場合**　`.md` と `.docx` の両方を確認し、新しい名前を選びます。
- **`No disposition`**　`tasks[].refs` で全指摘、通知の各項目、確認済みの問題を対応方針に関連付けます。
- **抄録しかない場合や画像を読めない場合**　範囲を限定し、必要な原図、表、原文を列挙します。
- **送付前**　最終版を開き、数値、引用、図表、改ページ、修正位置と完了の根拠を確認します。内部メモを除き、送付は著者が判断します。

---

[目次](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
