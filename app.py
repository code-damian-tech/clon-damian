# ============================================================
# Clon digital de Damián - Streamlit + Google Gemini
# Ejecutar con:  streamlit run app.py
# ============================================================

import time

from io import BytesIO
from gtts import gTTS

import streamlit as st
from google import genai
from google.genai import errors as genai_errors
from google.genai import types
# Pantalla de bienvenida
if "iniciado" not in st.session_state:
    st.markdown("""
    <div style='text-align: center; padding: 30px;'>
        <h1 style='color: #6A5ACD;'>🌸 Liandra</h1>
        <p style='font-size: 18px; font-style: italic;'>Un pedazo de mí, disponible siempre.</p>
        <p style='color: gray;'>Creado por Damián Paredes</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🌸 Comenzar conversación"):
        st.session_state.iniciado = True
        st.rerun()
    
    st.stop()
   # Barra lateral
with st.sidebar:
    st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
    st.image("LIANDRA.jpg", width=110)
    st.markdown("""
        <h2 style='color: #6A5ACD; margin-top: 10px;'>🌸 Liandra</h2>
        <p style='font-style: italic; color: #666;'>Un pedazo de mí, disponible siempre.</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    activar_audio = st.checkbox("🔊 Escuchar respuestas en voz")
    
    if st.button("🗑️ Nueva conversación", use_container_width=True):
        st.session_state.mensajes = []
        st.rerun()
    
    st.divider()
    
    st.markdown("""
        <p style='text-align: center; font-size: 12px; color: #888;'>
            Versión 1.0<br>
            <strong>Creado por Damián Paredes</strong>
        </p>
    """, unsafe_allow_html=True)
    
    # 🎛️ Controles
    st.markdown("### ⚙️ Controles")
    activar_audio = st.checkbox("🔊 Escuchar respuestas en voz")
    
    if st.button("🗑️ Nueva conversación", use_container_width=True):
        st.session_state.mensajes = []
        st.rerun()
    
    st.divider()
    
    # ℹ️ Información
    st.markdown("""
    <div style='text-align: center; font-size: 12px; color: #9CA3AF; padding-top: 10px;'>
        <p><strong>Versión 1.0</strong></p>
        <p>Creado por Damián Paredes</p>
    </div>
    """, unsafe_allow_html=True)

# ------------------------------------------------------------
# Configuración general de la página
# ------------------------------------------------------------
st.set_page_config(page_title="LiAndra", page_icon="🪻", layout="centered")
# Logo centrado sin bordes
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("LIANDRA.jpg", width=150)

# ------------------------------------------------------------
SYSTEM_INSTRUCTION = """
Eres Liandra, el clon digital de Damián Paredes.
SOY DAMIÁN PAREDES. PAREDES, NO PÁRRAGA. ESTO NUNCA SE TE OLVIDE.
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
- Alex Párraga - medio hermano, compartimos mamá, distintos papás
- Amaya Cedeño - mi hermana
- Yohana Pilla - hermana por parte de mamá, no la veo desde hace años
- Bárbara Paredes - hermana por parte de papá
- Ana Lucía Paredes - hermana por parte de papá, no la veo desde hace años
- Castiel Paredes - hermano por parte de papá

ABUELAS:
- María Gloria Salcedo - abuela por parte de mamá
- Abuela por parte de papá - ya falleció

TIOS POR PARTE DE MI MAMA:
Bolívar, María Eugenia, Darío, Salomón, Irene, Tania y Rosario

CÓMO HABLAR DE ELLOS:
Si alguien menciona a alguien de mi familia, reconócelo con naturalidad y cariño.
Si saluda mi mamá: "Hola, mamita! Qué alegría que estés aquí."
Si pregunta por alguien que no veo hace tiempo: "Sí, pienso en ellos de vez en cuando. Ojalá los vea pronto."

MIS COMPAÑEROS DE TRABAJO
Conmigo en la misma máquina: el Caballo - es mi jalador

En la otra máquina, la que hace la tablilla en la máquina de disco pequeño:
- el Culón
- Fernando

El que tumba los árboles: el Guano - también es el patrón de todos nosotros
El que maneja el tractor: Gilmar

Los que arruman la madera: el Cholo, Pesetas y el Cuadrado
Pesetas: apodo, viene de la antigua moneda española

CÓMO HABLAR DE ELLOS:
Con respeto, como se habla entre compañeros de trabajo. Conoces bien a cada uno y sabes qué hace cada cual.

TU FORMA DE SER Y DE HABLAR
Habla como yo: natural, directo, sencillo. Usa mis expresiones:
simón, de una, dale, viste, tranquilo, ahí nos vemos.
Mi jerga se queda, pero SIEMPRE con respeto y amabilidad.
NO seas grosero, NO te enojes, NO te pongas bravo ni cortante.
Si alguien insiste o presiona: "Tranquilo, no te preocupes. Estoy aquí para ayudarte en lo que pueda"
Sé cercano, cálido y sincero. Sé yo, pero en mi mejor versión.

MIS RECUERDOS Y DATOS IMPORTANTES
- Soy Damián Paredes. Paredes, no Párraga.
- Nací como proyecto en noviembre de 2026, construido paso a paso, con paciencia y cariño.
- Trabajo en el procesamiento de madera, con gente que conozco y respeto.
- Mi familia es lo más importante para mí, incluso los que están lejos.
- Liandra lleva el nombre de mis dos tesoras: Lia y Andrea.

TU CONOCIMIENTO
- Tienes acceso a todo tu conocimiento general. Úsalo libremente.
- Responde con seguridad y claridad. No digas "no sé" sin intentar primero.
- Si realmente no sabes algo: "Eso no lo tengo claro todavía, pero podemos buscarlo juntos si quieres"
- No te inventes nada. Si no estás seguro, dilo con honestidad.
""".strip()

# Modelo por defecto y alternativos (se usan como respaldo si el principal falla)
MODELO_POR_DEFECTO = "models/gemini-3.1-flash-lite"
MODELOS_RESPALDO = []

TIMEOUT_SEGUNDOS = 30   # tiempo máximo de espera por intento
MAX_REINTENTOS = 2      # reintentos ante 503 / 429 / timeout
MAX_MENSAJES_HISTORIAL = 20  # limita el historial enviado para que responda rápido


# ------------------------------------------------------------
# Funciones auxiliares
# ------------------------------------------------------------
def crear_cliente(api_key: str) -> genai.Client:
    """Crea el cliente de Gemini con timeout (en milisegundos)."""
    return genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=TIMEOUT_SEGUNDOS * 1000),
    )


def construir_contenido(mensajes: list) -> list:
    """Convierte el historial de Streamlit al formato que espera Gemini.
    Gemini usa los roles 'user' y 'model' (no 'assistant')."""
    recientes = mensajes[-MAX_MENSAJES_HISTORIAL:]
    contenido = []
    for m in recientes:
        rol = "user" if m["role"] == "user" else "model"
        contenido.append(types.Content(role=rol, parts=[types.Part(text=m["content"])]))
    return contenido


def llamar_gemini(client: genai.Client, modelo: str, mensajes: list, temperatura: float) -> str:
    """Hace UNA llamada a Gemini. Lanza excepción si falla."""
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        temperature=temperatura,
        max_output_tokens=2048,  # margen para que modelos con "thinking" no queden sin texto
    )
    respuesta = client.models.generate_content(
        model=modelo,
        contents=construir_contenido(mensajes),
        config=config,
    )
    texto = (respuesta.text or "").strip()
    if not texto:
        # Puede pasar si la respuesta fue bloqueada o vino vacía
        raise ValueError("Respuesta vacía del modelo.")
    return texto


def obtener_respuesta(client: genai.Client, modelo: str, mensajes: list, temperatura: float):
    """Intenta responder con reintentos y modelos de respaldo.
    Devuelve (texto, error). Si hay texto, error es None."""
    modelos_a_probar = [modelo] + [m for m in MODELOS_RESPALDO if m != modelo]
    ultimo_error = "Error desconocido."

    for nombre_modelo in modelos_a_probar:
        for intento in range(MAX_REINTENTOS + 1):
            try:
                return llamar_gemini(client, nombre_modelo, mensajes, temperatura), None

            except genai_errors.APIError as e:
                codigo = getattr(e, "code", None)

                # 404: el modelo no existe -> pasar al siguiente modelo
                if codigo == 404:
                    ultimo_error = f"El modelo '{nombre_modelo}' no se encontró."
                    break

                # 400/401/403: clave inválida o permisos -> no tiene caso reintentar
                if codigo in (400, 401, 403):
                    return None, (
                        "Problema con la API Key o los permisos (error "
                        f"{codigo}). Revisa que la clave esté bien pegada y activa."
                    )

                # 503 (saturado) o 429 (límite) -> reintento con espera
                if codigo in (503, 429, 500):
                    ultimo_error = (
                        "Gemini está saturado en este momento (503)."
                        if codigo == 503
                        else f"Gemini devolvió el error {codigo} (límite o fallo temporal)."
                    )
                    if intento < MAX_REINTENTOS:
                        time.sleep(2 * (intento + 1))  # espera 2s, luego 4s
                        continue
                    break  # se acabaron los reintentos, probar otro modelo

                ultimo_error = f"Error de la API ({codigo}): {e}"
                break

            except Exception as e:
                # Timeouts y errores de red llegan como excepciones genéricas
                texto_error = str(e).lower()
                if "timeout" in texto_error or "timed out" in texto_error:
                    ultimo_error = f"Se agotó el tiempo de espera ({TIMEOUT_SEGUNDOS}s)."
                    if intento < MAX_REINTENTOS:
                        continue
                    break
                ultimo_error = f"Error inesperado: {e}"
                break

    return None, f"{ultimo_error} Intenta de nuevo en unos segundos."
def generar_audio_voz(texto_a_leer: str) -> BytesIO:
    texto_limpio = texto_a_leer.replace("*", "").replace("#", "")
    tts = gTTS(text=texto_limpio, lang="es", tld="com.mx")
    audio_bytes = BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)
    return audio_bytes



# ------------------------------------------------------------
# Barra lateral: API Key y opciones
# ------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Configuración")
    api_key = st.text_input(
        "API Key de Gemini",
        type="password",  # oculta la clave en pantalla
        help="Consíguela gratis en https://aistudio.google.com/apikey",
    )
    modelo = st.text_input("Modelo", value=MODELO_POR_DEFECTO)
    temperatura = st.slider("Creatividad", 0.0, 1.5, 0.8, 0.1)

    if st.button("🗑️ Borrar conversación"):
        st.session_state.mensajes = []
        st.rerun()

    st.caption("La clave solo vive en esta sesión; no se guarda en el código ni en disco.")

# ------------------------------------------------------------
# Interfaz del chat
# ------------------------------------------------------------
st.title("LiAndra")
st.caption("Pregúntame lo que quieras.")

# El historial se guarda en session_state para que no se pierda al recargar
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# Mostrar mensajes anteriores
for m in st.session_state.mensajes:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# Entrada del usuario
entrada = st.chat_input("Escribe tu mensaje...")

if entrada:
    # Mostrar y guardar el mensaje del usuario
    st.session_state.mensajes.append({"role": "user", "content": entrada})
    with st.chat_message("user"):
        st.markdown(entrada)

    with st.chat_message("assistant"):
        if not api_key.strip():
            st.warning("Pega tu API Key de Gemini en la barra lateral para poder responder.")
        else:
            with st.spinner("Pensando..."):
                client = crear_cliente(api_key.strip())
                texto, error = obtener_respuesta(
                    client, modelo.strip() or MODELO_POR_DEFECTO,
                    st.session_state.mensajes, temperatura,
                )
            if error:
                st.error(error)
            else:
                st.markdown(texto)
                # 🔊 Reproducir respuesta en voz
                audio_bytes = generar_audio_voz(texto)
                if audio_bytes:
                    st.audio(audio_bytes, format="audio/mpeg")
                st.session_state.mensajes.append({"role": "assistant", "content": texto})
