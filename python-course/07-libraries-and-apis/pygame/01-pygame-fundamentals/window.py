# pygame
# pip install pygame
# python package

import pygame

pygame.init()
tela = pygame.display.set_mode((500, 500))
pygame.display.set_caption('Minha primeira janela')

AZUL = (0, 0, 255)
SOFT_ROYALBLUE = (61,64,237)

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    # Exemplo de cor 01
    # tela.fill((30, 30, 60))

    # Exemplo de cor 02
    tela.fill(AZUL)

    # Exemplo de cor 03
    # tela.fill(SOFT_ROYALBLUE)

    pygame.display.flip()

pygame.quit()
