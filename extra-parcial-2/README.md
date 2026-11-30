# Extra Parcial II — Diez componentes de Gradio 6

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


