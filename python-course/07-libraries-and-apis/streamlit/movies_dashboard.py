import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="LogicPy.Lab — Movies Dashboard",
    page_icon="🎬",
    layout="wide",
)


def buscar_filmes(genero: str | None = None, assistido: bool | None = None) -> list[dict]:
    """Busca filmes na Movies API (FastAPI) usando query params."""
    params: dict[str, str | bool] = {}
    if genero and genero != "Todos":
        params["genero"] = genero
    if assistido is not None:
        params["assistido"] = assistido

    resposta = requests.get(f"{API_URL}/filmes", params=params, timeout=5)
    resposta.raise_for_status()
    return resposta.json()


def criar_filme(payload: dict) -> dict:
    """Envia um novo filme via POST para a API."""
    resposta = requests.post(f"{API_URL}/filmes", json=payload, timeout=5)
    resposta.raise_for_status()
    return resposta.json()


def atualizar_assistido(filme_id: int, assistido: bool) -> dict:
    """Atualiza o status de assistido via PATCH."""
    resposta = requests.patch(
        f"{API_URL}/filmes/{filme_id}/assistido",
        json={"assistido": assistido},
        timeout=5,
    )
    resposta.raise_for_status()
    return resposta.json()


def remover_filme(filme_id: int) -> None:
    """Remove um filme via DELETE."""
    resposta = requests.delete(f"{API_URL}/filmes/{filme_id}", timeout=5)
    resposta.raise_for_status()


def main() -> None:
    """Renderiza o dashboard web conectado à Movies API."""
    st.title("🎬 Movies Dashboard")
    st.caption("Front-end em Streamlit consumindo a Movies API (FastAPI + JSON).")

    # Filtros na barra lateral
    st.sidebar.header("Filtros")
    filtro_genero = st.sidebar.text_input("Gênero (deixe vazio para todos)").strip()
    filtro_status_opcao = st.sidebar.selectbox(
        "Status",
        ["Todos", "Assistidos", "Não assistidos"],
    )

    filtro_assistido: bool | None = None
    if filtro_status_opcao == "Assistidos":
        filtro_assistido = True
    elif filtro_status_opcao == "Não assistidos":
        filtro_assistido = False

    # Formulário de cadastro na barra lateral
    st.sidebar.divider()
    st.sidebar.header("Novo Filme / Série")
    with st.sidebar.form("form_novo_filme", clear_on_submit=True):
        titulo = st.text_input("Título", placeholder="Ex: Interestelar")
        genero = st.text_input("Gênero", placeholder="Ex: Ficção Científica")
        ano = st.number_input("Ano", min_value=1888, max_value=2030, value=2024, step=1)
        nota = st.slider("Nota", min_value=0.0, max_value=10.0, value=8.0, step=0.5)
        assistido = st.checkbox("Já assistido")
        enviado = st.form_submit_button("Cadastrar filme")

        if enviado:
            if not titulo.strip() or not genero.strip():
                st.warning("Preencha título e gênero.")
            else:
                try:
                    criar_filme(
                        {
                            "titulo": titulo.strip(),
                            "genero": genero.strip(),
                            "ano": int(ano),
                            "nota": float(nota),
                            "assistido": assistido,
                        }
                    )
                    st.success(f"'{titulo}' cadastrado!")
                    st.rerun()
                except requests.RequestException as erro:
                    st.error(f"Erro ao cadastrar filme: {erro}")

    # Listagem e métricas
    try:
        filmes = buscar_filmes(
            genero=filtro_genero or None,
            assistido=filtro_assistido,
        )
    except requests.ConnectionError:
        st.error(
            "Não foi possível conectar à Movies API em `http://127.0.0.1:8000`.\n\n"
            "Suba o back-end em outro terminal com:\n"
            "`py -m uvicorn movies_api:app --reload`"
        )
        return
    except requests.RequestException as erro:
        st.error(f"Erro ao consultar a API: {erro}")
        return

    total = len(filmes)
    assistidos = sum(1 for f in filmes if f["assistido"])
    media_nota = sum(f["nota"] for f in filmes) / total if total else 0.0

    col1, col2, col3 = st.columns(3)
    col1.metric("Total listado", total)
    col2.metric("Assistidos", assistidos)
    col3.metric("Nota média", f"{media_nota:.1f}")

    st.divider()

    if not filmes:
        st.info("Nenhum filme encontrado com os filtros atuais.")
        return

    for filme in filmes:
        col_info, col_status, col_del = st.columns([5, 2, 1])
        icone = "✅" if filme["assistido"] else "🕒"
        with col_info:
            st.markdown(
                f"**{icone} {filme['titulo']}** ({filme['ano']})  \n"
                f"Gênero: `{filme['genero']}` • Nota: **{filme['nota']:.1f}/10**"
            )
        with col_status:
            texto_botao = "Marcar não visto" if filme["assistido"] else "Marcar assistido"
            if st.button(texto_botao, key=f"toggle_{filme['id']}"):
                try:
                    atualizar_assistido(filme["id"], not filme["assistido"])
                    st.rerun()
                except requests.RequestException as erro:
                    st.error(f"Erro ao atualizar: {erro}")
        with col_del:
            if st.button("🗑️", key=f"del_{filme['id']}", help="Remover filme"):
                try:
                    remover_filme(filme["id"])
                    st.rerun()
                except requests.RequestException as erro:
                    st.error(f"Erro ao remover: {erro}")
        st.divider()


if __name__ == "__main__":
    main()