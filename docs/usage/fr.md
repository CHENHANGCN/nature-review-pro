# Nature Review Pro · De la relecture simulée à la vérification des corrections

[Guide d’utilisation](../../USAGE.md) · [v1.1.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0.zip) · [Guide hors ligne](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0-guide.html)

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Español](es.md) · **Français** · [Deutsch](de.md) · [Português (Brasil)](pt-BR.md)

Essayez d’abord une phrase fictive. Les sections 1 et 2 présentent l’installation et les pièces à réunir. Si vous avez déjà reçu les avis des rapporteurs, passez à la section 6. Chaque consigne peut être utilisée séparément avec les pièces indiquées.


[01 Premiers pas](#install) · [02 Documents](#prepare) · [03 Relecture complète](#review) · [04 Points précis](#checks) · [05 Lire le rapport](#report) · [06 Réponse et révision](#response) · [07 Scripts](#scripts) · [08 Dépannage](#help)

<details>
<summary>Liste des consignes · 01–12</summary>

- [01 Relire une phrase du résumé](#p01)
- [02 Article de recherche](#p02)
- [03 Revue narrative](#p03)
- [04 Revue systématique ou méta-analyse](#p04)
- [05 Dénominateurs et unités](#p05)
- [06 Figure et légende](#p06)
- [07 Affirmations et références](#p07)
- [08 Un seul point de vue](#p08)
- [09 Appliquer les seules corrections approuvées](#p09)
- [10 Préparer une réponse point par point](#p10)
- [11 Vérifier chaque engagement](#p11)
- [12 Distinguer le courrier des notes internes](#p12)

</details>

<a name="install"></a>

## 01　Installer le module et faire un essai

1. Téléchargez [l’archive v1.1.0](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.1.0/nature-review-pro-v1.1.0.zip) et extrayez le dossier `nature-review-pro` en entier. Choisissez un emplacement personnel ou propre au projet dans le [guide des compétences de Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - Racine du projet　`.agents/skills/nature-review-pro/SKILL.md`
2. Vérifiez que `SKILL.md` côtoie `agents`, `references` et `scripts`. Si une copie fonctionne déjà dans `~/.codex/skills` ou `$CODEX_HOME/skills`, conservez cette installation sans la dupliquer.
3. Dans une nouvelle conversation, saisissez `$nature-review-pro`. Si le module est absent, vérifiez que deux dossiers du même nom ne sont pas imbriqués puis relancez Codex. Le premier essai se fait sans pièce jointe ni commande Python.

<a name="p01"></a>

### 01　Relire une phrase du résumé

```text
$nature-review-pro Commentez cet exemple fictif en français, uniquement dans la
conversation. Les étudiants ont choisi de participer ou non à un atelier. Ont remis
leur travail à temps 42 des 60 participants et 30 des 60 non-participants. Le résumé
indique « The workshop increased on-time submission by 20%. » Vérifiez le calcul et la
formulation causale, puis proposez une phrase de remplacement en anglais.
```

**Résultat à rechercher**　Les proportions de 70 % et 50 % diffèrent de 20 points de pourcentage. Rapporté à 50 %, l’écart relatif vaut 40 %. La motivation peut influencer à la fois la participation et la ponctualité. Ces deux proportions ne suffisent pas pour attribuer l’écart à l’atelier.

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　Choisir une tâche et réunir les pièces

| Objectif | Pièces utiles | Résultat attendu |
| --- | --- | --- |
| Examiner un extrait | Passage et tableau ou figure avec sa légende | Avis ciblé et reformulation |
| Relire avant soumission | Une version du manuscrit, figures, tableaux, annexes et éventuelles consignes de la revue | Avis simulés, vérifications et plan de révision |
| Répondre aux avis | Courrier numéroté, original et modifications disponibles | Projet de réponse et questions aux auteurs |
| Contrôler les corrections | Courrier, original, version révisée et réponse éventuelle | État de chaque point et emplacement des preuves |

Précisez le nom et la date de la version. Pour une première lecture indépendante, gardez les avis antérieurs à part. Utilisez des documents désidentifiés dans un espace autorisé. Gardez manuscrits inédits, courriers et données personnelles hors du dépôt public et des Issues. La simulation ne prédit pas la décision de la revue.

Vous pouvez demander une explication en français et des reformulations dans la langue du manuscrit. La version 1.1.0 propose deux langues pour les intitulés fixes du rapport exporté, l’anglais (`en`) et le chinois (`zh`).

<a name="review"></a>

## 03　Adapter la lecture au type d’article

Les trois angles habituels portent sur les preuves et les statistiques, l’originalité et les autres interprétations possibles, puis la rédaction et les figures. Les avis sur une même version sont finalisés avant la vérification des preuves. Il faut au moins deux lectures indépendantes, dans des contextes isolés, pour qualifier un problème de commun. Tout contexte partagé doit être signalé. Une seule remarque peut être déterminante.

<a name="p02"></a>

### 02　Article de recherche

```text
$nature-review-pro Réalisez une évaluation simulée complète avant soumission.
Identifiez le plan d’étude, l’unité d’analyse indépendante et le critère principal. La
comparaison centrale justifie-t-elle la conclusion ? Précisez l’apport à préserver et
la limite qui pèse le plus sur l’interprétation. Conservez l’original. Produisez un
rapport Word et Markdown avec des titres en anglais, des commentaires en français et
des corrections dans la langue du manuscrit.
```

<a name="p03"></a>

### 03　Revue narrative

```text
$nature-review-pro Repérez un paragraphe qui explique les divergences entre études et
un autre qui énumère des références. Cherchez un élément de preuve direct et un
contre-exemple à la thèse centrale. Précisez les limites de la recherche si l’un
manque. Proposez un plan qui conserve les résultats négatifs.
```

<a name="p04"></a>

### 04　Revue systématique ou méta-analyse

```text
$nature-review-pro Comparez le protocole, le diagramme de sélection, le tableau des
études incluses et le graphique en forêt. Contrôlez les effectifs, les recoupements de
cohortes, le sens des effets et l’interprétation de l’hétérogénéité. Distinguez les
calculs reproductibles des points nécessitant de nouvelles données ou analyses.
```

<a name="checks"></a>

## 04　Cibler une vérification

<a name="p05"></a>

### 05　Dénominateurs et unités

```text
$nature-review-pro Retrouvez les chiffres clés dans le résumé, les résultats et le
tableau 1. Indiquez valeur publiée, numérateur, dénominateur, opération, arrondi et
unité. Distinguez personnes et observations. Si le dénominateur varie, vérifiez
d’abord les données manquantes et les temps de suivi.
```

<a name="p06"></a>

### 06　Figure et légende

```text
$nature-review-pro Lisez d’abord la figure 2 et sa légende seules. Décrivez ce qu’on
peut en déduire. Vérifiez ensuite les axes, unités, groupes, origine du temps, barres
d’erreur et flèches au regard des méthodes et du texte. Distinguez les éléments à
redessiner des précisions à apporter dans la légende. Proposez une nouvelle légende.
```

<a name="p07"></a>

### 07　Affirmations et références

```text
$nature-review-pro Retenez les trois références dont dépend le plus la conclusion.
Vérifiez la population, le comparateur, le critère et les réserves en priorité dans
les textes intégraux fournis. Si la recherche est autorisée, utilisez uniquement des
identifiants publics ou des termes non confidentiels. Indiquez si vous avez lu le
texte intégral, le résumé ou la notice. Proposez une formulation étayée pour chaque
affirmation.
```

<a name="p08"></a>

### 08　Un seul point de vue

```text
$nature-review-pro Lisez uniquement le titre, le résumé et la conclusion du point de
vue d’une autre discipline. Relevez la phrase la plus équivoque, expliquez comment
elle pourrait modifier la compréhension de la thèse et proposez une correction
minimale dans la conversation.
```

<a name="report"></a>

## 05　Passer du rapport aux corrections

Commencez par l’avis général et la première action. Dans [l’exemple de rapport](../examples/review-report.md), `R1-M1` désigne un point majeur du premier rapporteur. Un `m` minuscule signale un point mineur. `A1` consigne le calcul et `A2` confirme le problème de formulation. La tâche `T1` regroupe `R1-M1` et `A2`.

| Code | Suite à donner |
| --- | --- |
| `P0` | Lever un obstacle à la thèse centrale ou limiter la portée de la conclusion. |
| `P1` | Corriger une interprétation importante. Une phrase peut suffire. |
| `P2` | Corriger un terme, une étiquette ou un détail de mise en page. |
| `checked / confirmed` | Respectivement, concordance avec la source ou problème avéré. |
| `uncertain / missing` | Preuve ambiguë ou document indisponible. Préciser la raison. |

`pending` signifie que la tâche reste ouverte et `drafted` qu’une rédaction est proposée. Indiquez ce qui reste à vérifier (`check`), à terminer (`partial`) ou à reprendre (`deferred`). `verified` exige un passage vérifiable dans la version corrigée et `retained` un motif de conserver le texte.

<a name="p09"></a>

### 09　Appliquer les seules corrections approuvées

```text
$nature-review-pro Conservez les avis définitifs et appliquez uniquement la tâche T1
approuvée dans une nouvelle copie. Préservez l’original. Vérifiez la cohérence du
résumé, du texte, de la conclusion et des figures. Donnez l’emplacement, l’ancien
texte et le nouveau. Laissez en attente les points qui exigent des données ou une
décision des auteurs.
```

<a name="response"></a>

## 06　Répondre aux rapporteurs et contrôler la révision

Pour l’exercice 10, utilisez le [courrier fictif](../examples/comments.md) et [l’original](../examples/original.md). Ajoutez la [version révisée](../examples/revised.md) pour l’exercice 11. Conservez les courriers réels séparément, avec les rôles, le tour d’évaluation et la numérotation.

<a name="p10"></a>

### 10　Préparer une réponse point par point

```text
$nature-review-pro Rédigez un projet dans la langue du courrier, selon son ordre et sa
numérotation. Répondez à chaque volet des questions multiples. Distinguez les
modifications vérifiées des actions prévues. Précisez les emplacements ou les preuves
manquantes. Isolez les questions aux auteurs. N’inventez ni pages, ni lignes, ni
résultats.
```

<a name="p11"></a>

### 11　Vérifier chaque engagement

```text
$nature-review-pro Comparez le courrier, l’original et la révision. Classez les points
comme résolus, partiellement résolus, non résolus ou à confirmer. Localisez et citez
les contradictions restantes. Vérifiez que les modifications du résumé ont été
reportées dans la conclusion et les légendes. Sans original, limitez-vous au contenu
présent.
```

Comparez le [projet de réponse](../examples/response-report.md) au [contrôle de la révision](../examples/recheck-report.md). `C1.1` est vérifié, puisque les effectifs figurent dans le résumé. `C1.2` reste partiel, car « increased » subsiste dans la conclusion.

<a name="p12"></a>

### 12　Distinguer le courrier des notes internes

```text
$nature-review-pro Préparez une brève lettre à la rédaction et une réponse détaillée
dans la langue du courrier. Décrivez les modifications documentées et motivez les
désaccords. Réservez les priorités, tâches et questions ouvertes aux notes des
auteurs. Signalez les obstacles à l’envoi. Laissez les documents sans signature et ne
les envoyez pas.
```

<a name="scripts"></a>

## 07　Exercice facultatif avec les scripts

La conversation suffit pour un usage courant. Pour reproduire les exemples, extrayez les [sources de main](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip) et exécutez ces commandes à la racine du dépôt. Les fichiers de `docs/examples` sont distincts du ZIP d’installation. Utilisez Python 3.9 ou ultérieur et remplacez `python` par `python3` si nécessaire. Les trois premières commandes utilisent la bibliothèque standard. Les deux dernières nécessitent `python-docx`.

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

Les premières commandes valident la relecture, créent un fichier Markdown et valident la réponse. Les deux dernières créent chacune un document Word et son équivalent Markdown. Passez à `--revised` la version effectivement relue. Le script vérifie la structure des enregistrements ainsi que la présence et la taille du fichier. Le contenu reste à contrôler. L’exemple intègre `reviews`, donc omettez `--review`. Gardez les vrais dossiers hors du dépôt public.

<a name="help"></a>

## 08　Dépannage et vérifications finales

- **Fichier Word absent.** Exécutez `python -m pip install python-docx` dans le même environnement ou utilisez `--md-only` avec une destination `.md`.
- **Fichier déjà présent.** Choisissez un nouveau nom et vérifiez les chemins `.md` et `.docx`.
- **`No disposition`.** Vérifiez dans `tasks[].refs` que chaque avis, commentaire et problème confirmé est associé à une décision.
- **Résumé seul ou image illisible.** Délimitez l’examen et énumérez les figures, tableaux ou sources nécessaires.
- **Avant l’envoi.** Rouvrez les fichiers définitifs, contrôlez chiffres, références, figures, pagination et emplacements. Vérifiez les modifications annoncées et retirez les notes internes. La décision d’envoi revient aux auteurs.

---

[Sommaire](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
