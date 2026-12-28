# Requests — Consumo de APIs HTTP

Biblioteca do módulo **07 — Libraries and APIs**. O objetivo é consumir APIs
públicas com `requests`: requisições GET, parâmetros de rota/query, tratamento
de erros e timeout, sessões com headers customizados, POST com JSON e
integração de dados externos com saída estilizada no terminal.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `basic_get.py` | GET em `catfact.ninja/fact`: exibe status HTTP, `Content-Type` e o JSON |
| `query_and_errors.py` | Busca imagens de cães na Dog API com path param e trata `Timeout`, `HTTPError` (404) e falhas de conexão |
| `post_and_session.py` | Usa `requests.Session` com headers customizados para enviar um POST e ler um GET no JSONPlaceholder |
| **`currency_monitor.py`** | **Mini-projeto de conclusão:** consulta cotações em tempo real na AwesomeAPI e exibe uma tabela estilizada com `rich`, convertendo um valor em BRL |

## Instalação e execução (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1
python -m pip install requests rich
```

> Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no lugar de `python`
> (ou o launcher `py` apontando para o ambiente virtual).

```powershell
cd python-course/07-libraries-and-apis/requests
python basic_get.py
python query_and_errors.py       # informe uma raça em inglês, ex.: husky
python post_and_session.py
python currency_monitor.py       # informe um valor em BRL ou pressione Enter (100)
```

> Os scripts fazem requisições reais pela internet; `currency_monitor.py`
> também depende de `rich`.

## Visual Proof (Screenshots)

![Monitor de cotações com tabela de moedas USD, EUR, GBP e BTC gerado por currency_monitor.py](../../../docs/assets/module-07/requests/requests-currency-monitor.png)

| Arquivo | Screenshot |
|---|---|
| `basic_get.py` | ![Saída de basic_get.py com status HTTP, Content-Type e fato de gato retornado pela API](../../../docs/assets/module-07/requests/requests-basic-get.png) |
| `query_and_errors.py` | ![Lista de três URLs de imagens de husky retornadas pela Dog API](../../../docs/assets/module-07/requests/requests-query-and-errors.png) |
| `post_and_session.py` | ![POST simulado e GET do post 1 no JSONPlaceholder usando Session](../../../docs/assets/module-07/requests/requests-post-and-session.png) |
