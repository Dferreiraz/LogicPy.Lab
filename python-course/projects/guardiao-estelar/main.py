"""Ponto de entrada do Guardião Estelar."""

import pygame

from config import ALTURA_TELA, LARGURA_TELA, TITULO
from game import Jogo


def main() -> None:
    """Inicializa o Pygame e executa o jogo."""
    pygame.mixer.pre_init(44100, -16, 1, 512)
    pygame.init()
    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption(TITULO)
    relogio = pygame.time.Clock()
    Jogo(tela, relogio).run()
    pygame.quit()


if __name__ == "__main__":
    main()
