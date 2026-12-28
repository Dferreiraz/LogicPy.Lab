import pygame, random, math, array

LARGURA, ALTURA = 600, 600
FPS = 60
VEL_NAVE = 7

FUNDO = (12, 14, 28)
COR_TEXTO = (240, 240, 240)
COR_ESTRELA_COMUM = (220, 235, 255)
COR_ESTRELA_DOURADA = (255, 215, 60)
COR_DANO = (255, 90, 90)


def gerar_som(
    frequencia_hz: float,
    duracao_s: float,
    volume: float = 0.2,
    taxa_amostragem: int = 22050,
) -> pygame.mixer.Sound | None:
    try:
        total_amostras = int(taxa_amostragem * duracao_s)
        amostras = array.array("h")
        for i in range(total_amostras):
            fade = 1.0 - (i / total_amostras)
            valor = math.sin(2.0 * math.pi * frequencia_hz * i / taxa_amostragem)
            amostras.append(int(valor * fade * volume * 32767))
        return pygame.mixer.Sound(buffer=amostras.tobytes())
    except pygame.error:
        return None


def tocar_som(som: pygame.mixer.Sound | None, mutado: bool) -> None:
    if som is not None and not mutado:
        som.play()


def novo_meteoro() -> pygame.Rect:
    diametro = random.randint(34, 54)
    x = random.randint(10, LARGURA - diametro)
    y = random.randint(-300, -40)
    return pygame.Rect(x, y, diametro, diametro)


def nova_estrela() -> dict[str, pygame.Rect | str]:
    eh_dourada = random.randint(1, 5) == 1
    tamanho = 26 if eh_dourada else 20
    x = random.randint(10, LARGURA - tamanho)
    y = random.randint(-280, -30)
    return {
        "rect": pygame.Rect(x, y, tamanho, tamanho),
        "tipo": "dourada" if eh_dourada else "comum",
    }


def desenhar_nave(tela: pygame.Surface, nave: pygame.Rect) -> None:
    chama = random.randint(8, 18)
    pygame.draw.polygon(
        tela,
        (255, 120, 20),
        [
            (nave.centerx - 8, nave.bottom - 8),
            (nave.centerx + 8, nave.bottom - 8),
            (nave.centerx, nave.bottom + chama),
        ],
    )
    pygame.draw.polygon(
        tela,
        (255, 230, 80),
        [
            (nave.centerx - 4, nave.bottom - 8),
            (nave.centerx + 4, nave.bottom - 8),
            (nave.centerx, nave.bottom + chama - 5),
        ],
    )

    pygame.draw.polygon(
        tela,
        (220, 60, 80),
        [
            (nave.left + 8, nave.centery),
            (nave.left, nave.bottom),
            (nave.left + 15, nave.bottom - 5),
        ],
    )
    pygame.draw.polygon(
        tela,
        (220, 60, 80),
        [
            (nave.right - 8, nave.centery),
            (nave.right, nave.bottom),
            (nave.right - 15, nave.bottom - 5),
        ],
    )

    pontos_corpo = [
        (nave.centerx, nave.top),
        (nave.right - 4, nave.bottom - 4),
        (nave.centerx, nave.bottom - 12),
        (nave.left + 4, nave.bottom - 4),
    ]
    pygame.draw.polygon(tela, (70, 150, 230), pontos_corpo)
    pygame.draw.polygon(tela, (170, 220, 255), pontos_corpo, 2)

    cabine = pygame.Rect(nave.centerx - 5, nave.centery - 6, 10, 16)
    pygame.draw.ellipse(tela, (20, 40, 70), cabine)
    pygame.draw.ellipse(tela, (130, 240, 255), cabine, 2)


def desenhar_meteoro(tela: pygame.Surface, met: pygame.Rect) -> None:
    r = met.width // 2
    cx, cy = met.center

    pontos = [
        (cx - r * 0.25, cy - r * 0.95),
        (cx + r * 0.55, cy - r * 0.80),
        (cx + r * 0.95, cy - r * 0.15),
        (cx + r * 0.75, cy + r * 0.65),
        (cx + r * 0.10, cy + r * 0.95),
        (cx - r * 0.65, cy + r * 0.75),
        (cx - r * 0.95, cy + r * 0.10),
        (cx - r * 0.75, cy - r * 0.55),
    ]
    pygame.draw.polygon(tela, (115, 105, 100), pontos)
    pygame.draw.polygon(tela, (175, 165, 160), pontos, 2)

    pygame.draw.circle(
        tela,
        (80, 72, 68),
        (int(cx - r * 0.30), int(cy - r * 0.20)),
        max(3, int(r * 0.28)),
    )
    pygame.draw.circle(
        tela,
        (80, 72, 68),
        (int(cx + r * 0.32), int(cy + r * 0.25)),
        max(2, int(r * 0.20)),
    )
    pygame.draw.circle(
        tela,
        (90, 82, 78),
        (int(cx - r * 0.15), int(cy + r * 0.45)),
        max(2, int(r * 0.14)),
    )


def desenhar_estrela(
    tela: pygame.Surface,
    estrela: dict[str, pygame.Rect | str],
) -> None:
    rect = estrela["rect"]
    if not isinstance(rect, pygame.Rect):
        return

    cor = COR_ESTRELA_DOURADA if estrela["tipo"] == "dourada" else COR_ESTRELA_COMUM
    pygame.draw.circle(tela, cor, rect.center, rect.width // 2)
    pygame.draw.circle(tela, (255, 255, 255), rect.center, rect.width // 4)


def main() -> None:
    audio_ativo = False
    try:
        pygame.mixer.pre_init(22050, -16, 1, 512)
        pygame.init()
        audio_ativo = pygame.mixer.get_init() is not None
    except pygame.error:
        pygame.init()

    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("Guardião Estelar — Som e Feedback")
    clock = pygame.time.Clock()
    fonte = pygame.font.Font(None, 26)
    fonte_feedback = pygame.font.Font(None, 28)

    som_estrela = gerar_som(660, 0.10, 0.2) if audio_ativo else None
    som_dourada = gerar_som(990, 0.18, 0.25) if audio_ativo else None
    som_dano = gerar_som(140, 0.25, 0.3) if audio_ativo else None

    nave = pygame.Rect(LARGURA // 2 - 25, ALTURA - 80, 50, 50)
    meteoros = [novo_meteoro() for _ in range(3)]
    estrelas = [nova_estrela() for _ in range(3)]
    feedbacks: list[dict[str, int | str | tuple[int, int, int]]] = []

    pontos = 0
    vidas = 3
    mutado = False
    flash_ate_ms = 0

    rodando = True
    while rodando:
        agora_ms = pygame.time.get_ticks()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_m:
                mutado = not mutado

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            nave.x -= VEL_NAVE
        if teclas[pygame.K_RIGHT]:
            nave.x += VEL_NAVE
        nave.clamp_ip(tela.get_rect())

        for estrela in estrelas:
            rect = estrela["rect"]
            if not isinstance(rect, pygame.Rect):
                continue

            rect.y += 5
            coletou = nave.colliderect(rect)

            if coletou:
                eh_dourada = estrela["tipo"] == "dourada"
                valor = 50 if eh_dourada else 10
                cor = COR_ESTRELA_DOURADA if eh_dourada else COR_ESTRELA_COMUM
                pontos += valor
                tocar_som(som_dourada if eh_dourada else som_estrela, mutado)
                feedbacks.append(
                    {
                        "texto": f"+{valor}",
                        "x": rect.centerx,
                        "y": rect.centery,
                        "cor": cor,
                        "ate": agora_ms + 700,
                    }
                )

            if coletou or rect.top > ALTURA:
                estrela.update(nova_estrela())

        for met in meteoros:
            met.y += 5
            bateu = nave.colliderect(met)
            if bateu:
                vidas -= 1
                flash_ate_ms = agora_ms + 120
                tocar_som(som_dano, mutado)
                feedbacks.append(
                    {
                        "texto": "-1 VIDA",
                        "x": nave.centerx,
                        "y": nave.top - 10,
                        "cor": COR_DANO,
                        "ate": agora_ms + 800,
                    }
                )
                if vidas <= 0:
                    vidas = 3

            if bateu or met.top > ALTURA:
                met.update(novo_meteoro())

        feedbacks_ativos = []
        for fb in feedbacks:
            ate = fb["ate"]
            y = fb["y"]
            if isinstance(ate, int) and isinstance(y, int) and agora_ms < ate:
                fb["y"] = y - 1
                feedbacks_ativos.append(fb)
        feedbacks = feedbacks_ativos

        fundo_atual = (65, 20, 25) if agora_ms < flash_ate_ms else FUNDO
        tela.fill(fundo_atual)

        for estrela in estrelas:
            desenhar_estrela(tela, estrela)

        for met in meteoros:
            desenhar_meteoro(tela, met)

        desenhar_nave(tela, nave)

        for fb in feedbacks:
            texto = fb["texto"]
            cor = fb["cor"]
            x = fb["x"]
            y = fb["y"]
            if (
                isinstance(texto, str)
                and isinstance(cor, tuple)
                and isinstance(x, int)
                and isinstance(y, int)
            ):
                surf = fonte_feedback.render(texto, True, cor)
                tela.blit(surf, surf.get_rect(center=(x, y)))

        tela.blit(fonte.render(f"Pontos: {pontos}", True, COR_TEXTO), (15, 12))
        tela.blit(fonte.render(f"Vidas: {vidas}", True, COR_DANO), (15, 38))
        status_som = "MUDO" if mutado else "SOM ON"
        tela.blit(
            fonte.render(f"M: {status_som}", True, COR_TEXTO),
            (LARGURA - 115, 12),
        )

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()