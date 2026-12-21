# Nature Review Pro · 從模擬審查到修訂稿複核

[使用教學](../../USAGE.md) · [v1.0.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) · [離線版](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0-guide.html)

[简体中文](zh-CN.md) · **繁體中文** · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Español](es.md) · [Français](fr.md) · [Deutsch](de.md) · [Português (Brasil)](pt-BR.md)

用一組虛構資料試用，再選擇適合自己論文的指令。初次使用只需完成前兩節。已有審查意見信的作者可直接看第 6 節。以下指令可分別複製，附件名請按實際檔案替換。


[01 安裝與試用](#install) · [02 準備資料](#prepare) · [03 完整審讀](#review) · [04 專項核對](#checks) · [05 解讀報告](#report) · [06 回覆與複核](#response) · [07 程式練習](#scripts) · [08 常見問題](#help)

<details>
<summary>指令索引 · 01–12</summary>

- [01 用一句摘要試用](#p01)
- [02 原始研究](#p02)
- [03 敘述性文獻回顧](#p03)
- [04 系統性文獻回顧或統合分析](#p04)
- [05 分母、百分比與單位](#p05)
- [06 圖表單獨閱讀](#p06)
- [07 論斷與引文是否匹配](#p07)
- [08 限定一個視角](#p08)
- [09 只落實已同意的修改](#p09)
- [10 起草逐條回覆](#p10)
- [11 檢查回覆承諾是否落實](#p11)
- [12 分開準備外發稿與內部紀錄](#p12)

</details>

<a name="install"></a>

## 01　安裝與第一次試用

1. 下載 [v1.0.0 安裝檔](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip)，解壓後保留整個 `nature-review-pro` 資料夾。按 [Codex 技能說明](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) 選擇一個安裝位置。個人目錄或專案目錄任選其一。
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - 專案目錄　`.agents/skills/nature-review-pro/SKILL.md`
2. 確認 `SKILL.md` 直接位於該資料夾下，旁邊有 `agents`、`references` 和 `scripts`。已有 `~/.codex/skills` 或 `$CODEX_HOME/skills` 下的可用副本時，繼續使用即可，避免裝兩份。
3. 在新對話中輸入 `$nature-review-pro`。若清單中找不到，檢查是否多套了一層同名目錄，再重新啟動 Codex。下面的試用不需附件，也不需執行 Python。

<a name="p01"></a>

### 01　用一句摘要試用

```text
$nature-review-pro 請用繁體中文在對話中簡評這句虛構摘要，不產生檔案。
學生自選是否參加工作坊，參加組 42/60 人按時交作業，未參加組 30/60 人。
原句為 “The workshop increased on-time submission by 20%.” 請重新計算數字、
判斷因果措辭是否成立，並給一句英文替換稿。
```

**如何判斷結果是否合理**　兩組按時提交率為 70% 和 50%，相差 20 個百分點。以 50% 為參照，相對差異為 40%。學生自行選擇參加，原有學習動機也可能影響提交情況。僅憑這兩組比例無法把差異歸因於工作坊。

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　準備材料與選擇任務

| 想解決的問題 | 建議提供 | 預期得到 |
| --- | --- | --- |
| 摘要或圖說是否準確 | 原句、對應表格或原圖及圖說 | 指定範圍內的判斷和替換句 |
| 投稿前完整審稿 | 一份確定版本的論文、圖表、補充材料、目標期刊要求（如有） | 模擬評審、核查紀錄、修訂清單 |
| 回覆已有意見 | 保留編號的來信、原稿、已有修改 | 逐條回覆草案與待確認事項 |
| 核對修訂稿 | 來信、原稿、修訂稿、回覆信（如有） | 每條意見的完成狀態與證據位置 |

有多個版本時寫清檔名和日期。首次獨立審讀時把先前的審查意見單獨存放。只在獲準的工作環境中使用去識別化的資料，勿把論文、審查意見信或個資放進公開儲存庫或 Issues。模擬意見不代表期刊決定。

對話解釋可指定語言。v1.0.0 的報告程式僅支援中文 `zh` 和英文 `en` 兩套固定標題。可要求以繁體中文解釋、英文替換句，並指定報告範本語言。

<a name="review"></a>

## 03　按論文類型做完整審讀

預設三個視角分別關注證據與統計、原創貢獻與替代解釋、表達與圖表。各方讀同一版本，先固定各自意見，再核對和裁決。只有在隔離上下文中獨立提出同一問題的至少兩個視角才可形成共識。共用上下文時須說明這一點。單一視角發現的關鍵問題也值得優先處理。

<a name="p02"></a>

### 02　原始研究

```text
$nature-review-pro 請對所附原始研究做投稿前完整模擬評審。先說明研究設計、
獨立分析單位和主要結果指標，核查主要比較與結論是否一致。
分別列出最值得保留的貢獻和最影響解釋的缺口。保留原稿，報告內文使用繁體中文，
輸出 Word 和 Markdown 兩種格式，替換句沿用原稿語言。
```

<a name="p03"></a>

### 03　敘述性文獻回顧

```text
$nature-review-pro 請審讀這篇敘述性文獻回顧。指出哪一段真正解釋了研究間差異，
哪一段只在羅列文獻。圍繞核心論點各找一條直接證據和一條反例，找不到時寫明範圍。
給出一版重組後的段落提綱，保留陰性研究結果。
```

<a name="p04"></a>

### 04　系統性文獻回顧或統合分析

```text
$nature-review-pro 請對照所附方案、篩選流程、納入表和森林圖，核對篩選人數或篇數、
重複納入的研究世代、效果量方向和異質性解釋。區分可重新計算項目、
缺失材料和需要重新分析的項目。沒有底表時不要聲稱重現了模型。
```

<a name="checks"></a>

## 04　針對容易出錯之處逐項檢查

<a name="p05"></a>

### 05　分母、百分比與單位

```text
$nature-review-pro 請逐項核對摘要、結果和表 1 中與主結論有關的數值。列出原值、分子、
分母、算式、四捨五入和單位，區分受試者人數與觀測次數。若分母改變，
先查缺失資料和追蹤時點，再判斷是否矛盾。
```

<a name="p06"></a>

### 06　圖表單獨閱讀

```text
$nature-review-pro 請先只看圖 2 和圖說，寫下讀者能直接讀出的結論。再與方法和正文比對，
檢查座標、單位、組別、時間零點、誤差線與箭頭含義。分開列出需要重繪和僅需改圖說的問題，
並給新版圖說。
```

<a name="p07"></a>

### 07　論斷與引文是否匹配

```text
$nature-review-pro 請選出最能改變結論的三處引用，逐條核對研究對象、比較、
終點與原文限定語。優先用我提供的全文。允許檢索時只用公開識別碼或非敏感關鍵字。
註明查到全文、摘要還是書目資料，並給出證據支持的最強措辭。
```

<a name="p08"></a>

### 08　限定一個視角

```text
$nature-review-pro 僅從跨領域讀者視角審讀標題、摘要和結論。指出最容易誤解的一句，
說明誤讀會怎樣改變主結論，給出最小改寫。只在對話中答覆，不組織多視角評審。
```

<a name="report"></a>

## 05　從報告到修改稿

先看總評與首要修改，再追溯來源。打開[審查範例](../examples/review-report.md)可見，`R1-M1` 是第一位模擬評審的主要意見，`A1` 紀錄重新計算，`A2` 確認措辭問題。`T1` 把 `R1-M1` 與 `A2` 合為一個修改任務。小寫 `m` 表示次要意見。

| 標記 | 讀法與下一步 |
| --- | --- |
| `P0` | 核心論證尚有障礙，先確認需要的證據或縮小結論。 |
| `P1` | 影響主要解釋。範例中改一句話就屬於這一級。 |
| `P2` | 局部用詞、標註或版式問題。 |
| `checked / confirmed` | 分別表示核對相符、問題得到確認。 |
| `uncertain / missing` | 證據有歧義、材料不足。兩者均應寫明原因。 |

清單中 `pending` 為待處理，`drafted` 表示已有草稿。`check`、`partial`、`deferred` 分別表示待確認、部分解決、暫緩，都要寫明還缺什麼。`verified` 須有修訂稿中的依據，`retained` 須說明保留原文的證據。

<a name="p09"></a>

### 09　只落實已同意的修改

```text
$nature-review-pro 請固定現有評審意見，只在新副本中完成我同意的 T1。原稿保持不變。
同步檢查摘要、正文、結論和圖表，列出改前、改後和位置。
凡需新增資料或作者判斷的內容單列，保留未完成狀態。
```

<a name="response"></a>

## 06　逐條回覆與修訂稿複核

用[虛構來信](../examples/comments.md)和[原稿](../examples/original.md)練習第 10 條，再加上[修訂稿](../examples/revised.md)練習第 11 條。三個檔案均為教學材料。實際回覆時保留編輯、輪次、審查委員和原編號，獨立保存真實來信。

<a name="p10"></a>

### 10　起草逐條回覆

```text
$nature-review-pro 請按附件來信的順序和編號逐條起草英文回覆。
一條意見含多個問題時分別回應。區分已經核實的改動與計畫中的行動，
標明修改位置或待補證據。另列一份繁體中文清單供作者確認，禁止虛構頁碼、行號或新增結果。
```

<a name="p11"></a>

### 11　檢查回覆承諾是否落實

```text
$nature-review-pro 請對照來信、原稿和修訂稿，逐條註明已解決、部分解決、未解決或待確認，
給出修訂稿位置和仍有衝突的原句。特別檢查摘要改後，結論和圖說是否同步。若缺初稿，
只判斷現稿覆蓋範圍。
```

對照[回覆草案](../examples/response-report.md)和[複核報告](../examples/recheck-report.md)。`C1.1` 要求摘要補全數字，已核實。`C1.2` 要求全文收斂因果措辭，結論仍寫著 “increased”，因此只解決了一部分。

<a name="p12"></a>

### 12　分開準備外發稿與內部紀錄

```text
$nature-review-pro 請只把有證據的改動寫進致編輯的簡短信件和逐條回覆草稿，沿用來信語言，
保留尚有異議的理由。把內部優先順序、任務表和待確認項另存給作者，
提醒我哪些問題仍妨礙寄送。不要署名、寄送或投稿。
```

<a name="scripts"></a>

## 07　用範例紀錄產生報告（選用）

一般使用者在對話中提供材料即可。若要重現範例，請從 [main 分支原始碼](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip) 解壓後的儲存庫根目錄執行下列命令。安裝檔只含技能，教學檔案位於儲存庫的 `docs/examples`。使用 Python 3.9 或以上版本，必要時將 `python` 換為 `python3`。前三條只用標準函式庫，後兩條需要 `python-docx`。

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

第一條驗證結構，第二條匯出 Markdown，第三條驗證回覆。後兩條分別產生同名 Word 與 Markdown。`--revised` 指向已實際核對的修訂稿。程式只檢查檔案存在、非空及紀錄結構，內容需由審讀者核實。範例使用內嵌 `reviews`，不要再傳 `--review`。真實紀錄保存在公開儲存庫之外。

<a name="help"></a>

## 08　常見問題與交付前檢查

- **找不到 Word 檔案。** 在執行程式的同一環境中執行 `python -m pip install python-docx`，或先用 `--md-only` 配合 `.md` 輸出。
- **輸出檔案已存在。** 換一個新檔名，同時檢查同名 `.md` 和 `.docx`。程式會保護已有檔案。
- **出現 `No disposition`。** 按提示檢查 `tasks[].refs`，讓每條評審意見、來信條目和已確認問題都有處置紀錄。
- **只收到摘要或無法看到圖片。** 縮小評估範圍，列明待補原圖、表格或原文，避免把材料缺失誤判為研究缺陷。
- **寄送前。** 重新打開最終檔案，逐項核對數字、引文、圖表、分頁與修改位置。確認每一項完成聲明都有依據，清除內部註解，最後由作者決定是否寄送。

---

[目錄](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
