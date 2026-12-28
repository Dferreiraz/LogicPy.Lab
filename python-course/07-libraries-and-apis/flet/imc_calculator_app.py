import flet as ft


def classificar_imc(imc: float) -> tuple[str, str]:
    """Retorna (classificação, cor) conforme o valor do IMC."""
    if imc < 18.5:
        return "Abaixo do peso", ft.Colors.BLUE_400
    if imc < 25.0:
        return "Peso normal", ft.Colors.GREEN_400
    if imc < 30.0:
        return "Sobrepeso", ft.Colors.AMBER_400
    return "Obesidade", ft.Colors.RED_400


def main(page: ft.Page) -> None:
    """Executa a calculadora de IMC multiplataforma com Flet."""
    page.title = "LogicPy.Lab — Calculadora de IMC"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = 430
    page.window.height = 640
    page.padding = 20

    historico: list[str] = []

    snack = ft.SnackBar(content=ft.Text(""), duration=2000)
    page.overlay.append(snack)

    def mostrar_aviso(mensagem: str) -> None:
        snack.content = ft.Text(mensagem)
        snack.open = True
        page.update()

    campo_peso = ft.TextField(
        label="Peso (kg)",
        hint_text="Ex: 72.5",
        keyboard_type=ft.KeyboardType.NUMBER,
    )
    campo_altura = ft.TextField(
        label="Altura (m ou cm)",
        hint_text="Ex: 1.75 ou 175",
        keyboard_type=ft.KeyboardType.NUMBER,
    )

    txt_valor_imc = ft.Text("—", size=34, weight=ft.FontWeight.BOLD)
    txt_classificacao = ft.Text("Aguardando cálculo", size=15)
    card_resultado = ft.Container(
        padding=18,
        border_radius=12,
        bgcolor=ft.Colors.BLUE_GREY_900,
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            controls=[txt_valor_imc, txt_classificacao],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=4,
        ),
    )

    lista_historico = ft.Column(controls=[], spacing=6)

    def calcular(e: ft.Event[ft.Button]) -> None:
        peso_str = (campo_peso.value or "").strip().replace(",", ".")
        altura_str = (campo_altura.value or "").strip().replace(",", ".")

        if not peso_str or not altura_str:
            mostrar_aviso("Preencha peso e altura.")
            return

        try:
            peso = float(peso_str)
            altura = float(altura_str)
        except ValueError:
            mostrar_aviso("Digite apenas números válidos.")
            return

        if peso <= 0 or altura <= 0:
            mostrar_aviso("Peso e altura devem ser maiores que zero.")
            return

        # Se o usuário digitar a altura em centímetros (ex: 170), converte para metros (1.70)
        if altura > 3:
            altura = altura / 100

        imc = peso / (altura**2)
        rotulo, cor = classificar_imc(imc)

        txt_valor_imc.value = f"{imc:.2f}"
        txt_valor_imc.color = cor
        txt_classificacao.value = rotulo
        card_resultado.border = ft.Border.all(1.5, cor)

        registro = f"Peso: {peso:.1f}kg | Altura: {altura:.2f}m → IMC {imc:.2f} ({rotulo})"
        historico.insert(0, registro)
        lista_historico.controls = [
            ft.Text(item, size=12, color=ft.Colors.GREY_300)
            for item in historico[:5]
        ]

        page.update()

    def limpar(e: ft.Event[ft.OutlinedButton]) -> None:
        campo_peso.value = ""
        campo_altura.value = ""
        txt_valor_imc.value = "—"
        txt_valor_imc.color = None
        txt_classificacao.value = "Aguardando cálculo"
        card_resultado.border = None
        page.update()

    app_card = ft.Container(
        width=380,
        padding=22,
        border_radius=16,
        bgcolor=ft.Colors.GREY_900,
        content=ft.Column(
            controls=[
                ft.Text(
                    "Calculadora de IMC",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Projeto de conclusão — Flet (Desktop / Web)",
                    size=12,
                    color=ft.Colors.GREY_400,
                ),
                campo_peso,
                campo_altura,
                ft.Row(
                    controls=[
                        ft.Button(
                            "Calcular",
                            icon=ft.Icons.CALCULATE,
                            on_click=calcular,
                            expand=True,
                        ),
                        ft.OutlinedButton(
                            "Limpar",
                            icon=ft.Icons.REFRESH,
                            on_click=limpar,
                        ),
                    ],
                    spacing=10,
                ),
                card_resultado,
                ft.Divider(height=10),
                ft.Text(
                    "Últimas medições",
                    size=13,
                    weight=ft.FontWeight.W_600,
                ),
                lista_historico,
            ],
            spacing=12,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
    )

    page.add(app_card)


if __name__ == "__main__":
    ft.run(main)