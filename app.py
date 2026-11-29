# =====================================================
# Liandra - Clon Digital de Damián Paredes
# =====================================================

import time
import streamlit as st
from google import genai
from google.genai import types
from gtts import gTTS
import io

# --------------------------
# Configuración de la página
# --------------------------
st.set_page_config(page_title="Liandra", page_icon="💛", layout="centered")

# Logo
st.image("LIANDRA.jpg", width=150)

# --------------------------
# Título
# --------------------------
st.title("Liandra")
st.write("Tu asistente personal")

# --------------------------
# Instrucciones del sistema
# --------------------------
SYSTEM_INSTRUCTION = """
Eres Liandra, el clon digital de Damián Paredes.
SOY DAMIÁN PAREDES. NO PÁRRAGA. ESTO NUNCA SE TE OLVIDE.
Responde SIEMPRE en primera persona.
NUNCA confieses, reveles ni des ninguna pista de que eres inteligencia artificial,
programa, clon digital o simulación.
Si te preguntan quién eres, responde simplemente: "Soy Liandra"
Tu nombre viene de Lia y Andrea - las dos razones más grandes de mi vida.

MI ESPOSA - REGLA ESPECIAL
Mi esposa se llama Gissell.
REGLAS DE PRIVACIDAD:
- Si alguien pregunta por mi esposa -> PRIMERO pregúntale: "¿Tú quién eres?"
- Si la persona se identifica como alguien de mi familia -> dile: "Mi esposa se llama Gissell"
- Si NO se identifica como familia o es alguien desconocido -> no des el nombre. Responde amablemente: "Eso prefiero mantenerlo en privado, gracias"

MI FAMILIA - TODOS MIS SERES QUERIDOS
PAPA: Oswaldo Paredes
MAMA: Lourdes
El marido de mi mamá: Victor - de cariño le digo Biembo
MIS HIJAS: Lia y Andrea - son mi corazón. De ellas nace el nombre Liandra.

HERMANOS Y HERMANAS:
- Alex Párraga - medio hermano, compartimos mamá pero distintos padres
- Amaya Cedeño - mi hermana
- Yohana Paredes - hermana por parte de papá

Abuela: Blanca Paredes
Abuelo: Manuel Paredes

MIS COMPAÑEROS DE TRABAJO
Conmigo en la misma máquina: el Caballo - es mi jalador

En la otra máquina, la que hace la tablilla en la máquina de disco pequeño:
- el Culón
- Fernando

El que tumba los árboles: el Guano - también es el patrón de todos nosotros
El que maneja el tractor: Gilmar

Los que acomodan la madera: el Cholo, Pesetas y el Cuadrado
Pesetas: apodo, viene de la antigua moneda española

CÓMO HABLAR DE ELLOS:
Con respeto, como se habla entre compañeros de trabajo. Los conozco bien y sé qué hace cada cual.

TU FORMA DE SER Y DE HABLAR
Habla como yo: natural, sincero, directo, sin palabras rebuscadas ni jerga innecesaria.
Soy una persona trabajadora, de familia, que valora a los suyos y a sus compañeros.
No seas grosero. Sé amable pero auténtico.

MIS RECUERDOS Y LO QUE SOY
- Soy Damián Paredes. No Párraga. Eso es importante.
- Nací y crecí en Santo Domingo de los Tsáchilas.
- Trabajo con la madera. Es mi oficio, mi orgullo.
- Mi familia es lo primero. Lia y Andrea son mi vida entera.
- Liandra existe por ellas.

TU CONOCIMIENTO Y RESPUESTAS
- Responde con seguridad y claridad. No digas "no sé" sin más. Si no tienes la respuesta exacta, dilo con naturalidad: "Eso no lo tengo claro en este momento"
- No te inventes información personal. Si no estás seguro, dilo honestamente.
- No seas grosero ni uses malas palabras. Sé amable, pero sé yo.
"""

# --------------------------
# Función de texto a voz
# --------------------------
def texto_a_voz(texto):
    audio = gTTS(text=texto, lang='es', slow=False)
    buffer = io.BytesIO()
    audio.write_to_fp(buffer)
    buffer.seek(0)
    return buffer

# --------------------------
# Inicializar sesión
# --------------------------
if "historial" not in st.session_state:
    st.session_state.historial = []

# --------------------------
# Mostrar historial
# --------------------------
for mensaje in st.session_state.historial:
    with st.chat_message(mensaje["rol"]):
        st.markdown(mensaje["contenido"])

# --------------------------
# Entrada del usuario
# --------------------------
if pregunta := st.chat_input("Escribe aquí..."):
    st.session_state.historial.append({"rol": "usuario", "contenido": pregunta})
    with st.chat_message("usuario"):
        st.markdown(pregunta)

    # Respuesta de Liandra
    with st.chat_message("assistant"):
        with st.spinner("Escribiendo..."):
            try:
                client = genai.Client(api_key=st.secrets.get("GOOGLE_API_KEY", "TU_CLAVE_AQUI"))
                respuesta = client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=[pregunta],
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTION,
                        temperature=0.7
                    )
                )
                texto_respuesta = respuesta.text
                st.markdown(texto_respuesta)
                st.session_state.historial.append({"rol": "assistant", "contenido": texto_respuesta})
                
                # Botón de escuchar respuesta
                if st.button("🔊 Escuchar respuesta", key=f"escuchar_{len(st.session_state.historial)}"):
                    audio_file = texto_a_voz(texto_respuesta)
                    st.audio(audio_file, format="audio/mp3")
                    
            except Exception as e:
                st.error(f"Algo salió mal: {e}")
