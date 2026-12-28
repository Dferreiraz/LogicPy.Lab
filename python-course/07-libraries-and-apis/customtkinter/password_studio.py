import secrets
import string

import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def gerar_senha(
    comprimento: int = 12,
    usar_maiusculas: bool = True,
    usar_numeros: bool = True,
    usar_especiais: bool = True,
) -> str:
    """Gera uma senha segura conforme os critérios selecionados."""
    caracteres = string.ascii_lowercase
    if usar_maiusculas:
        caracteres += string.ascii_uppercase
    if usar_numeros:
        caracteres += string.digits
    if usar_especiais:
        caracteres += string.punctuation

    return "".join(secrets.choice(caracteres) for _ in range(comprimento))


def avaliar_forca(senha: str) -> tuple[float, str, str]:
    """Avalia a força da senha e retorna (progresso, rótulo, cor)."""
    pontos = 0
    if len(senha) >= 8:
        pontos += 1
    if len(senha) >= 14:
        pontos += 1
    if any(c.isupper() for c in senha):
        pontos += 1
    if any(c.isdigit() for c in senha):
        pontos += 1
    if any(c in string.punctuation for c in senha):
        pontos += 1

    if pontos <= 2:
        return 0.30, "Fraca", "#ef4444"
    if pontos == 3:
        return 0.55, "Média", "#f59e0b"
    if pontos == 4:
        return 0.80, "Forte", "#22c55e"
    return 1.0, "Muito Forte", "#06b6d4"


def main() -> None:
    """Executa a interface gráfica do Password Studio."""
    app = ctk.CTk()
    app.title("LogicPy.Lab — Password Studio")
    app.geometry("500x640")
    app.minsize(460, 580)

    historico: list[str] = []

    card = ctk.CTkFrame(app, corner_radius=14)
    card.pack(padx=20, pady=20, fill="both", expand=True)

    ctk.CTkLabel(
        card,
        text="Password Studio",
        font=ctk.CTkFont(size=22, weight="bold"),
    ).pack(pady=(20, 4))

    ctk.CTkLabel(
        card,
        text="Evolução desktop do LogicPy Password Manager",
        text_color="gray70",
    ).pack(pady=(0, 16))

    # Campo da senha gerada + botão copiar
    frame_saida = ctk.CTkFrame(card, fg_color="transparent")
    frame_saida.pack(padx=20, fill="x")

    entrada_senha = ctk.CTkEntry(
        frame_saida,
        font=ctk.CTkFont(family="Consolas", size=15, weight="bold"),
        height=40,
        justify="center",
    )
    entrada_senha.pack(side="left", fill="x", expand=True, padx=(0, 8))

    status_copia = ctk.CTkLabel(card, text="", font=ctk.CTkFont(size=12))

    def copiar_senha() -> None:
        senha_atual = entrada_senha.get()
        if not senha_atual:
            return
        app.clipboard_clear()
        app.clipboard_append(senha_atual)
        status_copia.configure(
            text="Senha copiada para a área de transferência!",
            text_color="#22c55e",
        )

    ctk.CTkButton(
        frame_saida,
        text="Copiar",
        width=85,
        height=40,
        command=copiar_senha,
    ).pack(side="right")

    # Barra de força
    barra_forca = ctk.CTkProgressBar(card, height=10)
    barra_forca.set(0)
    barra_forca.pack(padx=20, pady=(12, 4), fill="x")

    label_forca = ctk.CTkLabel(
        card,
        text="Força: —",
        font=ctk.CTkFont(size=12, weight="bold"),
    )
    label_forca.pack()

    def atualizar_barra_forca(senha: str) -> None:
        if not senha:
            barra_forca.set(0)
            label_forca.configure(text="Força: —", text_color="gray70")
            return
        progresso, rotulo, cor = avaliar_forca(senha)
        barra_forca.set(progresso)
        barra_forca.configure(progress_color=cor)
        label_forca.configure(text=f"Força: {rotulo}", text_color=cor)

    entrada_senha.bind(
        "<KeyRelease>",
        lambda _event: atualizar_barra_forca(entrada_senha.get()),
    )

    status_copia.pack(pady=(2, 10))

    # Slider de comprimento (6 a 50, mesmo limite do projeto CLI)
    label_tamanho = ctk.CTkLabel(card, text="Comprimento: 16 caracteres")
    label_tamanho.pack(pady=(4, 2))

    def atualizar_label_tamanho(valor: float) -> None:
        label_tamanho.configure(text=f"Comprimento: {int(valor)} caracteres")

    slider_tamanho = ctk.CTkSlider(
        card,
        from_=6,
        to=50,
        number_of_steps=44,
        command=atualizar_label_tamanho,
    )
    slider_tamanho.set(16)
    slider_tamanho.pack(padx=30, pady=(0, 14), fill="x")

    # Checkboxes de critérios
    frame_opcoes = ctk.CTkFrame(card, fg_color="transparent")
    frame_opcoes.pack(padx=30, fill="x")

    var_maiusculas = ctk.BooleanVar(value=True)
    var_numeros = ctk.BooleanVar(value=True)
    var_especiais = ctk.BooleanVar(value=True)

    ctk.CTkCheckBox(frame_opcoes, text="Maiúsculas (A-Z)", variable=var_maiusculas).pack(
        anchor="w", pady=4
    )
    ctk.CTkCheckBox(frame_opcoes, text="Números (0-9)", variable=var_numeros).pack(
        anchor="w", pady=4
    )
    ctk.CTkCheckBox(frame_opcoes, text="Especiais (!@#$...)", variable=var_especiais).pack(
        anchor="w", pady=4
    )

    # Histórico da sessão
    ctk.CTkLabel(
        card,
        text="Histórico da sessão",
        font=ctk.CTkFont(size=13, weight="bold"),
    ).pack(anchor="w", padx=20, pady=(14, 4))

    caixa_historico = ctk.CTkTextbox(
        card,
        height=95,
        font=ctk.CTkFont(family="Consolas", size=12),
    )
    caixa_historico.pack(padx=20, fill="x")
    caixa_historico.configure(state="disabled")

    def gerar_e_exibir() -> None:
        tamanho = int(slider_tamanho.get())
        senha = gerar_senha(
            comprimento=tamanho,
            usar_maiusculas=var_maiusculas.get(),
            usar_numeros=var_numeros.get(),
            usar_especiais=var_especiais.get(),
        )
        entrada_senha.delete(0, "end")
        entrada_senha.insert(0, senha)
        status_copia.configure(text="")

        atualizar_barra_forca(senha)

        historico.insert(0, senha)
        caixa_historico.configure(state="normal")
        caixa_historico.delete("1.0", "end")
        caixa_historico.insert("1.0", "\n".join(historico[:6]))
        caixa_historico.configure(state="disabled")

    ctk.CTkButton(
        card,
        text="Gerar Nova Senha",
        height=40,
        font=ctk.CTkFont(size=14, weight="bold"),
        command=gerar_e_exibir,
    ).pack(padx=20, pady=16, fill="x")

    # Gera uma senha inicial ao abrir
    gerar_e_exibir()

    app.mainloop()


if __name__ == "__main__":
    main()