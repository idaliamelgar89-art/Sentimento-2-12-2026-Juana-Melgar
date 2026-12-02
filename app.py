from pathlib import Path
import html
import re
import joblib
import streamlit as st

st.set_page_config(page_title="Analizador de sentimientos", page_icon="💬", layout="centered")
st.title("💬 Analizador de sentimientos")
st.write("Clasifica reseñas como **Positivo**, **Negativo** o **Neutral** mediante NLP.")
st.info("El modelo se entrena con reseñas en inglés de Amazon Fine Food Reviews. Para mejores resultados, escribe la reseña en inglés.")

def limpiar(texto):
    texto = html.unescape(str(texto)).lower()
    texto = re.sub(r"<[^>]+>", " ", texto)
    texto = re.sub(r"[^\w\sáéíóúüñ]", " ", texto, flags=re.UNICODE)
    return re.sub(r"\s+", " ", texto).strip()

@st.cache_resource
def cargar_modelo():
    return joblib.load(Path(__file__).parent / "modelo_sentimientos.joblib")

ruta = Path(__file__).parent / "modelo_sentimientos.joblib"
if not ruta.exists():
    st.error("Falta modelo_sentimientos.joblib. Ejecuta entrenamiento.ipynb en Colab y coloca aquí el modelo descargado.")
    st.stop()

try:
    modelo = cargar_modelo()
except Exception as exc:
    st.error(f"No se pudo cargar el modelo: {exc}")
    st.stop()

texto = st.text_area("Escribe o pega una reseña", height=150, placeholder="Example: Excellent quality, I highly recommend it")
if st.button("Analizar Sentimiento", type="primary"):
    limpio = limpiar(texto)
    if not limpio:
        st.warning("Escribe una reseña antes de analizar.")
    else:
        pred = modelo.predict([limpio])[0]
        probabilidades = modelo.predict_proba([limpio])[0]
        clases = list(modelo.classes_)
        confianza = float(probabilidades[clases.index(pred)]) * 100
        st.subheader(f"Sentimiento: {pred}")
        st.metric("Confianza estimada del modelo", f"{confianza:.1f}%")
        st.caption("La confianza es una estimación estadística, no una garantía de exactitud.")
        st.bar_chart({clase: float(p) for clase, p in zip(clases, probabilidades)})
