import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def main() -> None:
    """Demonstra campos de entrada e organização com CTkFrame."""
    app = ctk.CTk()
    app.title("LogicPy.Lab — Inputs e Layout")
    app.geometry("460x380")

    card = ctk.CTkFrame(app, corner_radius=12)
    card.pack(padx=24, pady=24, fill="both", expand=True)

    ctk.CTkLabel(
        card,
        text="Cadastro Rápido",
        font=ctk.CTkFont(size=18, weight="bold"),
    ).pack(pady=(20, 15))

    entrada_nome = ctk.CTkEntry(
        card,
        placeholder_text="Digite seu nome...",
        width=280,
    )
    entrada_nome.pack(pady=8)

    linguagem = ctk.CTkOptionMenu(
        card,
        values=["Python", "TypeScript", "JavaScript", "SQL"],
        width=280,
    )
    linguagem.pack(pady=8)

    aceita_novidades = ctk.BooleanVar(value=True)
    checkbox = ctk.CTkCheckBox(
        card,
        text="Receber atualizações de estudos",
        variable=aceita_novidades,
    )
    checkbox.pack(pady=12)

    resultado = ctk.CTkLabel(card, text="", wraplength=340)
    resultado.pack(pady=(10, 5))

    def enviar() -> None:
        nome = entrada_nome.get().strip() or "Visitante"
        lang = linguagem.get()
        novidades = "Sim" if aceita_novidades.get() else "Não"
        resultado.configure(
            text=f"Nome: {nome} | Foco: {lang} | Novidades: {novidades}"
        )

    ctk.CTkButton(card, text="Confirmar", command=enviar, width=280).pack(pady=10)

    app.mainloop()


if __name__ == "__main__":
    main()