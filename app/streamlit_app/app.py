import json
import numpy as np
import streamlit as st
from openai import OpenAI
from sentence_transformers import SentenceTransformer


# =========================
# CONFIGURACIÓN
# =========================

st.set_page_config(
    page_title="Advanced AI Assistan",
    page_icon="",
    layout="wide"
)

st.title(" Advanced AI Assistant for Complex Text Analysis")


# =========================
# API KEY
# =========================

with open("openai_key.txt", "r", encoding="utf-8") as f:
    api_key = f.read().strip()

client = OpenAI(api_key=api_key)


# =========================
# CARGAR MODELO Y CHUNKS
# =========================

@st.cache_resource
def load_model():
    return SentenceTransformer("intfloat/multilingual-e5-small")


@st.cache_data
def load_chunks():

    chunks = []

    with open("chunks_juridicos_embeddings.jsonl", "r", encoding="utf-8") as f:
        for line in f:
            chunks.append(json.loads(line))

    return chunks


model = load_model()
chunks = load_chunks()


# =========================
# RAG
# =========================

def retrieve(question, top_k=8):
    query_embedding = model.encode(
        "query: " + question,
        normalize_embeddings=True
    )

    scores = []

    for chunk in chunks:
        score = np.dot(
            query_embedding,
            np.array(chunk["embedding"])
        )

        scores.append((score, chunk))

    top = sorted(
        scores,
        key=lambda x: x[0],
        reverse=True
    )[:top_k]

    return top


def build_context_from_top(top):
    context = ""

    for i, (score, chunk) in enumerate(top, start=1):
        context += f"""
[FRAGMENTO {i}]
Score: {score}
Sección: {chunk.get("section_type")}
Título: {chunk.get("section_title")}
Página inicio: {chunk.get("section_start_page")}
Página fin: {chunk.get("section_end_page")}

Texto:
{chunk.get("text")}

---
"""
    return context


def ask_llm(question, top):
    context = build_context_from_top(top)

    prompt = f"""
Eres un asistente jurídico especializado en análisis de sentencias.

Responde exclusivamente usando los fragmentos proporcionados.
No inventes información.
Si algo no aparece en los fragmentos, di: "No consta en el contexto recuperado".
Explica la respuesta de forma clara y estructurada.
Cita secciones, títulos y páginas cuando estén disponibles.

Pregunta:
{question}

Fragmentos:
{context}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "Eres un analista jurídico preciso, prudente y claro."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1
    )

    return response.choices[0].message.content


def rag_answer(question, top_k=8):
    top = retrieve(question, top_k=top_k)
    answer = ask_llm(question, top)
    return answer, top


# =========================
# INTERFAZ
# =========================

top_k = st.sidebar.slider(
    "Número de fragmentos recuperados",
    min_value=3,
    max_value=15,
    value=8
)

question = st.text_input(
    "Pregunta sobre la sentencia"
)

if st.button("Preguntar"):

    if not question.strip():
        st.warning("Escribe una pregunta primero.")

    else:
        with st.spinner("Buscando en la sentencia y generando respuesta..."):

            answer, top = rag_answer(
                question,
                top_k=top_k
            )

        st.markdown("## Respuesta")
        st.write(answer)

        with st.expander("Ver fragmentos recuperados"):
            for score, chunk in top:
                st.markdown(f"**Score:** {score:.4f}")
                st.markdown(f"**Sección:** {chunk.get('section_type')}")
                st.markdown(f"**Título:** {chunk.get('section_title')}")
                st.markdown(
                    f"**Páginas:** {chunk.get('section_start_page')} - {chunk.get('section_end_page')}"
                )
                st.write(chunk.get("text")[:1500])
                st.divider()