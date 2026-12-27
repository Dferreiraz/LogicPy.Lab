import streamlit as st

st.set_page_config(page_title="Streamlit — Dados e Gráficos", layout="wide")

st.title("Dados e Gráficos Nativos")

dados_estudo = {
    "Biblioteca": ["pygame", "rich", "requests", "fastapi", "streamlit"],
    "Scripts": [12, 4, 4, 4, 4],
    "Horas": [10, 2, 3, 4, 2],
}

col1, col2, col3 = st.columns(3)
col1.metric("Bibliotecas exploradas", "5", "+1 hoje")
col2.metric("Total de scripts", sum(dados_estudo["Scripts"]))
col3.metric("Total de horas", f"{sum(dados_estudo['Horas'])}h")

st.divider()

col_tabela, col_grafico = st.columns(2)

with col_tabela:
    st.subheader("Tabela interativa")
    st.dataframe(dados_estudo, use_container_width=True)

with col_grafico:
    st.subheader("Horas por biblioteca")
    grafico_horas = dict(zip(dados_estudo["Biblioteca"], dados_estudo["Horas"]))
    st.bar_chart(grafico_horas)

st.subheader("Evolução de scripts criados")
st.line_chart(dados_estudo["Scripts"])