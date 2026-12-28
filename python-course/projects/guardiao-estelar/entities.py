"""Entidades e desenho da nave, dos meteoros e das estrelas."""

import random
from dataclasses import dataclass

import pygame

from config import (
    ALTURA_TELA,
    CHANCE_DOURADA,
    COR_DOURADA,
    COR_ESTRELA,
    LARGURA_TELA,
    TAMANHO_NAVE,
)


@dataclass
class Meteoro:
    """Meteoro rochoso em queda."""

    rect: pygame.Rect


@dataclass
class Estrela:
    """Estrela coletável, comum ou dourada."""

    rect: pygame.Rect
    dourada: bool


def criar_nave() -> pygame.Rect:
    """Cria a nave na parte inferior central da tela."""
    return pygame.Rect(
        LARGURA_TELA // 2 - TAMANHO_NAVE // 2,
        ALTURA_TELA - 80,
        TAMANHO_NAVE,
        TAMANHO_NAVE,
    )


def criar_meteoro() -> Meteoro:
    """Cria um meteoro acima da tela, em posição aleatória."""
    diametro = random.randint(34, 54)
    x = random.randint(10, LARGURA_TELA - diametro)
    y = random.randint(-300, -40)
    return Meteoro(pygame.Rect(x, y, diametro, diametro))


def criar_estrela() -> Estrela:
    """Cria uma estrela comum ou dourada acima da tela."""
    dourada = random.randint(1, CHANCE_DOURADA) == 1
    tamanho = 26 if dourada else 20
    x = random.randint(10, LARGURA_TELA - tamanho)
    y = random.randint(-280, -30)
    return Estrela(pygame.Rect(x, y, tamanho, tamanho), dourada)


def reposicionar_meteoro(meteoro: Meteoro) -> None:
    """Recoloca o meteoro no topo da tela."""
    meteoro.rect = criar_meteoro().rect


def reposicionar_estrela(estrela: Estrela) -> None:
    """Recoloca a estrela no topo da tela."""
    nova = criar_estrela()
    estrela.rect = nova.rect
    estrela.dourada = nova.dourada


def desenhar_nave(tela: pygame.Surface, nave: pygame.Rect) -> None:
    """Desenha a nave oficial com propulsor, asas, fuselagem e cabine."""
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
    """Desenha um meteoro rochoso irregular com borda e crateras."""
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


def desenhar_estrela(tela: pygame.Surface, estrela: Estrela) -> None:
    """Desenha a estrela como losango, maior e dourada quando rara."""
    cx, cy = estrela.rect.center
    cor = COR_DOURADA if estrela.dourada else COR_ESTRELA
    raio = 15 if estrela.dourada else 12
    pontos = [(cx, cy - raio), (cx + raio, cy), (cx, cy + raio), (cx - raio, cy)]
    pygame.draw.polygon(tela, cor, pontos)
    pygame.draw.polygon(tela, (255, 255, 255), pontos, 1)
