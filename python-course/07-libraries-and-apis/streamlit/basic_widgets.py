import streamlit as st

st.set_page_config(page_title="Streamlit - Widgets", page_icon="🧪")

st.title("Widgets Básicos no Streamlit")
st.write("Interaja com os campos abaixo e veja a página atualizar automaticamente.")

nome = st.text_input("Seu nome", placeholder="Digite seu nome...")
biblioteca = st.selectbox(
    "Qual biblioteca você mais curtiu até agora?",
    ["rich", "requests", "fastapi", "pygame", "streamlit"]
)
nota = st.slider("Nota para o módulo 07", min_value=0, max_value=10, value=9)

if st.button("Gerar resumo"):
    if nome.strip():
        st.success(f"{nome} escolheu **{biblioteca}** e deu nota **{nota}/10**!")
    else:
        st.warning("Digite seu nome antes de gerar o resumo.")