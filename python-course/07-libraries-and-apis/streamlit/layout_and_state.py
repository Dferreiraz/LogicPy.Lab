import streamlit as st

st.set_page_config(page_title="Streamlit - Layout e Estado", layout="wide")

if "contador" not in st.session_state:
    st.session_state.contador = 0

if "notas" not in st.session_state:
    st.session_state.notas = []

st.sidebar.header("Controles")
passo = st.sidebar.number_input("Incremento do contador", min_value=1, max_value=10, value=1)

st.title("Layout e Session State")

aba_contador, aba_notas = st.tabs(["Contador", "Anotações"])

with aba_contador:
    col_esq, col_dir = st.columns(2)

    with col_esq:
        st.metric("Valor atual", st.session_state.contador)

    with col_dir:
        if st.button("Somar"):
            st.session_state.contador += passo
            st.rerun()
        elif st.button("Zerar"):
            st.session_state.contador = 0
            st.rerun()

with aba_notas:
    nova_nota = st.text_input("Nova anotação rápida")
    if st.button("Adicionar nota") and nova_nota.strip():
        st.session_state.notas.append(nova_nota.strip())

    if st.session_state.notas:
        for indice, nota in enumerate(st.session_state.notas, start=1):
            st.write(f"{indice}. {nota}")
    else:
        st.info("Nenhuma anotação adicionada ainda.")