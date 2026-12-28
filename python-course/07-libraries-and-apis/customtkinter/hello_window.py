import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def main() -> None:
    """Cria uma janela simples com rótulo e botão interativo."""
    app = ctk.CTk()
    app.title("LogicPy.Lab — Hello CustomTkinter")
    app.geometry("420x260")
    app.minsize(380, 220)

    titulo = ctk.CTkLabel(
        app,
        text="Bem-vindo ao CustomTkinter!",
        font=ctk.CTkFont(size=20, weight="bold"),
    )
    titulo.pack(pady=(35, 10))

    status = ctk.CTkLabel(app, text="Clique no botão abaixo para testar.")
    status.pack(pady=10)

    cliques = {"total": 0}

    def ao_clicar() -> None:
        cliques["total"] += 1
        status.configure(text=f"Botão clicado {cliques['total']}x!")

    botao = ctk.CTkButton(app, text="Clique aqui", command=ao_clicar)
    botao.pack(pady=20)

    app.mainloop()


if __name__ == "__main__":
    main()