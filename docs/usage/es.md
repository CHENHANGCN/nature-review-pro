# Nature Review Pro · De la revisión simulada a la verificación del manuscrito corregido

[Guía de uso](../../USAGE.md) · [v1.0.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) · [Guía sin conexión](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0-guide.html)

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · **Español** · [Français](fr.md) · [Deutsch](de.md) · [Português (Brasil)](pt-BR.md)

Prueba el flujo con una frase ficticia antes de compartir un manuscrito. Las secciones 1 y 2 cubren la instalación y los materiales. Si ya tienes una carta de evaluación, ve a la sección 6. Cada instrucción se puede usar por separado con los archivos correspondientes.


[01 Primer uso](#install) · [02 Materiales](#prepare) · [03 Revisión completa](#review) · [04 Controles puntuales](#checks) · [05 Leer el informe](#report) · [06 Respuestas y revisión](#response) · [07 Scripts](#scripts) · [08 Solución de problemas](#help)

<details>
<summary>Instrucciones · 01–12</summary>

- [01 Revisar una frase del resumen](#p01)
- [02 Investigación original](#p02)
- [03 Revisión narrativa](#p03)
- [04 Revisión sistemática o metaanálisis](#p04)
- [05 Denominadores y unidades](#p05)
- [06 Figura y leyenda](#p06)
- [07 Afirmaciones y citas](#p07)
- [08 Una sola perspectiva](#p08)
- [09 Aplicar solo los cambios aceptados](#p09)
- [10 Redactar la respuesta punto por punto](#p10)
- [11 Comprobar cada compromiso](#p11)
- [12 Separar la carta de las notas internas](#p12)

</details>

<a name="install"></a>

## 01　Instalación y primera prueba

1. Descarga el [ZIP de la versión 1.0.0](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) y extrae la carpeta `nature-review-pro` completa. Elige una ubicación personal o de proyecto según la [guía de habilidades de Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - Carpeta del proyecto　`.agents/skills/nature-review-pro/SKILL.md`
2. Comprueba que `SKILL.md` esté al mismo nivel que `agents`, `references` y `scripts`. Si Codex ya reconoce una copia en `~/.codex/skills` o `$CODEX_HOME/skills`, conserva esa instalación y evita duplicados.
3. Escribe `$nature-review-pro` en una conversación nueva. Si no aparece, comprueba que no haya dos carpetas anidadas con el mismo nombre y reinicia Codex. Para esta prueba no necesitas adjuntos ni comandos de Python.

<a name="p01"></a>

### 01　Revisar una frase del resumen

```text
$nature-review-pro Evalúa este ejemplo ficticio en español y responde solo en el chat.
Los estudiantes eligieron si asistir a un taller. Entregaron la tarea a tiempo 42 de
los 60 asistentes y 30 de los 60 no asistentes. El resumen dice “The workshop
increased on-time submission by 20%.” Comprueba el cálculo y la atribución causal.
Propón una frase en inglés para sustituirla.
```

**Cómo interpretar la respuesta**　Las proporciones son del 70 % y del 50 %. La diferencia absoluta es de 20 puntos porcentuales y la relativa, tomando el 50 % como referencia, es del 40 %. La motivación podría influir tanto en la asistencia como en la puntualidad. Estas dos proporciones por sí solas no permiten atribuir la diferencia al taller.

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　Elegir la tarea y preparar los archivos

| Objetivo | Material útil | Resultado esperado |
| --- | --- | --- |
| Comprobar un pasaje | Texto y tabla o figura con su leyenda | Evaluación acotada y redacción alternativa |
| Revisar antes del envío | Una versión del manuscrito, figuras, tablas, anexos y normas de la revista si las hay | Revisiones simuladas, comprobaciones y plan de cambios |
| Responder a los comentarios | Carta numerada, original y cambios disponibles | Borrador punto por punto y dudas para los autores |
| Verificar los cambios | Carta, original, versión revisada y respuesta si existe | Estado de cada comentario y ubicación de la evidencia |

Indica el nombre y la fecha de la versión. En una primera lectura independiente, guarda aparte las evaluaciones anteriores. Usa materiales desidentificados en un entorno autorizado. Mantén los originales inéditos, la correspondencia y los datos personales fuera del repositorio público y de Issues. Esta simulación no predice decisiones editoriales.

Puedes pedir explicaciones en español y cambios en el idioma del manuscrito. En la versión 1.0.0, el exportador ofrece encabezados fijos en inglés (`en`) y chino (`zh`). Elige uno para los archivos.

<a name="review"></a>

## 03　Adaptar la revisión al tipo de artículo

Las tres perspectivas habituales examinan evidencia y estadística, originalidad y explicaciones alternativas, y redacción y figuras. Todas leen la misma versión y cierran sus informes antes de la comprobación final. Solo cabe hablar de acuerdo si al menos dos evaluadores detectan el mismo problema de forma independiente en contextos aislados. Si comparten contexto, debe indicarse. Una sola observación puede ser decisiva.

<a name="p02"></a>

### 02　Investigación original

```text
$nature-review-pro Haz una revisión simulada completa antes del envío. Identifica el
diseño, la unidad independiente de análisis y la variable principal. Evalúa si la
comparación respalda la conclusión. Destaca la aportación que conviene preservar y la
limitación que más afecta a la interpretación. Conserva el original. Entrega Word y
Markdown con encabezados en inglés, comentarios en español y cambios en el idioma del
manuscrito.
```

<a name="p03"></a>

### 03　Revisión narrativa

```text
$nature-review-pro Identifica un párrafo que explique las discrepancias entre estudios
y otro que solo enumere referencias. Busca evidencia directa y un contraejemplo para
la tesis central. Si falta alguno, delimita lo que pudiste comprobar. Propón una
estructura que conserve los resultados negativos.
```

<a name="p04"></a>

### 04　Revisión sistemática o metaanálisis

```text
$nature-review-pro Contrasta el protocolo, el diagrama de selección, la tabla de
estudios incluidos y el diagrama de bosque. Revisa los recuentos, el solapamiento de
cohortes, la dirección de los efectos y la explicación de la heterogeneidad. Distingue
lo recalculable de lo que exige más datos o un nuevo análisis.
```

<a name="checks"></a>

## 04　Hacer una comprobación puntual

<a name="p05"></a>

### 05　Denominadores y unidades

```text
$nature-review-pro Coteja las cifras esenciales del resumen, los resultados y la tabla
1. Muestra valor publicado, numerador, denominador, operación, redondeo y unidad.
Distingue personas de observaciones. Si cambia el denominador, comprueba primero las
pérdidas y los momentos de seguimiento.
```

<a name="p06"></a>

### 06　Figura y leyenda

```text
$nature-review-pro Lee primero solo la figura 2 y su leyenda. Explica qué se puede
deducir. Contrasta después ejes, unidades, grupos, origen temporal, barras de error y
flechas con los métodos y el texto. Distingue los elementos que requieren redibujarse
de los que se aclaran en la leyenda. Propón una leyenda revisada.
```

<a name="p07"></a>

### 07　Afirmaciones y citas

```text
$nature-review-pro Elige las tres citas que más podrían modificar la conclusión.
Comprueba población, comparación, desenlace y matices, empezando por los textos
completos adjuntos. Si se permite buscar, usa solo identificadores públicos o términos
no confidenciales. Indica si leíste el texto completo, el resumen o la ficha
bibliográfica y propone una redacción justificada en cada caso.
```

<a name="p08"></a>

### 08　Una sola perspectiva

```text
$nature-review-pro Lee únicamente el título, el resumen y la conclusión desde la
perspectiva de otra disciplina. Señala la frase más ambigua, explica cómo alteraría la
interpretación de la tesis central y propón un ajuste mínimo. Responde en el chat
desde esa única perspectiva.
```

<a name="report"></a>

## 05　Convertir el informe en cambios

Lee la valoración general y la primera acción. En el [ejemplo de revisión](../examples/review-report.md), `R1-M1` es una observación mayor del primer evaluador. La `m` minúscula indica un punto menor. `A1` registra el cálculo y `A2` confirma el problema de redacción. La tarea `T1` reúne `R1-M1` y `A2` en una sola corrección.

| Código | Cómo actuar |
| --- | --- |
| `P0` | Resuelve el obstáculo que afecta a la tesis central o limita la conclusión. |
| `P1` | Corrige una interpretación importante. A veces basta una frase. |
| `P2` | Ajusta un término, una etiqueta o un detalle de formato. |
| `checked / confirmed` | Respectivamente, concordancia con la fuente o problema confirmado. |
| `uncertain / missing` | Evidencia ambigua o material ausente. Anota el motivo. |

`pending` indica una tarea abierta y `drafted` una propuesta redactada. Para `check`, `partial` y `deferred`, especifica qué queda por confirmar, completar o retomar. `verified` exige evidencia en la versión revisada y `retained` una justificación para mantener el texto.

<a name="p09"></a>

### 09　Aplicar solo los cambios aceptados

```text
$nature-review-pro Conserva el informe original y aplica solo la tarea T1 acordada en
una copia nueva. Comprueba la coherencia entre resumen, texto, conclusión y figuras.
Indica ubicación, frase anterior y nueva redacción. Deja abiertos los puntos que
requieran datos o decisiones de los autores.
```

<a name="response"></a>

## 06　Responder y verificar la revisión

Practica el punto 10 con la [carta ficticia](../examples/comments.md) y el [original](../examples/original.md). Añade la [versión corregida](../examples/revised.md) para el punto 11. Separa la correspondencia real y conserva la identificación del editor, el revisor, la ronda y la numeración.

<a name="p10"></a>

### 10　Redactar la respuesta punto por punto

```text
$nature-review-pro Prepara una respuesta en el idioma de la carta respetando el orden
y la numeración. Contesta cada parte de los comentarios compuestos. Distingue cambios
verificados de acciones previstas. Cita ubicaciones o señala qué evidencia falta.
Separa las preguntas para los autores. No inventes páginas, líneas ni resultados.
```

<a name="p11"></a>

### 11　Comprobar cada compromiso

```text
$nature-review-pro Compara carta, original y revisión. Marca cada punto como resuelto,
parcial, pendiente o por confirmar. Localiza y cita las contradicciones restantes.
Comprueba que la conclusión y las leyendas reflejen los cambios del resumen. Si falta
el original, evalúa solo la cobertura de la versión actual.
```

Compara el [borrador de respuesta](../examples/response-report.md) y el [informe de verificación](../examples/recheck-report.md). `C1.1` está resuelto porque el resumen ya incluye los recuentos. `C1.2` sigue parcialmente resuelto porque la conclusión conserva “increased”.

<a name="p12"></a>

### 12　Separar la carta de las notas internas

```text
$nature-review-pro Prepara una nota breve al editor y una respuesta punto por punto en
el idioma de la carta. Describe los cambios documentados y explica los desacuerdos.
Separa las prioridades internas, las tareas y las dudas para los autores. Señala qué
impide el envío. Deja los documentos sin firmar ni enviar.
```

<a name="scripts"></a>

## 07　Ejercicio opcional con los informes

Para el uso habitual basta el chat. Para reproducir los ejemplos, extrae el [código de main](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip) y ejecuta los comandos desde la raíz del repositorio. `docs/examples` se distribuye por separado del ZIP de la habilidad. Usa Python 3.9 o posterior y sustituye `python` por `python3` si hace falta. Los tres primeros comandos usan la biblioteca estándar. Los dos últimos requieren `python-docx`.

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

Los primeros pasos validan la revisión, generan Markdown y validan la respuesta. Cada uno de los dos últimos genera Word y Markdown. Indica con `--revised` el archivo que has comprobado. El programa valida la estructura de los registros y la existencia y tamaño del archivo. Verifica el contenido personalmente. El ejemplo incorpora `reviews`, así que omite `--review`. Guarda los casos reales fuera del repositorio público.

<a name="help"></a>

## 08　Solución de problemas y comprobación final

- **Falta Word.** Ejecuta `python -m pip install python-docx` en el mismo entorno o usa `--md-only` con un destino `.md`.
- **Ya existe la salida.** Elige un nombre nuevo y revisa las rutas `.md` y `.docx`.
- **`No disposition`.** Comprueba en `tasks[].refs` que cada observación, comentario y problema confirmado tenga una decisión asociada.
- **Solo hay un resumen o la imagen es ilegible.** Limita el alcance y enumera las figuras, tablas o fuentes que faltan.
- **Antes del envío.** Abre los archivos finales. Comprueba cifras, citas, figuras, paginación y ubicaciones. Verifica cada declaración de cambio, elimina notas internas y deja la decisión de envío en manos de los autores.

---

[Índice](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
