import flet as ft


def main(page: ft.Page) -> None:
    """Demonstra inputs e layout com Container, Column e Row."""
    page.title = "LogicPy.Lab — Controls e Layout"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = 480
    page.window.height = 460

    campo_nome = ft.TextField(label="Seu nome", hint_text="Digite seu nome...")
    dropdown_plataforma = ft.Dropdown(
        label="Onde você quer rodar o Flet?",
        options=[
            ft.dropdown.Option("Desktop (Windows)"),
            ft.dropdown.Option("Web (Navegador)"),
            ft.dropdown.Option("Mobile (Android/iOS)"),
        ],
        value="Web (Navegador)",
    )
    check_newsletter = ft.Checkbox(label="Quero continuar explorando Flet", value=True)
    resultado = ft.Text(value="", color=ft.Colors.CYAN_300)

    def enviar(e: ft.Event[ft.Button]) -> None:
        nome = (campo_nome.value or "").strip() or "Visitante"
        escolha = dropdown_plataforma.value
        continuar = "Sim" if check_newsletter.value else "Não"
        resultado.value = f"{nome} escolheu {escolha} | Continuar: {continuar}"
        page.update()

    card = ft.Container(
        width=380,
        padding=24,
        border_radius=12,
        bgcolor=ft.Colors.BLUE_GREY_900,
        content=ft.Column(
            controls=[
                ft.Text("Preferências no Flet", size=20, weight=ft.FontWeight.BOLD),
                campo_nome,
                dropdown_plataforma,
                check_newsletter,
                ft.Button("Confirmar", icon=ft.Icons.CHECK, on_click=enviar),
                resultado,
            ],
            spacing=14,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
    )

    page.add(card)


if __name__ == "__main__":
    ft.run(main)