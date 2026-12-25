# Nature Review Pro · 모의 심사부터 수정 원고 점검까지

[사용 안내서](../../USAGE.md) · [v1.1.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0.zip) · [오프라인 안내서](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0-guide.html)

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · **한국어** · [Español](es.md) · [Français](fr.md) · [Deutsch](de.md) · [Português (Brasil)](pt-BR.md)

가상의 초록 한 문장으로 먼저 연습해 보세요. 처음이라면 1절과 2절부터, 심사 의견을 이미 받았다면 6절부터 읽으시면 됩니다. 각 요청문은 필요한 자료를 첨부해 독립적으로 사용할 수 있습니다.


[01 설치와 첫 실행](#install) · [02 자료 준비](#prepare) · [03 종합 심사](#review) · [04 집중 점검](#checks) · [05 보고서 읽기](#report) · [06 답변과 수정](#response) · [07 스크립트 실습](#scripts) · [08 문제 해결](#help)

<details>
<summary>요청문 목록 · 01–12</summary>

- [01 초록 한 문장 검토](#p01)
- [02 원저](#p02)
- [03 서술적 문헌고찰](#p03)
- [04 체계적 문헌고찰과 메타분석](#p04)
- [05 분모와 단위](#p05)
- [06 그림과 설명](#p06)
- [07 주장과 인용 근거](#p07)
- [08 단일 관점](#p08)
- [09 동의한 수정만 반영](#p09)
- [10 항목별 답변](#p10)
- [11 약속한 변경 확인](#p11)
- [12 발송용 문서와 내부 기록 분리](#p12)

</details>

<a name="install"></a>

## 01　설치하고 처음 실행하기

1. [v1.1.0 ZIP 파일](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0.zip)을 풀고 `nature-review-pro` 폴더 전체를 옮깁니다. [Codex 스킬 안내서](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)를 참고해 개인용과 프로젝트용 경로 중 한 곳을 선택하세요.
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - 프로젝트 루트　`.agents/skills/nature-review-pro/SKILL.md`
2. `SKILL.md`와 같은 위치에 `agents`, `references`, `scripts`가 있는지 확인하세요. `~/.codex/skills` 또는 `$CODEX_HOME/skills`의 기존 설치본이 작동하면 그대로 사용하세요.
3. 새 대화에 `$nature-review-pro`를 입력합니다. 목록에 없으면 같은 이름의 폴더가 겹쳐 있는지 확인하고 Codex를 다시 시작하세요. 첫 실습에는 첨부 파일이나 Python 명령이 필요 없습니다.

<a name="p01"></a>

### 01　초록 한 문장 검토

```text
$nature-review-pro 다음 가상 사례를 한국어로 짧게 검토하고 채팅으로만 답해 주세요.
학생이 워크숍 참석 여부를 직접 선택했고, 기한 내 과제를 제출한 학생은 참석자 60명 중
42명, 불참자 60명 중 30명입니다. 초록의 “The workshop increased on-time submission by
20%.”라는 문장에서 계산과 인과 표현을 확인하고 영어 대체 문장을 하나 제시해 주세요.
```

**확인할 점**　제출률은 70%와 50%로 20%포인트 차이입니다. 50%를 기준으로 한 상대적 차이는 40%입니다. 학습 동기가 참석과 과제 제출 모두에 영향을 주었을 수 있으므로 두 비율만으로 워크숍의 효과를 단정할 수 없습니다.

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　목적에 맞는 자료 준비

| 목적 | 준비할 자료 | 예상 결과 |
| --- | --- | --- |
| 일부 문장 검토 | 원문과 관련 표 또는 그림 및 설명 | 해당 범위의 평가와 대체 문장 |
| 투고 전 종합 심사 | 원고 한 버전, 그림, 표, 보충 자료, 해당 시 투고 규정 | 모의 심사 의견, 검증 기록, 수정 목록 |
| 심사 답변 작성 | 번호가 보존된 심사 의견서, 원고, 기존 수정 사항 | 항목별 답변 초안과 저자 확인 사항 |
| 수정 원고 점검 | 의견서, 초고, 수정본, 준비된 답변서 | 항목별 처리 상태와 근거 위치 |

버전이 여러 개라면 파일명과 날짜를 지정하세요. 새로 독립 심사를 진행할 때는 이전 의견을 따로 보관합니다. 승인된 환경에서 비식별 자료를 사용하고 미공개 원고, 심사 서신, 개인정보는 공개 저장소나 Issues에 올리지 마세요. 모의 심사로 편집 결정을 예측할 수 없습니다.

한국어 해설과 원고 언어의 수정 문장을 함께 요청할 수 있습니다. v1.1.0 보고서 스크립트의 고정 제목은 영어 `en` 또는 중국어 `zh` 중에서 선택합니다.

<a name="review"></a>

## 03　원고 유형에 맞는 종합 심사

기본 관점은 근거와 통계, 독창성과 대안적 해석, 표현과 도표입니다. 같은 버전을 읽고 각 의견을 확정한 뒤 근거를 다시 확인합니다. 독립된 환경에서 두 명 이상이 같은 쟁점을 따로 지적해야 공통 의견으로 표시할 수 있습니다. 맥락을 공유했다면 이를 밝힙니다. 한 명만 발견한 문제도 중대할 수 있습니다.

<a name="p02"></a>

### 02　원저

```text
$nature-review-pro 첨부한 원저를 투고 전에 종합적으로 모의 심사해 주세요. 연구 설계,
독립적인 분석 단위, 주요 결과 변수를 파악하고 핵심 비교가 결론을 뒷받침하는지 확인해
주세요. 보존할 기여와 해석에 가장 큰 영향을 주는 한계를 짚어 주세요. 원본은 유지하고
한국어 해설과 원고 언어의 수정안을 영어 제목의 Word 및 Markdown 보고서로 만들어 주세요.
```

<a name="p03"></a>

### 03　서술적 문헌고찰

```text
$nature-review-pro 연구 간 차이를 설명한 단락과 문헌을 나열한 단락을 하나씩 골라
주세요. 핵심 주장에 대한 직접 근거와 반례를 찾고, 찾지 못한 경우 확인 범위를 밝혀
주세요. 부정적 결과도 포함해 단락 구성을 다시 제안해 주세요.
```

<a name="p04"></a>

### 04　체계적 문헌고찰과 메타분석

```text
$nature-review-pro 연구계획서, 문헌 선정 흐름도, 포함 연구 표와 포리스트 플롯을 대조해
주세요. 문헌 수, 코호트 중복, 효과 크기의 방향과 이질성 해석을 확인해 주세요. 재계산
가능한 항목과 자료 보완 또는 재분석이 필요한 항목을 나눠 주세요.
```

<a name="checks"></a>

## 04　필요한 부분만 집중 점검하기

<a name="p05"></a>

### 05　분모와 단위

```text
$nature-review-pro 초록, 결과, 표 1의 핵심 수치를 대조하고 보고값, 분자, 분모, 계산식,
반올림, 단위를 보여 주세요. 참여자 수와 관측 횟수를 구분하세요. 분모가 다르면 누락
자료나 추적 시점이 원인인지 먼저 확인해 주세요.
```

<a name="p06"></a>

### 06　그림과 설명

```text
$nature-review-pro 먼저 그림 2와 설명만 보고 독자가 추론할 수 있는 내용을 적어 주세요.
이어 방법과 본문을 대조해 축, 단위, 집단, 시간의 기준점, 오차 막대와 화살표를
확인하세요. 다시 그릴 부분과 설명만 수정할 부분을 나누고 새 설명을 작성해 주세요.
```

<a name="p07"></a>

### 07　주장과 인용 근거

```text
$nature-review-pro 결론에 가장 큰 영향을 줄 인용 세 건을 골라 제공된 원문부터 대상,
비교, 결과 변수, 해석 조건을 확인해 주세요. 검색이 허용되면 공개 식별자나 민감하지
않은 검색어만 사용하세요. 원문, 초록, 서지 정보 중 어디까지 확인했는지 밝히고 근거가
허용하는 표현을 제안해 주세요.
```

<a name="p08"></a>

### 08　단일 관점

```text
$nature-review-pro 다른 분야 독자의 관점에서 제목, 초록과 결론만 읽어 주세요. 가장
오해하기 쉬운 한 문장을 고르고 오해가 핵심 결론을 어떻게 바꾸는지 설명해 주세요.
최소한의 수정안을 채팅으로만 답해 주세요.
```

<a name="report"></a>

## 05　보고서를 실제 수정에 활용하기

총평과 첫 조치를 읽고 번호를 따라가세요. [심사 예시](../examples/review-report.md)에서 `R1-M1`은 첫 심사자의 주요 의견입니다. 소문자 `m`은 경미한 의견입니다. `A1`은 계산 기록이고 `A2`는 표현 문제를 확인한 기록입니다. `T1`은 `R1-M1`과 `A2`를 하나의 수정 작업으로 묶습니다.

| 표시 | 의미와 조치 |
| --- | --- |
| `P0` | 핵심 주장을 뒷받침할 근거를 보완하거나 결론의 범위를 좁힙니다. |
| `P1` | 주요 해석에 영향을 줍니다. 한 문장만 고쳐도 될 수 있습니다. |
| `P2` | 부분적인 문구나 표기, 서식을 고칩니다. |
| `checked / confirmed` | 각각 자료와 일치함, 문제가 확인됨을 뜻합니다. |
| `uncertain / missing` | 각각 근거 해석이 모호하거나 자료가 부족한 경우입니다. 이유를 기록합니다. |

`pending`은 처리 전, `drafted`는 초안이 준비된 상태입니다. `check`는 확인 필요, `partial`은 일부 해결, `deferred`는 보류이며 남은 일을 적습니다. `verified`에는 수정 원고의 근거가, `retained`에는 원문을 유지하는 이유가 필요합니다.

<a name="p09"></a>

### 09　동의한 수정만 반영

```text
$nature-review-pro 심사 의견을 확정한 뒤 동의한 T1만 새 사본에 반영해 주세요. 원본은
유지하세요. 초록, 본문, 결론과 도표를 함께 점검하고 위치와 변경 전후 문장을 보여
주세요. 새 자료나 저자 판단이 필요한 항목은 미완료로 남겨 주세요.
```

<a name="response"></a>

## 06　심사 답변 작성과 수정본 확인

[가상 의견서](../examples/comments.md)와 [초고](../examples/original.md)로 10번을 연습하고 11번에는 [수정본](../examples/revised.md)을 추가하세요. 실제 서신은 별도로 보관하고 편집자, 심사자, 차수와 원래 번호를 유지하세요.

<a name="p10"></a>

### 10　항목별 답변

```text
$nature-review-pro 첨부한 의견서의 언어, 순서와 번호에 맞춰 답변을 작성해 주세요. 한
항목의 여러 질문에 각각 답하세요. 확인한 변경과 계획을 구분하고 근거 위치나 필요한
자료를 적어 주세요. 저자에게 확인할 사항은 분리하고 페이지, 줄 번호, 결과를 지어내지
마세요.
```

<a name="p11"></a>

### 11　약속한 변경 확인

```text
$nature-review-pro 의견서, 초고와 수정본을 비교해 각 항목을 해결, 일부 해결, 미해결,
확인 필요로 분류해 주세요. 해당 위치와 모순이 남은 문장을 인용하고 초록의 수정이
결론과 그림 설명에도 반영됐는지 확인해 주세요. 초고가 없다면 현 원고의 내용만
평가하세요.
```

[답변 초안](../examples/response-report.md)과 [점검 결과](../examples/recheck-report.md)를 비교하세요. `C1.1`은 초록에 인원수가 들어가 해결됐습니다. `C1.2`는 결론에 “increased”가 남아 일부만 해결됐습니다.

<a name="p12"></a>

### 12　발송용 문서와 내부 기록 분리

```text
$nature-review-pro 편집자에게 보낼 짧은 서신과 항목별 답변을 의견서의 언어로 작성해
주세요. 근거를 확인한 변경과 이견의 이유를 담으세요. 내부 우선순위, 작업표와 미확인
사항은 저자용으로 분리하고 발송에 앞서 해결할 문제를 표시하세요. 서명, 발송, 투고는
하지 마세요.
```

<a name="scripts"></a>

## 07　선택 실습으로 보고서 만들기

일반적으로 대화에 자료를 첨부하면 됩니다. 예제를 재현하려면 [main 소스](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip)를 풀고 저장소 최상위 폴더에서 아래 명령을 실행하세요. `docs/examples`는 스킬 ZIP과 별도로 제공됩니다. Python 3.9 이상을 사용하고 필요하면 `python`을 `python3`로 바꾸세요. 처음 세 명령은 표준 라이브러리로 실행되며 마지막 두 명령에는 `python-docx`가 필요합니다.

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

순서대로 심사 기록 검증, Markdown 출력, 답변 검증을 수행합니다. 마지막 두 명령은 각각 Word와 Markdown을 만듭니다. `--revised`에는 실제 검토한 수정본을 지정하세요. 스크립트는 기록 구조와 파일 존재 여부, 크기를 검사합니다. 내용은 직접 확인해야 합니다. 예제에 `reviews`가 포함되어 있으므로 `--review`는 생략합니다. 실제 자료는 공개 저장소 밖에 보관하세요.

<a name="help"></a>

## 08　문제 해결과 발송 전 확인

- **Word가 생성되지 않음**　같은 환경에서 `python -m pip install python-docx`를 실행하거나 `--md-only`와 `.md` 경로를 사용하세요.
- **기존 파일과 충돌**　`.md`와 `.docx`를 모두 확인하고 새 이름을 정하세요.
- **`No disposition`**　`tasks[].refs`에 모든 심사 의견, 서신 항목과 확인된 문제의 처리 방침이 연결됐는지 확인하세요.
- **초록만 있거나 그림이 안 보임**　검토 범위를 좁히고 필요한 원본 그림, 표와 문헌을 명시하세요.
- **발송 전**　최종 파일을 열어 수치, 인용, 도표, 페이지 나눔, 수정 위치와 완료 근거를 확인합니다. 내부 메모를 제거하고 저자가 발송을 결정합니다.

---

[목차](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
