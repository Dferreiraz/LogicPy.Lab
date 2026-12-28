import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

PARES_MOEDAS = "USD-BRL,EUR-BRL,GBP-BRL,BTC-BRL"
URL_COTACOES = f"https://economia.awesomeapi.com.br/last/{PARES_MOEDAS}"


def buscar_cotacoes() -> dict:
    resposta = requests.get(URL_COTACOES, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


def criar_tabela_cotacoes(dados: dict, valor_brl: float) -> Table:
    tabela = Table(
        title="Monitor de Cotações (AwesomeAPI)",
        border_style="cyan",
        header_style="bold white",
    )
    tabela.add_column("Moeda", style="bold cyan", no_wrap=True)
    tabela.add_column("Compra (BRL)", justify="right")
    tabela.add_column("Venda (BRL)", justify="right")
    tabela.add_column("Variação (%)", justify="right")
    tabela.add_column(f"R$ {valor_brl:,.2f} em moeda", justify="right", style="yellow")

    for chave, info in dados.items():
        nome = info["code"]
        compra = float(info["bid"])
        venda = float(info["ask"])
        variacao = float(info["pctChange"])

        cor_var = "green" if variacao >= 0 else "red"
        texto_var = f"[{cor_var}]{variacao:+.2f}%[/{cor_var}]"
        convertido = valor_brl / venda if venda > 0 else 0.0

        casas = 6 if nome == "BTC" else 2
        tabela.add_row(
            f"{nome} ({chave})",
            f"R$ {compra:,.{casas}f}",
            f"R$ {venda:,.{casas}f}",
            texto_var,
            f"{convertido:,.{casas}f} {nome}",
        )

    return tabela


def main() -> None:
    console = Console()
    console.print(
        Panel(
            "[bold white]LogicPy.Lab — Currency Monitor[/bold white]\n"
            "[dim]Projeto de conclusão: requests + rich[/dim]",
            border_style="cyan",
            expand=False,
        )
    )

    entrada = input("Digite um valor em BRL para converter (padrão 100): ").strip()
    try:
        valor_brl = float(entrada.replace(",", ".")) if entrada else 100.0
    except ValueError:
        console.print("[yellow][AVISO][/yellow] Valor inválido. Usando R$ 100,00.")
        valor_brl = 100.0

    try:
        with console.status("[cyan]Buscando cotações em tempo real...[/cyan]"):
            dados = buscar_cotacoes()
        console.print(criar_tabela_cotacoes(dados, valor_brl))
    except requests.Timeout:
        console.print("[red][ERRO][/red] A API demorou demais para responder.")
    except requests.HTTPError as erro:
        console.print(f"[red][ERRO][/red] Erro HTTP retornado pelo servidor: {erro}")
    except requests.RequestException as erro:
        console.print(f"[red][ERRO][/red] Falha de conexão com a AwesomeAPI: {erro}")


if __name__ == "__main__":
    main()