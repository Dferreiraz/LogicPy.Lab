import time

from rich.console import Console
from rich.progress import track
from rich.table import Table

def main() -> None:
    console = Console()

    tabela = Table(title="Bibliotecas do Módulo 07", border_style="blue")
    tabela.add_column("Biblioteca", style="cyan", no_wrap=True)
    tabela.add_column("Foco", style="white")
    tabela.add_column("Status", justify="Center", style="blue")

    tabela.add_row("pygame", "Jogos 2D", "Concluído")
    tabela.add_row("rich", "Terminal estilizado", "Em andamento")
    tabela.add_row("requests", "Consumo de APIs", "Próximo")
    tabela.add_row("fastapi", "Criação de APIs", "Roadmap")

    console.print(tabela)
    console.print()

    for _ in track(range(20), description="[cyan]Processando tarefas...[/cyan]"):
        time.sleep(0.08)

    console.print("[bold green]Concluído![/bold green]")

if __name__ == "__main__":
    main()
