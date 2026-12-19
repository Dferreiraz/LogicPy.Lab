import requests


def buscar_imagens_raca(raca: str, quantidade: int = 3) -> list[str]:
    raca_formatada = raca.strip().lower()
    url = f"https://dog.ceo/api/breed/{raca_formatada}/images/random/{quantidade}"

    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    dados = resposta.json()
    return dados["message"]


def main() -> None:
    raca = input("Digite uma raça em inglês (ex: husky, pug, beagle): ")

    try:
        imagens = buscar_imagens_raca(raca, quantidade=3)
        print(f"\nImagens encontradas para '{raca}':")
        for indice, link in enumerate(imagens, start=1):
            print(f"{indice}. {link}")
    except requests.Timeout:
        print("Erro: a requisição demorou demais e expirou.")
    except requests.HTTPError as erro:
        if erro.response is not None and erro.response.status_code == 404:
            print(f"Raça '{raca}' não encontrada na Dog API.")
        else:
            print(f"Erro HTTP retornado pelo servidor: {erro}")
    except requests.RequestException as erro:
        print(f"Erro de conexão com a API: {erro}")


if __name__ == "__main__":
    main()