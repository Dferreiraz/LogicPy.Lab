import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


def main() -> None:
    """Demonstra abas, slider e troca de tema em tempo real."""
    app = ctk.CTk()
    app.title("LogicPy.Lab — Tema e Abas")
    app.geometry("480x320")

    abas = ctk.CTkTabview(app, width=440, height=260)
    abas.pack(padx=20, pady=20, fill="both", expand=True)

    aba_controles = abas.add("Controles")
    aba_aparencia = abas.add("Aparência")

    # Aba 1: Slider
    valor_label = ctk.CTkLabel(
        aba_controles,
        text="Tamanho selecionado: 12",
        font=ctk.CTkFont(size=16, weight="bold"),
    )
    valor_label.pack(pady=(35, 15))

    def atualizar_slider(valor: float) -> None:
        valor_label.configure(text=f"Tamanho selecionado: {int(valor)}")

    slider = ctk.CTkSlider(
        aba_controles,
        from_=6,
        to=50,
        number_of_steps=44,
        command=atualizar_slider,
    )
    slider.set(12)
    slider.pack(pady=10, padx=40, fill="x")

    # Aba 2: Tema
    ctk.CTkLabel(
        aba_aparencia,
        text="Escolha o tema da interface:",
        font=ctk.CTkFont(size=15, weight="bold"),
    ).pack(pady=(35, 15))

    seletor_tema = ctk.CTkOptionMenu(
        aba_aparencia,
        values=["Dark", "Light", "System"],
        command=lambda escolha: ctk.set_appearance_mode(escolha),
    )
    seletor_tema.pack(pady=10)

    app.mainloop()


if __name__ == "__main__":
    main()