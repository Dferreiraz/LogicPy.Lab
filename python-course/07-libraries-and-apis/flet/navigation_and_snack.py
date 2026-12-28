import flet as ft


def main(page: ft.Page) -> None:
    """Demonstra NavigationBar e notificações com SnackBar."""
    page.title = "LogicPy.Lab — Navegação e SnackBar"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 440
    page.window.height = 380

    conteudos = [
        ft.Text("Tela Início — Bem-vindo ao app!", size=18, weight=ft.FontWeight.BOLD),
        ft.Text("Tela Explorar — Web, Desktop e Mobile.", size=18, weight=ft.FontWeight.BOLD),
        ft.Text("Tela Perfil — LogicPy.Lab / Módulo 07.", size=18, weight=ft.FontWeight.BOLD),
    ]

    area_central = ft.Container(
        content=conteudos[0],
        alignment=ft.Alignment.CENTER,
        expand=True,
    )

    snack = ft.SnackBar(content=ft.Text(""), duration=1500)
    page.overlay.append(snack)

    def ao_trocar_aba(e: ft.Event[ft.NavigationBar]) -> None:
        indice = e.control.selected_index
        area_central.content = conteudos[indice]
        snack.content = ft.Text(f"Você abriu a aba #{indice + 1}")
        snack.open = True
        page.update()

    page.navigation_bar = ft.NavigationBar(
        selected_index=0,
        on_change=ao_trocar_aba,
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Início"),
            ft.NavigationBarDestination(icon=ft.Icons.EXPLORE, label="Explorar"),
            ft.NavigationBarDestination(icon=ft.Icons.PERSON, label="Perfil"),
        ],
    )

    page.add(area_central)


if __name__ == "__main__":
    ft.run(main)