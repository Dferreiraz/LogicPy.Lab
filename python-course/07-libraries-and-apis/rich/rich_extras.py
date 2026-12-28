from rich.columns import Columns
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.syntax import Syntax
from rich.tree import Tree


def main() -> None:
    """Demonstra recursos extras do Rich: Tree, Syntax, Markdown, Columns e JSON."""
    console = Console()

    # 1. Tree: Para exibir estruturas de pastas ou hierarquias
    console.rule("[bold cyan]1. Árvore (Tree)[/bold cyan]")
    arvore = Tree("[bold yellow]LogicPy.Lab/[/bold yellow]")
    pasta_mod7 = arvore.add("[bold blue]python-course/07-libraries-and-apis/[/bold blue]")
    pasta_mod7.add("pygame/")
    pasta_rich = pasta_mod7.add("rich/")
    pasta_rich.add("[green]styled_output.py[/green]")
    pasta_rich.add("[green]tables_and_progress.py[/green]")
    pasta_rich.add("[green]terminal_dashboard.py[/green]")
    pasta_rich.add("[green]rich_extras.py[/green]")
    console.print(arvore)
    console.print()

    # 2. Syntax: Destaca código-fonte com cores (como no VS Code)
    console.rule("[bold cyan]2. Código destacado (Syntax)[/bold cyan]")
    codigo = '''def saudar(nome: str) -> str:
    return f"Olá, {nome}! Bem-vindo ao Rich."
'''
    syntax = Syntax(codigo, "python", theme="monokai", line_numbers=True)
    console.print(syntax)
    console.print()

    # 3. Markdown: Renderiza títulos, listas e negrito direto no terminal
    console.rule("[bold cyan]3. Markdown[/bold cyan]")
    texto_md = """
# Resumo do Rich
- **Tree**: exibe hierarquias e pastas.
- **Syntax**: colore trechos de código.
- **Columns**: organiza cards lado a lado.
"""
    console.print(Markdown(texto_md))
    console.print()

    # 4. Columns: Coloca painéis ou textos lado a lado
    console.rule("[bold cyan]4. Colunas (Columns)[/bold cyan]")
    cards = [
        Panel("[bold green]Rich[/bold green]\nConcluído", expand=True),
        Panel("[bold yellow]Requests[/bold yellow]\nPróximo", expand=True),
        Panel("[bold cyan]FastAPI[/bold cyan]\nRoadmap", expand=True),
    ]
    console.print(Columns(cards))
    console.print()

    # 5. print_json: Formata e colore JSON automaticamente (ótimo para APIs!)
    console.rule("[bold cyan]5. JSON formatado (print_json)[/bold cyan]")
    console.print_json(
        data={
            "repositorio": "LogicPy.Lab",
            "modulo": "07-libraries-and-apis",
            "biblioteca_atual": "rich",
            "proxima": "requests",
        }
    )


if __name__ == "__main__":
    main()