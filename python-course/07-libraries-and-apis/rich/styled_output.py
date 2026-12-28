from rich.console import Console
from rich.panel import Panel


def main() -> None:
    console = Console()

    console.print("[bold cyan]Bem-vindo ao Rich![/bold cyan]")
    console.print("[green][OK][/green] Ambiente carregado com sucesso.")
    console.print("[yellow][AVISO][/yellow] Usando dados de demonstração.")
    console.print("[red][ERRO][/red] Exemplo de mensagem de erro.\n")

    painel = Panel(
        "Você pode usar [bold]negrito[/bold], [italic]itálico[/italic] "
        "e [magenta]cores[/magenta] direto no terminal.",
        title="[bold white]LogicPy.Lab — Rich[/bold white]",
        border_style="cyan",
        expand=False,
    )
    console.print(painel)


if __name__ == "__main__":
    main()