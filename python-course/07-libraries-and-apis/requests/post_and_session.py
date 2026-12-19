import requests


def main() -> None:
    base_url = "https://jsonplaceholder.typicode.com"

    with requests.Session() as sessao:
        sessao.headers.update(
            {
                "Accept": "application/json",
                "User-Agent": "LogicPy.Lab/1.0",
            }
        )

        payload = {
            "title": "Estudar requests no LogicPy.Lab",
            "body": "Testando POST e Session com Python.",
            "userId": 1,
        }

        try:
            resposta_post = sessao.post(
                f"{base_url}/posts",
                json=payload,
                timeout=10,
            )
            resposta_post.raise_for_status()
            criado = resposta_post.json()

            print(f"POST Status: {resposta_post.status_code}")
            print(f"Registro criado (simulado): {criado}")

            resposta_get = sessao.get(f"{base_url}/posts/1", timeout=10)
            resposta_get.raise_for_status()
            post_existente = resposta_get.json()

            print(f"\nGET Status: {resposta_get.status_code}")
            print(f"Título do post #1: {post_existente['title']}")
        except requests.RequestException as erro:
            print(f"Falha na comunicação com a API: {erro}")


if __name__ == "__main__":
    main()