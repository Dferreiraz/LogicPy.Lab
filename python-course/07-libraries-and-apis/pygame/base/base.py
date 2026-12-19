import pygame

pygame.init()
tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption('')

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    tela.fill((0, 0, 0))
    pygame.display.flip()

pygame.quit()
