import time

from rich.console import Console
from rich.panel import Panel
from rich.progress import BarColumn, Progress, TextColumn
from rich.table import Table


def criar_tabela_projetos() -> Table:
    tabela = Table(border_style="bright_black", expand=True)
    tabela.add_column("Projeto", style="bold cyan")
    tabela.add_column("Tipo", style="white")
    tabela.add_column("Estado", justify="center")

    tabela.add_row("ATM Simulator", "CLI", "[green]Pronto[/green]")
    tabela.add_row("Guessing Game", "CLI", "[green]Pronto[/green]")
    tabela.add_row("Password Generator", "CLI", "[green]Pronto[/green]")
    tabela.add_row("Tic-Tac-Toe", "CLI", "[green]Pronto[/green]")
    tabela.add_row("Guardião Estelar", "Pygame", "[green]Pronto[/green]")
    return tabela


def main() -> None:
    console = Console()

    console.print(
        Panel(
            "[bold white]LogicPy.Lab — Painel de Estudos[/bold white]\n"
            "[dim]Módulo 07: Bibliotecas e APIs[/dim]",
            border_style="cyan",
        )
    )
    console.print(criar_tabela_projetos())

    with Progress(
        TextColumn("[cyan]{task.description}[/cyan]"),
        BarColumn(bar_width=30),
        TextColumn("[bold]{task.percentage:>3.0f}%[/bold]"),
        console=console,
    ) as progresso:
        tarefa = progresso.add_task("Verificando módulos...", total=100)
        while not progresso.finished:
            progresso.update(tarefa, advance=10)
            time.sleep(0.1)

    console.print("[bold green]✔ Tudo pronto para a próxima biblioteca![/bold green]")


if __name__ == "__main__":
    main()