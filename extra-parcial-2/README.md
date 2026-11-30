# Extra Parcial II — Diez componentes de Gradio 6

**Formato elegido:** una **app funcional** de Gradio (`app.py`) que demuestra en vivo los diez componentes, acompañada de esta tabla en Markdown (se ve como tabla en GitHub).

> Ejecuta `python app.py` y abre la URL que imprime la consola. Cada pestaña es un componente distinto con su demostración.

Requisitos: `pip install -r requirements.txt`

| # | Componente | Entrada o salida | Para qué sirve | En qué proyecto de IA lo usarías | Ejemplo de código |
|---|---|---|---|---|---|
| 1 | `gr.Slider` | Entrada | Elegir un número moviendo una barra | Ajustar cuántas respuestas muestra un modelo | `gr.Slider(1, 10, value=3, label="Top k")` |
| 2 | `gr.Dropdown` | Entrada | Elegir una opción de una lista desplegable | Seleccionar qué modelo de IA usar | `gr.Dropdown(["llama", "gpt"], label="Modelo")` |
| 3 | `gr.Checkbox` | Entrada | Activar o desactivar una opción (sí/no) | Encender el modo de respuesta detallada | `gr.Checkbox(label="Respuesta detallada")` |
| 4 | `gr.Radio` | Entrada | Elegir una sola opción entre pocas visibles | Elegir el idioma de la respuesta | `gr.Radio(["Español", "Inglés"], label="Idioma")` |
| 5 | `gr.Audio` | Entrada y salida | Grabar o subir audio y reproducirlo | Reconocimiento de voz (voz→texto) y texto→voz | `gr.Audio(sources=["microphone"], type="filepath")` |
| 6 | `gr.Chatbot` | Salida | Mostrar una conversación con burbujas | Mostrar el historial de un chatbot | `gr.Chatbot(label="Chat")` |
| 7 | `gr.Dataframe` | Entrada y salida | Mostrar y editar una tabla de datos | Revisar y corregir las predicciones de un modelo | `gr.Dataframe(value=df, interactive=True)` |
| 8 | `gr.Gallery` | Salida | Mostrar una cuadrícula de imágenes | Enseñar las imágenes generadas por una IA | `gr.Gallery(columns=4, label="Imágenes")` |
| 9 | `gr.BarPlot` | Salida | Dibujar un gráfico de barras | Ver la probabilidad de cada clase de un clasificador | `gr.BarPlot(value=df, x="clase", y="prob")` |
| 10 | `gr.File` | Entrada y salida | Subir y descargar archivos | Subir un CSV para analizarlo y bajar el resultado | `gr.File(label="Sube tu archivo")` |

**Resumen de tipos:** 5 de entrada (`Slider`, `Dropdown`, `Checkbox`, `Radio`, `File`), 4 de salida (`Chatbot`, `Gallery`, `BarPlot`, `File`) y 3 que sirven para las dos cosas (`Audio`, `Dataframe`, `File`). Se cumple el mínimo de 3 de entrada y 3 de salida.

## Cuándo usar cada uno

- **gr.Slider** — cuando el valor es numérico y conviene *sentir* el rango (Top k, temperatura, umbral de confianza).
- **gr.Dropdown** — cuando hay muchas opciones y solo se elige una (modelo, tarea, dataset).
- **gr.Checkbox** — para una decisión binaria: activar o no una función (GPU, modo detallado).
- **gr.Radio** — cuando son pocas opciones y quieres que todas se vean (idioma, versión).
- **gr.Audio** — cualquier app de voz: entrada por micrófono y/o salida de audio.
- **gr.Chatbot** — la salida obligada de un asistente conversacional.
- **gr.Dataframe** — cuando el resultado es tabular y el usuario puede corregirlo (etiquetado, revisión).
- **gr.Gallery** — para mostrar varias imágenes a la vez (generación, resultados de un modelo visual).
- **gr.BarPlot** — para comparar probabilidades o conteos por categoría de forma visual.
- **gr.File** — para subir documentos/CSV y devolver un archivo procesado para descargar.

## Nota

`gr.Button` y `gr.Markdown` aparecen solo como apoyo dentro de la app; **no** cuentan como componentes evaluados. Los diez que se evalúan son los de la tabla. No se usan `gr.Image`, `gr.Label` ni `gr.Textbox`.

## Estructura

```
extra-parcial-2/
├── README.md          # esta tabla + guía
├── app.py             # app con los 10 componentes funcionando
└── requirements.txt   # dependencias
```
