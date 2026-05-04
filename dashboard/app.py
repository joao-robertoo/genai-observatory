import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database.db import get_all_evaluations, get_average_score, init_db
from evaluator.drift_detector import detect_drift

st.set_page_config(
    page_title="GenAI Observatory",
    page_icon="🔭",
    layout="wide"
)

init_db()

st.title("🔭 GenAI Observatory")
st.caption("Plataforma de avaliacao e monitoramento de agentes de IA Generativa")

drift = detect_drift()
evals = get_all_evaluations()

if not evals:
    st.warning("Nenhuma avaliacao encontrada. Rode o evaluator.py primeiro.")
    st.stop()

df = pd.DataFrame(evals)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total de Avaliacoes", drift["total_registros"])
col2.metric("Media Geral", f"{drift['media_geral']:.2%}")
col3.metric("Media Recente (5)", f"{drift['media_ultimas_5']:.2%}")

status_color = "🔴" if drift["drift_detectado"] else "🟢"
col4.metric("Status", f"{status_color} {drift['status']}")

st.divider()

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Score por Categoria")
    cat_df = pd.DataFrame([
        {"Categoria": k, "Score": v}
        for k, v in drift["score_por_categoria"].items()
    ])
    fig = px.bar(
        cat_df, x="Categoria", y="Score",
        color="Score", color_continuous_scale="RdYlGn",
        range_y=[0, 1]
    )
    st.plotly_chart(fig, use_container_width=True)

with col_b:
    st.subheader("Distribuicao de Verdicts")
    verdict_counts = df["llm_verdict"].value_counts().reset_index()
    verdict_counts.columns = ["Verdict", "Quantidade"]
    fig2 = px.pie(
        verdict_counts, names="Verdict", values="Quantidade",
        color="Verdict",
        color_discrete_map={"BOA": "green", "PARCIAL": "orange", "RUIM": "red"}
    )
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Evolucao do Score ao Longo do Tempo")
df["timestamp"] = pd.to_datetime(df["timestamp"])
df_sorted = df.sort_values("timestamp")
fig3 = px.line(
    df_sorted, x="timestamp", y="final_score",
    color="category", markers=True,
    range_y=[0, 1]
)
fig3.add_hline(y=drift["media_geral"], line_dash="dash",
               annotation_text="Media geral")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("Historico Completo de Avaliacoes")
st.dataframe(
    df[["timestamp", "category", "question", "llm_verdict",
        "rouge_score", "similarity_score", "llm_score", "final_score"]]
    .sort_values("timestamp", ascending=False),
    use_container_width=True
)

st.subheader("Detalhes de uma Avaliacao")
if evals:
    opcoes = {f"{e['id']} - {e['question'][:50]}": e for e in evals}
    escolha = st.selectbox("Selecione uma avaliacao:", list(opcoes.keys()))
    sel = opcoes[escolha]
    st.write(f"**Pergunta:** {sel['question']}")
    st.write(f"**Resposta esperada:** {sel['expected']}")
    st.write(f"**Resposta do agente:** {sel['actual']}")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("ROUGE", f"{sel['rouge_score']:.2%}")
    col2.metric("Similaridade", f"{sel['similarity_score']:.2%}")
    col3.metric("LLM Score", f"{sel['llm_score']:.2%}")
    col4.metric("Score Final", f"{sel['final_score']:.2%}")
    st.info(f"**Razao do juiz:** {sel['llm_reason']}")