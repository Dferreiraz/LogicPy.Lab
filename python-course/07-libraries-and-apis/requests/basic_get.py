import requests

def main() -> None:
    url = "https://catfact.ninja/fact"
    res = requests.get(url, timeout=10)

    print(f"Status HTTP: {res.status_code}")
    print(f"Content-Type: {res.headers.get('Content-Type')}")

    dados = res.json()
    fato = dados["fact"]
    tamanho = dados["length"]

    print(f"\nFato ({tamanho} caracteres): {fato}")

if __name__ == "__main__":
    main()