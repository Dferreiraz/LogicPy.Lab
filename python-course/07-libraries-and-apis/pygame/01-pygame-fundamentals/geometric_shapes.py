from turtledemo import clock

import pygame

pygame.init()
tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption('Formas Geometricas')
clock = pygame.time.Clock()

BRANCO = (240, 240, 240)
AZUL = (77, 183, 244)
LARANJA = (245, 130, 32)
PRETO = (20, 20, 20)

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    tela.fill(BRANCO)
    pygame.draw.rect(tela, AZUL, (220, 240, 200, 120))
    pygame.draw.circle(tela, LARANJA, (320, 100), 80)
    pygame.draw.line(tela, PRETO, (100,400),(500,400),10)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
