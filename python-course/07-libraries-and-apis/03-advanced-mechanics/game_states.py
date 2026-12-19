import pygame, random

LARGURA, ALTURA = 600, 600
FPS = 60
VEL_NAVE = 7

FUNDO = (12, 14, 28)
COR_TEXTO = (240, 240, 240)
COR_TITULO = (130, 220, 255)
COR_DESTAQUE = (255, 215, 90)
COR_VIDAS = (255, 110, 110)

ESTADO_MENU = "menu"
ESTADO_JOGANDO = "jogando"
ESTADO_PAUSADO = "pausado"
ESTADO_GAME_OVER = "game_over"


def novo_meteoro() -> pygame.Rect:
    diametro = random.randint(34, 54)
    x = random.randint(10, LARGURA - diametro)
    y = random.randint(-300, -40)
    return pygame.Rect(x, y, diametro, diametro)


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


def desenhar_texto_centralizado(
    tela: pygame.Surface,
    fonte: pygame.font.Font,
    texto: str,
    cor: tuple[int, int, int],
    y: int,
) -> None:
    superficie = fonte.render(texto, True, cor)
    tela.blit(superficie, superficie.get_rect(center=(LARGURA // 2, y)))


def main() -> None:
    pygame.init()
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("Guardião Estelar — Estados de Jogo")
    clock = pygame.time.Clock()
    fonte = pygame.font.Font(None, 26)
    fonte_titulo = pygame.font.Font(None, 52)

    nave = pygame.Rect(LARGURA // 2 - 25, ALTURA - 80, 50, 50)
    meteoros = [novo_meteoro() for _ in range(4)]
    vidas = 3
    estado = ESTADO_MENU

    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

            if evento.type == pygame.KEYDOWN:
                if estado == ESTADO_MENU and evento.key in (
                    pygame.K_RETURN,
                    pygame.K_SPACE,
                ):
                    estado = ESTADO_JOGANDO
                elif estado == ESTADO_JOGANDO and evento.key == pygame.K_p:
                    estado = ESTADO_PAUSADO
                elif estado == ESTADO_PAUSADO and evento.key == pygame.K_p:
                    estado = ESTADO_JOGANDO
                elif estado == ESTADO_GAME_OVER and evento.key == pygame.K_r:
                    nave.topleft = (LARGURA // 2 - 25, ALTURA - 80)
                    meteoros = [novo_meteoro() for _ in range(4)]
                    vidas = 3
                    estado = ESTADO_JOGANDO

        if estado == ESTADO_JOGANDO:
            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_LEFT]:
                nave.x -= VEL_NAVE
            if teclas[pygame.K_RIGHT]:
                nave.x += VEL_NAVE
            nave.clamp_ip(tela.get_rect())

            for met in meteoros:
                met.y += 5
                bateu = nave.colliderect(met)
                if bateu:
                    vidas -= 1
                    if vidas <= 0:
                        estado = ESTADO_GAME_OVER
                if bateu or met.top > ALTURA:
                    met.update(novo_meteoro())

        tela.fill(FUNDO)

        if estado == ESTADO_MENU:
            desenhar_nave(tela, nave)
            desenhar_texto_centralizado(
                tela, fonte_titulo, "GUARDIÃO ESTELAR", COR_TITULO, 200
            )
            desenhar_texto_centralizado(
                tela, fonte, "ENTER ou ESPAÇO para iniciar", COR_DESTAQUE, 290
            )
            desenhar_texto_centralizado(
                tela, fonte, "Setas: mover  |  P: pausar", COR_TEXTO, 330
            )

        elif estado == ESTADO_JOGANDO:
            for met in meteoros:
                desenhar_meteoro(tela, met)
            desenhar_nave(tela, nave)
            tela.blit(fonte.render(f"Vidas: {vidas}", True, COR_VIDAS), (15, 12))
            tela.blit(fonte.render("P = pausar", True, COR_TEXTO), (LARGURA - 115, 12))

        elif estado == ESTADO_PAUSADO:
            for met in meteoros:
                desenhar_meteoro(tela, met)
            desenhar_nave(tela, nave)
            desenhar_texto_centralizado(
                tela, fonte_titulo, "PAUSADO", COR_DESTAQUE, 260
            )
            desenhar_texto_centralizado(
                tela, fonte, "Pressione P para continuar", COR_TEXTO, 320
            )

        elif estado == ESTADO_GAME_OVER:
            desenhar_texto_centralizado(
                tela, fonte_titulo, "GAME OVER", COR_VIDAS, 230
            )
            desenhar_texto_centralizado(
                tela, fonte, "Pressione R para reiniciar", COR_DESTAQUE, 300
            )

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()