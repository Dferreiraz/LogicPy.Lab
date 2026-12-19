"""Funções de desenho da interface do Guardião Estelar."""

import pygame

from config import (
    ALTURA_TELA,
    COR_DANO,
    COR_DOURADA,
    COR_ESTRELA,
    COR_TEXTO,
    FONTE_MEDIA,
    FONTE_PEQUENA,
    FONTE_TITULO,
    FUNDO,
    LARGURA_TELA,
)

_FONTES: dict[int, pygame.font.Font] = {}


def _obter_fonte(tamanho: int) -> pygame.font.Font:
    """Reutiliza as fontes já criadas."""
    if tamanho not in _FONTES:
        _FONTES[tamanho] = pygame.font.Font(None, tamanho)
    return _FONTES[tamanho]


def desenhar_texto(
    tela: pygame.Surface,
    texto: str,
    tamanho: int,
    cor: tuple[int, int, int],
    centro: tuple[int, int] | None = None,
    topo_esquerda: tuple[int, int] | None = None,
) -> None:
    """Desenha texto com a fonte padrão do Pygame."""
    imagem = _obter_fonte(tamanho).render(texto, True, cor)
    if centro is not None:
        retangulo = imagem.get_rect(center=centro)
    else:
        retangulo = imagem.get_rect(topleft=topo_esquerda or (0, 0))
    tela.blit(imagem, retangulo)


def _desenhar_painel(tela: pygame.Surface, transparencia: int) -> None:
    """Escurece o fundo para destacar uma sobreposição."""
    painel = pygame.Surface((LARGURA_TELA, ALTURA_TELA))
    painel.fill((0, 0, 0))
    painel.set_alpha(transparencia)
    tela.blit(painel, (0, 0))


def desenhar_hud(
    tela: pygame.Surface,
    pontos: int,
    recorde: int,
    vidas: int,
    nivel: int,
    escudo_texto: str,
    escudo_cor: tuple[int, int, int],
    mudo: bool,
) -> None:
    """Desenha o HUD unificado no topo da tela."""
    esquerda = [
        (f"PONTOS: {pontos}", COR_TEXTO, (15, 12)),
        (f"RECORDE: {recorde}", COR_DOURADA, (15, 36)),
        (f"VIDAS: {vidas}", COR_DANO, (15, 60)),
    ]
    direita = [
        (f"NÍVEL: {nivel}", COR_TEXTO, (LARGURA_TELA - 165, 12)),
        (escudo_texto, escudo_cor, (LARGURA_TELA - 165, 36)),
        ("SOM: MUDO" if mudo else "SOM: LIGADO", COR_TEXTO, (LARGURA_TELA - 165, 60)),
    ]
    for texto, cor, posicao in esquerda + direita:
        desenhar_texto(
            tela,
            texto,
            FONTE_PEQUENA,
            cor,
            topo_esquerda=posicao,
        )


def desenhar_menu(tela: pygame.Surface, recorde: int, mudo: bool) -> None:
    """Desenha a tela inicial."""
    tela.fill(FUNDO)
    centro = LARGURA_TELA // 2
    desenhar_texto(
        tela,
        "GUARDIÃO ESTELAR",
        FONTE_TITULO,
        COR_DOURADA,
        centro=(centro, 140),
    )
    desenhar_texto(
        tela,
        "Colete estrelas e desvie dos meteoros.",
        FONTE_MEDIA,
        COR_TEXTO,
        centro=(centro, 220),
    )
    desenhar_texto(
        tela,
        f"RECORDE: {recorde}",
        FONTE_MEDIA,
        COR_ESTRELA,
        centro=(centro, 280),
    )
    controles = [
        "<- / ->  mover a nave",
        "ESPAÇO   ativar escudo",
        "P        pausar",
        "M        ligar/desligar o som",
        "ENTER    começar",
        "ESC      sair",
    ]
    for indice, linha in enumerate(controles):
        desenhar_texto(
            tela,
            linha,
            FONTE_PEQUENA,
            COR_TEXTO,
            centro=(centro, 350 + indice * 28),
        )
    status = "SOM: MUDO" if mudo else "SOM: LIGADO"
    desenhar_texto(
        tela,
        status,
        FONTE_PEQUENA,
        COR_TEXTO,
        centro=(centro, ALTURA_TELA - 40),
    )


def desenhar_pausa(tela: pygame.Surface) -> None:
    """Desenha a sobreposição de pausa."""
    _desenhar_painel(tela, 160)
    centro = LARGURA_TELA // 2
    desenhar_texto(
        tela,
        "PAUSADO",
        FONTE_TITULO,
        COR_DOURADA,
        centro=(centro, ALTURA_TELA // 2 - 40),
    )
    desenhar_texto(
        tela,
        "P para continuar",
        FONTE_MEDIA,
        COR_TEXTO,
        centro=(centro, ALTURA_TELA // 2 + 30),
    )


def desenhar_game_over(
    tela: pygame.Surface,
    pontos: int,
    recorde: int,
) -> None:
    """Desenha a tela de fim de jogo."""
    _desenhar_painel(tela, 180)
    centro = LARGURA_TELA // 2
    desenhar_texto(
        tela,
        "GAME OVER",
        FONTE_TITULO,
        COR_DANO,
        centro=(centro, 220),
    )
    desenhar_texto(
        tela,
        f"PONTOS: {pontos}",
        FONTE_MEDIA,
        COR_TEXTO,
        centro=(centro, 300),
    )
    desenhar_texto(
        tela,
        f"RECORDE: {recorde}",
        FONTE_MEDIA,
        COR_DOURADA,
        centro=(centro, 340),
    )
    desenhar_texto(
        tela,
        "R reiniciar   ESC menu",
        FONTE_PEQUENA,
        COR_TEXTO,
        centro=(centro, 420),
    )


def desenhar_aviso_recorde(tela: pygame.Surface) -> None:
    """Mostra o aviso de novo recorde por tempo limitado."""
    desenhar_texto(
        tela,
        "NOVO RECORDE!",
        FONTE_MEDIA,
        COR_DOURADA,
        centro=(LARGURA_TELA // 2, 120),
    )
