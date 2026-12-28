import flet as ft


def main(page: ft.Page) -> None:
    """Cria uma janela com contador interativo usando Flet."""
    page.title = "LogicPy.Lab — Hello Flet"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = 420
    page.window.height = 280

    txt_numero = ft.Text(value="0", size=48, weight=ft.FontWeight.BOLD)

    def diminuir(e: ft.Event[ft.IconButton]) -> None:
        txt_numero.value = str(int(txt_numero.value) - 1)
        page.update()

    def aumentar(e: ft.Event[ft.IconButton]) -> None:
        txt_numero.value = str(int(txt_numero.value) + 1)
        page.update()

    page.add(
        ft.Text("Contador com Flet", size=20, weight=ft.FontWeight.W_600),
        ft.Row(
            controls=[
                ft.IconButton(ft.Icons.REMOVE, on_click=diminuir),
                txt_numero,
                ft.IconButton(ft.Icons.ADD, on_click=aumentar),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20,
        ),
    )


if __name__ == "__main__":
    ft.run(main)