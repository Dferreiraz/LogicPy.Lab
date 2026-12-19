import json
import pygame, random
from pathlib import Path

LARGURA, ALTURA = 600, 600
FPS = 60
VEL_NAVE = 7
DURACAO_AVISO_MS = 2000

ARQUIVO_RECORDE = Path(__file__).parent / "high_score.json"

FUNDO = (12, 14, 28)
COR_TEXTO = (240, 240, 240)
COR_ESTRELA_COMUM = (220, 235, 255)
COR_ESTRELA_DOURADA = (255, 215, 60)
COR_RECORDE = (120, 255, 160)


def carregar_recorde(caminho: Path = ARQUIVO_RECORDE) -> int:
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        return int(dados.get("recorde", 0))
    except (FileNotFoundError, json.JSONDecodeError, ValueError, OSError):
        return 0


def salvar_recorde(recorde: int, caminho: Path = ARQUIVO_RECORDE) -> None:
    dados = {"recorde": recorde}
    caminho.write_text(json.dumps(dados, indent=2), encoding="utf-8")


def nova_estrela() -> dict[str, pygame.Rect | str]:
    """Cria uma estrela comum (+10) ou dourada rara (+50)."""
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
    pygame.init()
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("Guardião Estelar — Recorde Persistente")
    clock = pygame.time.Clock()
    fonte = pygame.font.Font(None, 26)
    fonte_aviso = pygame.font.Font(None, 36)

    nave = pygame.Rect(LARGURA // 2 - 25, ALTURA - 80, 50, 50)
    estrelas = [nova_estrela() for _ in range(4)]

    placar = 0
    recorde = carregar_recorde()
    recorde_batido_na_sessao = False
    aviso_ate_ms = 0

    rodando = True
    while rodando:
        agora_ms = pygame.time.get_ticks()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_r:
                placar = 0
                recorde_batido_na_sessao = False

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
                pontos = 50 if estrela["tipo"] == "dourada" else 10
                placar += pontos

                if placar > recorde:
                    recorde = placar
                    salvar_recorde(recorde)
                    if not recorde_batido_na_sessao:
                        recorde_batido_na_sessao = True
                        aviso_ate_ms = agora_ms + DURACAO_AVISO_MS

            if coletou or rect.top > ALTURA:
                estrela.update(nova_estrela())

        tela.fill(FUNDO)

        for estrela in estrelas:
            desenhar_estrela(tela, estrela)

        desenhar_nave(tela, nave)

        tela.blit(fonte.render(f"Pontos: {placar}", True, COR_TEXTO), (15, 12))
        tela.blit(fonte.render(f"Recorde: {recorde}", True, COR_RECORDE), (15, 38))
        tela.blit(fonte.render("R = zerar placar", True, (180, 180, 180)), (15, ALTURA - 34))

        if agora_ms < aviso_ate_ms:
            aviso = fonte_aviso.render("NOVO RECORDE!", True, COR_ESTRELA_DOURADA)
            tela.blit(aviso, aviso.get_rect(center=(LARGURA // 2, 90)))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()