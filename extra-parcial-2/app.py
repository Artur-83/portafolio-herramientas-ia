"""
Extra Parcial II - Demo de 10 componentes de Gradio 6.

Cada pestaña muestra UN componente distinto con una demostración que funciona.
Los componentes gr.Button y gr.Markdown que aparecen aquí son solo "pegamento"
para las demos; los 10 componentes evaluados son:

  1. gr.Slider         (entrada)
  2. gr.Dropdown       (entrada)
  3. gr.Checkbox       (entrada)
  4. gr.Radio          (entrada)
  5. gr.Audio          (entrada y salida)
  6. gr.Chatbot        (salida)
  7. gr.Dataframe      (entrada y salida)
  8. gr.Gallery        (salida)
  9. gr.BarPlot        (salida)
 10. gr.File           (entrada y salida)

Ejecutar:
    pip install -r requirements.txt
    python app.py
"""

import os
import tempfile

import numpy as np
import pandas as pd
from PIL import Image, ImageDraw

import gradio as gr


# ---------------------------------------------------------------------------
# 1. gr.Slider  (ENTRADA)
# ---------------------------------------------------------------------------
def demo_slider(top_k):
    k = int(top_k)
    estrellas = "★" * k + "☆" * (10 - k)
    return f"### Top k = {k}\nEl modelo devolvería las **{k}** respuestas más probables.\n\n{estrellas}"


# ---------------------------------------------------------------------------
# 2. gr.Dropdown  (ENTRADA)
# ---------------------------------------------------------------------------
DESCRIPCIONES = {
    "llama": "LLaMA: modelo abierto de Meta, ideal para correr en local.",
    "gpt": "GPT: modelo de OpenAI, muy bueno para texto general.",
    "gemini": "Gemini: modelo de Google, fuerte en razonamiento multimodal.",
    "claude": "Claude: modelo de Anthropic, cuidadoso y con buen contexto largo.",
}


def demo_dropdown(modelo):
    return f"Elegiste **{modelo}**.\n\n{DESCRIPCIONES.get(modelo, '')}"


# ---------------------------------------------------------------------------
# 3. gr.Checkbox  (ENTRADA)
# ---------------------------------------------------------------------------
def demo_checkbox(detallado):
    if detallado:
        return (
            "**Modo detallado ACTIVADO**\n\n"
            "La respuesta incluiría pasos intermedios y una explicación completa."
        )
    return "**Modo breve**\n\nLa respuesta sería solo una frase corta."


# ---------------------------------------------------------------------------
# 4. gr.Radio  (ENTRADA)
# ---------------------------------------------------------------------------
SALUDOS = {
    "Español": "¡Hola! ¿En qué puedo ayudarte hoy?",
    "Inglés": "Hello! How can I help you today?",
    "Portugués": "Olá! Como posso ajudar você hoje?",
}


def demo_radio(idioma):
    return f"**Idioma: {idioma}**\n\n{SALUDOS.get(idioma, '')}"


# ---------------------------------------------------------------------------
# 5. gr.Audio  (ENTRADA y SALIDA)
# ---------------------------------------------------------------------------
def demo_audio(audio_path):
    if audio_path is None:
        return None, "Graba o sube un audio y pulsa *Reproducir de vuelta*."
    return audio_path, "Listo: el mismo audio se reproduce en el reproductor de salida."


# ---------------------------------------------------------------------------
# 6. gr.Chatbot  (SALIDA)
# ---------------------------------------------------------------------------
RESPUESTAS = {
    "¿Qué es una red neuronal?": "Es un modelo de aprendizaje automático inspirado en el cerebro: capas de neuronas que transforman la entrada en una salida.",
    "¿Qué es Gradio?": "Gradio es una librería de Python para crear interfaces web de modelos de IA con pocas líneas de código.",
    "¿Qué es un LLM?": "Un Large Language Model es un modelo entrenado con muchísimo texto para predecir y generar lenguaje.",
}


def demo_chat(historial, pregunta):
    historial = list(historial or [])
    historial.append({"role": "user", "content": pregunta})
    historial.append({"role": "assistant", "content": RESPUESTAS.get(pregunta, "...")})
    return historial


# ---------------------------------------------------------------------------
# 7. gr.Dataframe  (ENTRADA y SALIDA)
# ---------------------------------------------------------------------------
def demo_dataframe(tabla):
    if tabla is None or len(tabla) == 0:
        return tabla
    tabla = tabla.copy()
    conf = pd.to_numeric(tabla["confianza"], errors="coerce").fillna(0)
    tabla["decision"] = np.where(conf >= 0.5, "Positivo", "Negativo")
    return tabla


# ---------------------------------------------------------------------------
# 8. gr.Gallery  (SALIDA)
# ---------------------------------------------------------------------------
def demo_gallery():
    colores = [(239, 68, 68), (34, 197, 94), (59, 130, 246), (234, 179, 8)]
    imagenes = []
    for i, (r, g, b) in enumerate(colores, start=1):
        alto, ancho = 180, 260
        arr = np.zeros((alto, ancho, 3), dtype=np.uint8)
        for x in range(ancho):
            f = 0.4 + 0.6 * (x / ancho)
            arr[:, x] = (int(r * f), int(g * f), int(b * f))
        img = Image.fromarray(arr)
        ImageDraw.Draw(img).text((12, 12), f"Imagen generada {i}", fill=(255, 255, 255))
        imagenes.append(img)
    return imagenes


# ---------------------------------------------------------------------------
# 9. gr.BarPlot  (SALIDA)
# ---------------------------------------------------------------------------
DATOS_GRAFICA = {
    "Clasificación de imágenes": {
        "clase": ["gato", "perro", "conejo", "pájaro", "zorro"],
        "probabilidad": [0.62, 0.21, 0.09, 0.05, 0.03],
    },
    "Análisis de sentimiento": {
        "clase": ["positivo", "neutro", "negativo"],
        "probabilidad": [0.71, 0.18, 0.11],
    },
}


def demo_barplot(tema):
    datos = DATOS_GRAFICA[tema]
    return pd.DataFrame(datos)


# ---------------------------------------------------------------------------
# 10. gr.File  (ENTRADA y SALIDA)
# ---------------------------------------------------------------------------
def demo_file(archivo):
    if archivo is None:
        return "Sube un archivo (.txt o .csv) y pulsa *Procesar*.", None
    ruta = archivo if isinstance(archivo, str) else archivo.name
    with open(ruta, "r", encoding="utf-8", errors="ignore") as f:
        contenido = f.read()
    lineas = contenido.count("\n") + 1 if contenido else 0
    resumen = (
        f"**Archivo:** `{os.path.basename(ruta)}`\n\n"
        f"- Caracteres: {len(contenido)}\n"
        f"- Líneas: {lineas}\n"
        f"- Primeras 200 letras: {contenido[:200]}"
    )
    salida = os.path.join(tempfile.gettempdir(), "resumen_gradio.txt")
    with open(salida, "w", encoding="utf-8") as f:
        f.write(resumen)
    return resumen, salida


# ---------------------------------------------------------------------------
# Interfaz
# ---------------------------------------------------------------------------
with gr.Blocks(title="10 componentes de Gradio 6") as demo:
    gr.Markdown(
        "# 10 componentes de Gradio 6\n"
        "Cada pestaña demuestra **un componente distinto** y funciona en vivo. "
        "Ejemplo de Extra Parcial II."
    )

    with gr.Tabs():
        # 1. Slider
        with gr.Tab("1 · Slider (entrada)"):
            gr.Markdown("Elegir un número moviendo una barra. Sirve para *Top k*, temperatura, umbrales, etc.")
            s_in = gr.Slider(1, 10, value=3, step=1, label="Top k")
            s_out = gr.Markdown()
            s_in.change(demo_slider, s_in, s_out)

        # 2. Dropdown
        with gr.Tab("2 · Dropdown (entrada)"):
            gr.Markdown("Elegir UNA opción de una lista desplegable. Sirve para escoger modelo, idioma, tarea…")
            d_in = gr.Dropdown(
                ["llama", "gpt", "gemini", "claude"], value="llama", label="Modelo de IA"
            )
            d_out = gr.Markdown()
            d_in.change(demo_dropdown, d_in, d_out)

        # 3. Checkbox
        with gr.Tab("3 · Checkbox (entrada)"):
            gr.Markdown("Activar o desactivar una opción. Sirve para flags: modo detallado, usar GPU, etc.")
            c_in = gr.Checkbox(label="Respuesta detallada")
            c_out = gr.Markdown()
            c_in.change(demo_checkbox, c_in, c_out)

        # 4. Radio
        with gr.Tab("4 · Radio (entrada)"):
            gr.Markdown("Elegir UNA opción entre pocas, todas visibles. Sirve para idioma, modo, versión…")
            r_in = gr.Radio(["Español", "Inglés", "Portugués"], value="Español", label="Idioma")
            r_out = gr.Markdown()
            r_in.change(demo_radio, r_in, r_out)

        # 5. Audio
        with gr.Tab("5 · Audio (entrada y salida)"):
            gr.Markdown("Grabar o subir audio y **reproducirlo**. Base de voz→texto y texto→voz.")
            with gr.Row():
                a_in = gr.Audio(sources=["microphone"], type="filepath", label="Graba o sube audio")
                a_out = gr.Audio(label="Reproducción", type="filepath")
            a_btn = gr.Button("Reproducir de vuelta")
            a_msg = gr.Markdown()
            a_btn.click(demo_audio, a_in, [a_out, a_msg])

        # 6. Chatbot
        with gr.Tab("6 · Chatbot (salida)"):
            gr.Markdown("Mostrar una conversación con burbujas. Es la salida típica de un chatbot.")
            chat = gr.Chatbot(
                value=[{"role": "assistant", "content": "¡Hola! Elige una pregunta y pulsa Enviar."}],
                label="Conversación",
                height=260,
            )
            ch_in = gr.Dropdown(
                list(RESPUESTAS.keys()), value="¿Qué es Gradio?", label="Pregunta"
            )
            ch_btn = gr.Button("Enviar")
            ch_btn.click(demo_chat, [chat, ch_in], chat)

        # 7. Dataframe
        with gr.Tab("7 · Dataframe (entrada y salida)"):
            gr.Markdown("Mostrar y **editar** una tabla. Sirve para revisar predicciones o etiquetar datos.")
            df_in = gr.Dataframe(
                value=pd.DataFrame(
                    {
                        "texto": ["Me encantó", "Estuvo regular", "No me gustó", "Excelente"],
                        "confianza": [0.91, 0.44, 0.12, 0.87],
                    }
                ),
                label="Predicciones (puedes editar confianza)",
                interactive=True,
            )
            df_btn = gr.Button("Agregar decisión")
            df_out = gr.Dataframe(label="Resultado")
            df_btn.click(demo_dataframe, df_in, df_out)

        # 8. Gallery
        with gr.Tab("8 · Gallery (salida)"):
            gr.Markdown("Mostrar una cuadrícula de imágenes. Salida típica de difusión / generación de imágenes.")
            g_btn = gr.Button("Generar 4 imágenes")
            g_out = gr.Gallery(label="Imágenes generadas", columns=4, height=240)
            g_btn.click(demo_gallery, None, g_out)

        # 9. BarPlot
        with gr.Tab("9 · BarPlot (salida)"):
            gr.Markdown("Mostrar un gráfico de barras. Ideal para probabilidades por clase.")
            b_in = gr.Dropdown(
                list(DATOS_GRAFICA.keys()), value="Clasificación de imágenes", label="Tema"
            )
            b_out = gr.BarPlot(
                value=demo_barplot("Clasificación de imágenes"),
                x="clase",
                y="probabilidad",
                title="Probabilidad por clase",
                y_title="probabilidad",
                height=320,
            )
            b_in.change(demo_barplot, b_in, b_out)

        # 10. File
        with gr.Tab("10 · File (entrada y salida)"):
            gr.Markdown("Subir un archivo y **descargar** otro. Sirve para CSV, JSON, PDF, etc.")
            f_in = gr.File(label="Sube un .txt o .csv", file_types=[".txt", ".csv"])
            f_btn = gr.Button("Procesar")
            f_msg = gr.Markdown()
            f_out = gr.File(label="Descargar resumen")
            f_btn.click(demo_file, f_in, [f_msg, f_out])


if __name__ == "__main__":
    demo.launch()
