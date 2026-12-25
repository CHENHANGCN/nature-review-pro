# Nature Review Pro · Da avaliação simulada à conferência do manuscrito revisado

[Guia de uso](../../USAGE.md) · [v1.1.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0.zip) · [Guia offline](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0-guide.html)

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Español](es.md) · [Français](fr.md) · [Deutsch](de.md) · **Português (Brasil)**

Experimente primeiro com uma frase fictícia. As seções 1 e 2 explicam a instalação e os materiais. Se já recebeu os pareceres, vá para a seção 6. Cada instrução pode ser usada separadamente com os anexos indicados.


[01 Primeiro uso](#install) · [02 Materiais](#prepare) · [03 Avaliação completa](#review) · [04 Verificações](#checks) · [05 Ler o relatório](#report) · [06 Resposta e revisão](#response) · [07 Scripts](#scripts) · [08 Solução de problemas](#help)

<details>
<summary>Lista de instruções · 01–12</summary>

- [01 Revisar uma frase do resumo](#p01)
- [02 Pesquisa original](#p02)
- [03 Revisão narrativa](#p03)
- [04 Revisão sistemática ou metanálise](#p04)
- [05 Denominadores e unidades](#p05)
- [06 Figura e legenda](#p06)
- [07 Afirmações e referências](#p07)
- [08 Uma perspectiva apenas](#p08)
- [09 Aplicar apenas mudanças aprovadas](#p09)
- [10 Preparar a resposta ponto a ponto](#p10)
- [11 Verificar os compromissos](#p11)
- [12 Separar a carta das notas internas](#p12)

</details>

<a name="install"></a>

## 01　Instalação e primeiro teste

1. Baixe o [ZIP da versão 1.1.0](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0.zip) e extraia a pasta `nature-review-pro` inteira. Escolha um local pessoal ou específico do projeto conforme o [guia de habilidades do Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - Raiz do projeto　`.agents/skills/nature-review-pro/SKILL.md`
2. Confira se `SKILL.md` está no mesmo nível que `agents`, `references` e `scripts`. Se o Codex já reconhece uma cópia em `~/.codex/skills` ou `$CODEX_HOME/skills`, mantenha a instalação atual para evitar duplicidade.
3. Digite `$nature-review-pro` em uma nova conversa. Se a opção não aparecer, verifique se há duas pastas com o mesmo nome, uma dentro da outra, e reinicie o Codex. O primeiro teste dispensa anexos e comandos Python.

<a name="p01"></a>

### 01　Revisar uma frase do resumo

```text
$nature-review-pro Comente este exemplo fictício em português e responda apenas no
chat. Os alunos escolheram se participariam de uma oficina. Entregaram a tarefa no
prazo 42 dos 60 participantes e 30 dos 60 alunos que não participaram. O resumo diz
“The workshop increased on-time submission by 20%.” Confira a conta e a atribuição de
causalidade. Sugira uma frase em inglês para substituir a original.
```

**Como conferir a resposta**　As proporções de 70% e 50% diferem em 20 pontos percentuais. Em relação à referência de 50%, a diferença relativa é de 40%. A motivação pode afetar tanto a participação quanto a pontualidade. Essas proporções, por si sós, não permitem atribuir a diferença à oficina.

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　Escolher a tarefa e reunir os arquivos

| Objetivo | Material recomendado | Resultado esperado |
| --- | --- | --- |
| Conferir um trecho | Trecho e tabela ou figura com legenda | Avaliação delimitada e sugestão de texto |
| Avaliar antes da submissão | Uma versão do manuscrito, figuras, tabelas, suplementos e eventuais normas da revista | Pareceres simulados, verificações e plano de revisão |
| Responder aos pareceres | Carta numerada, original e alterações disponíveis | Minuta ponto a ponto e dúvidas para os autores |
| Conferir a revisão | Carta, original, versão revisada e resposta, se houver | Situação e localização das evidências de cada item |

Indique o nome do arquivo e a data da versão. Guarde os pareceres anteriores separadamente para a primeira leitura independente. Use material desidentificado em ambiente autorizado. Mantenha originais inéditos, cartas de avaliação e dados pessoais fora do repositório público e das Issues. A simulação não prevê a decisão editorial.

Peça explicações em português e sugestões de texto na língua do manuscrito. Para os títulos fixos dos relatórios, o exportador da versão 1.1.0 aceita inglês (`en`) ou chinês (`zh`). Escolha um deles ao solicitar os arquivos.

<a name="review"></a>

## 03　Adaptar a avaliação ao tipo de artigo

As três perspectivas habituais cobrem evidências e estatística, originalidade e explicações alternativas, redação e figuras. Todos leem a mesma versão e finalizam os pareceres antes da conferência das evidências. Um consenso requer que ao menos dois avaliadores identifiquem a mesma questão de forma independente em contextos isolados. Caso compartilhem o contexto, isso deve ser informado. Uma única observação pode ser decisiva.

<a name="p02"></a>

### 02　Pesquisa original

```text
$nature-review-pro Faça uma avaliação simulada completa antes da submissão.
Identifique o desenho, a unidade independente de análise e o desfecho principal.
Verifique se a comparação central sustenta a conclusão. Destaque a contribuição a
preservar e a limitação que mais afeta a interpretação. Preserve o original. Gere Word
e Markdown com títulos em inglês, comentários em português e sugestões na língua do
manuscrito.
```

<a name="p03"></a>

### 03　Revisão narrativa

```text
$nature-review-pro Identifique um parágrafo que explique divergências entre estudos e
outro que apenas enumere referências. Procure uma evidência direta e um contraexemplo
para a tese central. Se algo faltar, delimite o alcance da busca. Sugira uma nova
organização dos parágrafos que preserve os resultados negativos.
```

<a name="p04"></a>

### 04　Revisão sistemática ou metanálise

```text
$nature-review-pro Compare o protocolo, o fluxograma de seleção, a tabela dos estudos
incluídos e o gráfico de floresta. Confira as contagens, a sobreposição de coortes, a
direção dos efeitos e a interpretação da heterogeneidade. Separe o que pode ser
recalculado do que depende de mais dados ou de nova análise.
```

<a name="checks"></a>

## 04　Fazer verificações específicas

<a name="p05"></a>

### 05　Denominadores e unidades

```text
$nature-review-pro Confira os números centrais no resumo, nos resultados e na tabela
1. Mostre valor informado, numerador, denominador, cálculo, arredondamento e unidade.
Diferencie participantes de observações. Se o denominador mudar, confira primeiro os
dados ausentes e os tempos de acompanhamento.
```

<a name="p06"></a>

### 06　Figura e legenda

```text
$nature-review-pro Leia primeiro a figura 2 e a legenda isoladamente. Diga o que o
leitor pode inferir. Depois, confronte eixos, unidades, grupos, marco inicial do
tempo, barras de erro e setas com os métodos e o texto. Separe o que precisa ser
redesenhado do que se resolve na legenda. Proponha outra legenda.
```

<a name="p07"></a>

### 07　Afirmações e referências

```text
$nature-review-pro Selecione as três referências com maior peso na conclusão. Confira
população, comparação, desfecho e ressalvas, priorizando os textos completos anexados.
Se houver permissão para buscar, use apenas identificadores públicos ou termos não
confidenciais. Registre se consultou texto integral, resumo ou registro bibliográfico
e sugira a formulação que cada fonte sustenta.
```

<a name="p08"></a>

### 08　Uma perspectiva apenas

```text
$nature-review-pro Leia somente título, resumo e conclusão como alguém de outra área.
Aponte a frase mais sujeita a equívoco, explique como a interpretação afetaria a
conclusão central e sugira uma alteração mínima. Responda no chat apenas dessa
perspectiva.
```

<a name="report"></a>

## 05　Transformar o relatório em alterações

Leia a avaliação geral e a primeira ação. No [parecer de exemplo](../examples/review-report.md), `R1-M1` é uma questão importante levantada pelo primeiro avaliador. Um `m` minúsculo indica uma questão menor. `A1` registra o cálculo e `A2` confirma o problema de redação. A tarefa `T1` reúne `R1-M1` e `A2` em uma única correção.

| Código | Como agir |
| --- | --- |
| `P0` | Resolva o obstáculo à tese central ou restrinja a conclusão. |
| `P1` | Corrija a interpretação principal. Uma frase pode bastar. |
| `P2` | Ajuste um termo, uma identificação ou um detalhe de formatação. |
| `checked / confirmed` | Respectivamente, concordância com a fonte ou problema confirmado. |
| `uncertain / missing` | Evidência ambígua ou material ausente. Registre o motivo. |

`pending` indica uma tarefa aberta e `drafted` uma proposta já redigida. Para `check`, `partial` e `deferred`, indique o que falta confirmar, concluir ou retomar. `verified` exige evidência na versão revisada e `retained` exige uma justificativa para manter o original.

<a name="p09"></a>

### 09　Aplicar apenas mudanças aprovadas

```text
$nature-review-pro Preserve os pareceres finais e aplique somente a tarefa T1 aprovada
em uma nova cópia. Mantenha o original. Confira a consistência entre resumo, texto,
conclusão e figuras. Liste a localização e as versões anterior e nova do trecho. Deixe
em aberto itens que dependam de dados ou decisões dos autores.
```

<a name="response"></a>

## 06　Responder aos pareceres e verificar a revisão

Pratique a instrução 10 com a [carta fictícia](../examples/comments.md) e o [original](../examples/original.md). Acrescente a [versão revisada](../examples/revised.md) para a 11. Guarde a correspondência real separadamente e preserve a identificação do editor, do parecerista, da rodada e da numeração.

<a name="p10"></a>

### 10　Preparar a resposta ponto a ponto

```text
$nature-review-pro Redija a resposta no idioma da carta, respeitando a ordem e a
numeração. Responda a todas as partes de cada pergunta. Diferencie alterações
verificadas de ações planejadas e indique as localizações ou as evidências ausentes.
Liste à parte as dúvidas para os autores. Não invente páginas, linhas nem resultados.
```

<a name="p11"></a>

### 11　Verificar os compromissos

```text
$nature-review-pro Compare carta, original e versão revisada. Classifique cada item
como resolvido, parcial, pendente ou a confirmar. Localize e cite contradições
restantes. Confira se a conclusão e as legendas refletem as mudanças do resumo. Sem o
original, avalie apenas o conteúdo da versão disponível.
```

Compare a [minuta de resposta](../examples/response-report.md) com o [relatório de conferência](../examples/recheck-report.md). `C1.1` foi resolvido porque o resumo já traz as contagens. `C1.2` foi resolvido em parte, pois a conclusão ainda contém “increased”.

<a name="p12"></a>

### 12　Separar a carta das notas internas

```text
$nature-review-pro Prepare uma carta breve ao editor e uma resposta ponto a ponto no
idioma da correspondência. Descreva as alterações documentadas e justifique
divergências. Reserve prioridades internas, tabela de tarefas e dúvidas para uma nota
aos autores. Sinalize o que ainda impede o envio. Não assine nem envie os documentos.
```

<a name="scripts"></a>

## 07　Exercício opcional com os relatórios

O chat é suficiente para o uso habitual. Para reproduzir os exemplos, extraia o [código da branch main](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip) e execute os comandos na raiz do repositório. Os arquivos de `docs/examples` ficam separados do ZIP de instalação. Use Python 3.9 ou superior e substitua `python` por `python3` se necessário. Os três primeiros comandos usam a biblioteca padrão. Os dois últimos exigem `python-docx`.

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

Os primeiros passos validam o parecer, geram Markdown e validam a resposta. Os dois últimos geram, cada um, Word e Markdown. Passe em `--revised` a versão que você conferiu. O programa valida a estrutura dos registros e a presença e o tamanho do arquivo. A verificação do conteúdo cabe ao leitor. O exemplo já contém `reviews`, portanto omita `--review`. Mantenha casos reais fora do repositório público.

<a name="help"></a>

## 08　Solução de problemas e conferência final

- **O Word não foi gerado.** Execute `python -m pip install python-docx` no mesmo ambiente ou use `--md-only` com um destino `.md`.
- **O arquivo já existe.** Escolha um nome novo e confira os caminhos `.md` e `.docx`.
- **`No disposition`.** Verifique em `tasks[].refs` se cada observação, item da carta e problema confirmado tem uma decisão associada.
- **Só há resumo ou a imagem está ilegível.** Delimite a avaliação e liste as figuras, tabelas ou fontes necessárias.
- **Antes de enviar.** Reabra os arquivos finais e confira números, referências, figuras, paginação e localização das mudanças. Confirme as declarações de conclusão das tarefas, remova notas internas e deixe a decisão de envio com os autores.

---

[Conteúdo](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
