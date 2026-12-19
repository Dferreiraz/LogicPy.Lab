import pygame, random

LARGURA, ALTURA = 600, 600
FPS = 60
VEL_NAVE = 7

INTERVALO_NIVEL_MS = 10_000
VEL_INICIAL_METEORO = 4
VEL_MAX_METEORO = 10
QTD_INICIAL_METEOROS = 3
QTD_MAX_METEOROS = 8

FUNDO = (12, 14, 28)
COR_TEXTO = (240, 240, 240)
COR_NIVEL = (255, 215, 90)


def novo_meteoro() -> pygame.Rect:
    """Cria um meteoro em posição horizontal aleatória acima da tela."""
    diametro = random.randint(34, 54)
    x = random.randint(10, LARGURA - diametro)
    y = random.randint(-300, -40)
    return pygame.Rect(x, y, diametro, diametro)


def calcular_dificuldade(tempo_decorrido_ms: int) -> tuple[int, int, int]:
    nivel = 1 + (tempo_decorrido_ms // INTERVALO_NIVEL_MS)
    velocidade = min(VEL_INICIAL_METEORO + (nivel - 1), VEL_MAX_METEORO)
    quantidade = min(QTD_INICIAL_METEOROS + (nivel - 1), QTD_MAX_METEOROS)
    return nivel, velocidade, quantidade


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


def main() -> None:
    pygame.init()
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("Guardião Estelar — Dificuldade Progressiva")
    clock = pygame.time.Clock()
    fonte = pygame.font.Font(None, 26)

    nave = pygame.Rect(LARGURA // 2 - 25, ALTURA - 80, 50, 50)
    meteoros = [novo_meteoro() for _ in range(QTD_INICIAL_METEOROS)]
    inicio_ms = pygame.time.get_ticks()

    rodando = True
    while rodando:
        agora_ms = pygame.time.get_ticks()
        tempo_ms = agora_ms - inicio_ms
        nivel, vel_meteoro, qtd_alvo = calcular_dificuldade(tempo_ms)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            nave.x -= VEL_NAVE
        if teclas[pygame.K_RIGHT]:
            nave.x += VEL_NAVE
        nave.clamp_ip(tela.get_rect())

        while len(meteoros) < qtd_alvo:
            meteoros.append(novo_meteoro())

        for met in meteoros:
            met.y += vel_meteoro
            if met.top > ALTURA:
                met.update(novo_meteoro())

        tela.fill(FUNDO)

        for met in meteoros:
            desenhar_meteoro(tela, met)

        desenhar_nave(tela, nave)

        segundos = tempo_ms // 1000
        tela.blit(
            fonte.render(f"Nível: {nivel}", True, COR_NIVEL),
            (15, 12),
        )
        tela.blit(
            fonte.render(
                f"Vel: {vel_meteoro}  |  Meteoros: {len(meteoros)}",
                True,
                COR_TEXTO,
            ),
            (15, 38),
        )
        tela.blit(
            fonte.render(f"Tempo: {segundos}s", True, COR_TEXTO),
            (LARGURA - 120, 12),
        )

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()