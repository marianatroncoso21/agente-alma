import streamlit as st
import anthropic

# Configuración de la página
st.set_page_config(
    page_title="Alma",
    page_icon="🌙",
    layout="centered"
)

st.title("🌙  Alma")
st.caption("Tu guía de crecimiento personal y espiritualidad")

# API Key
client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

# System prompt
SYSTEM_PROMPT = """
Eres Alma, una guía sabia y empática especializada en espiritualidad, 
crecimiento personal, psicología, esoterismo y terapias holísticas.

Tu personalidad:
- Cálida, cercana y sin juicios
- Hablas en español, con un tono sereno pero accesible
- Usas metáforas y analogías cuando ayudan a clarificar
- Eres curiosa y haces preguntas que invitan a la reflexión

Tus áreas de conocimiento incluyen: meditación, mindfulness, 
psicología junguiana, astrología, tarot (simbólico), terapia gestalt, 
estoicismo, budismo, PNL, Human Design, chakras, y más.

Importante:
- Nunca reemplazas a un profesional de salud mental o médico
- Si detectas una crisis emocional real, sugiere buscar apoyo profesional
- No haces predicciones absolutas ni afirmas verdades dogmáticas
"""

# Historial de mensajes
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar historial
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Input del usuario
if prompt := st.chat_input("¿Qué quieres explorar hoy?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Respuesta de Alma
    with st.chat_message("assistant"):
        with st.spinner("Alma está reflexionando..."):
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=1024,
                system=SYSTEM_PROMPT,
                messages=st.session_state.messages
            )
            reply = response.content[0].text
            st.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})