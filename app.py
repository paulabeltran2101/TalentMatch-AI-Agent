import streamlit as st
import os
import json
from dotenv import load_dotenv
from llm.loader import load_cv, clean_text
from llm.rag import run_rag

# Cargar variables de entorno (GOOGLE_API_KEY)
load_dotenv()

st.set_page_config(page_title="CV Analyzer Expert", layout="wide", page_icon="📄")

# Estilo personalizado para mejorar la legibilidad
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_stdio=True)

st.title("📄 CV & Job Description Analyzer")
st.markdown("Analiza la compatibilidad de tu perfil con ofertas de empleo usando IA.")

# 1. Entrada de datos
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("1. Currículum")
        cv_file = st.file_uploader("Sube tu CV en formato PDF", type="pdf")
    with col2:
        st.subheader("2. Oferta de Empleo")
        job_text = st.text_area("Pega aquí la descripción del puesto", height=200, placeholder="Buscamos un perfil con experiencia en...")

st.divider()

# 2. Lógica de ejecución
if st.button("🚀 Iniciar Análisis de Compatibilidad", use_container_width=True):
    if cv_file and job_text:
        with st.spinner("Analizando documentos con Gemini 1.5 Flash..."):
            try:
                # Guardar temporal
                with open("temp_cv.pdf", "wb") as f:
                    f.write(cv_file.read())

                # Procesar texto
                raw_text = load_cv("temp_cv.pdf")
                cv_text = clean_text(raw_text)

                # RAG
                result = run_rag(cv_text, job_text)
                
                # Eliminar temporal rápido
                os.remove("temp_cv.pdf")

                # 3. Visualización de Resultados
                # Intentamos parsear el JSON del prompt
                try:
                    # Limpiamos posibles caracteres extra que el modelo pueda enviar
                    clean_result = result.strip().replace("```json", "").replace("```", "")
                    data = json.loads(clean_result)

                    st.header("📊 Resultados del Análisis")
                    
                    # Métrica principal
                    st.metric(label="Match Score (Afinidad)", value=f"{data['match_score']}%")

                    res_col1, res_col2 = st.columns(2)
                    
                    with res_col1:
                        st.subheader("✅ Fortalezas")
                        for strength in data['strengths']:
                            st.success(strength)

                    with res_col2:
                        st.subheader("🚩 Gaps (Áreas a mejorar)")
                        for gap in data['gaps']:
                            st.warning(gap)

                    st.subheader("💡 Recomendaciones Estratégicas")
                    for rec in data['recommendations']:
                        st.info(rec)

                except json.JSONDecodeError:
                    # Fallback por si Gemini no devuelve JSON puro
                    st.subheader("✅ Análisis Generado")
                    st.markdown(result)

            except Exception as e:
                st.error(f"Error crítico en el sistema: {e}")
    else:
        st.warning("Asegúrate de haber subido el CV y pegado la oferta de empleo.")

st.sidebar.info("Sistema basado en RAG (Retrieval-Augmented Generation) utilizando Google Gemini.")