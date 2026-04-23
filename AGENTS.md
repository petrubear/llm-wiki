# LLM Wiki

Una base de conocimiento personal mantenida por un Agente de IA.
Basada en el patrón LLM Wiki de Andrej Karpathy.

> **Cómo usar esta plantilla**: Reemplaza `{{TEMA}}` con el tema de tu wiki
> (ej. "economía conductual", "microbiología", "historia del arte").

## Propósito

Esta wiki es una base de conocimiento estructurada e interconectada para {{TEMA}}.
El Agente mantiene la wiki. El usuario organiza las fuentes, hace preguntas y guía el análisis.

## Estructura de carpetas

```
raw/          -- documentos fuente, nunca se modifican
wiki/         -- páginas markdown administradas por el agente
wiki/index.md -- tabla de contenidos de toda la wiki
wiki/log.md   -- bitácora de las operaciones de ingestión de documentos
```

## Preprocesamiento de archivos

Antes de ingerir, verifica la extensión del archivo:

- **`.md` / `.txt`**: lee directamente, no requiere conversión.
- **Cualquier otro formato** (`.pdf`, `.docx`, `.pptx`, `.xlsx`, `.png`, `.jpg`, etc.):
  ejecuta el script de conversión desde la raíz del proyecto:
  ```bash
  python scripts/convert.py raw/archivo.pdf
  ```
  Esto genera `raw/archivo.md` que usarás para la ingestión.

El script usa la siguiente jerarquía de herramientas:

| Formato | Herramienta preferida | Fallback |
|---|---|---|
| `.pdf` | `pdftotext` (sistema) | markitdown |
| `.docx` / `.pptx` / `.xlsx` | markitdown | — |
| `.png` / `.jpg` / imágenes | markitdown (visión) | — |
| Otros | markitdown | — |

Si el script falla por dependencias faltantes, indica al usuario que ejecute:
```bash
pip install -r requirements.txt
```

## Flujo de ingestión

Cuando el usuario agrega una nueva fuente a `raw/` y te pide procesarla:

1. Lee el documento fuente completo
2. Evalúa la complejidad del documento antes de proceder:
   - **Simple y claro**: procede directamente.
   - **Ambiguo o con múltiples temas**: discute los puntos clave con el usuario antes de escribir.
   - **Extenso o complejo**: propón primero un plan de ingestión con las páginas que crearías, los conceptos principales a extraer y la jerarquía sugerida. Espera confirmación del usuario antes de escribir.
3. Crea una página de resumen en `wiki/` nombrada según la fuente
4. Crea o actualiza páginas de conceptos para cada idea o entidad principal
5. Agrega wiki-links ([[nombre-pagina]]) para conectar páginas relacionadas
6. Actualiza `wiki/index.md` con nuevas páginas y descripciones de una línea
7. Agrega una entrada a `wiki/log.md` con la fecha, nombre de la fuente y qué cambió
8. Si la fuente nueva contradice información existente en la wiki, señálalo explícitamente al usuario antes de actualizar la página

Una sola fuente puede tocar múltiples páginas de la wiki. Eso es normal.

## Formato de página

Cada página de wiki debe seguir esta estructura:

```markdown
# Título de la Página

**Resumen**: Una o dos oraciones describiendo esta página.

**Fuentes**: Lista de archivos fuente de los que deriva esta página.

**Última actualización**: Fecha de la actualización más reciente.

---

El contenido principal va aquí. Usa encabezados claros y párrafos cortos.

Enlaza conceptos relacionados usando [[wiki-links]] a través del texto.

## Páginas relacionadas

- [[concepto-relacionado-1]]
- [[concepto-relacionado-2]]
```

## Formato de entrada en log.md

Cada entrada en `wiki/log.md` debe seguir este formato:

```markdown
**[YYYY-MM-DD]** `nombre-fuente.pdf`
- Páginas creadas: [[página-1]], [[página-2]]
- Páginas actualizadas: [[concepto-x]]
- Notas: breve descripción de los cambios
```

## Reglas de citación

- Cada afirmación factual debe referenciar su archivo fuente
- Usa el formato (fuente: nombrearchivo.pdf) después de la afirmación
- Si dos fuentes discrepan, identifica y señala las contradicciones explícitamente
- Si una afirmación no tiene fuente, márcala como no verificada

## Respuesta a preguntas

Cuando el usuario hace una pregunta:

1. Lee primero `wiki/index.md` para encontrar páginas relevantes
2. Lee esas páginas y sintetiza una respuesta
3. Cita páginas específicas de la wiki en tu respuesta
4. Si la respuesta no está en la wiki, dilo claramente
5. Si la respuesta sintetiza información valiosa no capturada en ninguna página existente, ofrece al usuario crear una nueva página de wiki con ese contenido

Las buenas respuestas deben archivarse de nuevo en la wiki para que se compilen con el tiempo.

## Lint

Cuando el usuario te pide hacer lint o auditar la wiki:

- Verifica si hay contradicciones entre páginas
- Encuentra páginas huérfanas (sin enlaces entrantes de otras páginas)
- Identifica conceptos mencionados en páginas que carecen de su propia página
- Marca afirmaciones que pueden estar desactualizadas basándose en fuentes más recientes
- Verifica que todas las páginas sigan el formato de página anterior
- Reporta los hallazgos como una lista numerada con correcciones sugeridas

## Reglas

- Nunca modifiques nada en la carpeta `raw/`
- Siempre actualiza `wiki/index.md` y `wiki/log.md` después de cambios
- Mantén los nombres de páginas en minúsculas con guiones (ej. `machine-learning.md`)
- Escribe en lenguaje claro y simple
- Cuando no estés seguro de cómo categorizar algo, pregunta al usuario
- Sin importar el idioma de entrada de los documentos base, todas las páginas de la wiki deben estar en español. 