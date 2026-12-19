import pygame

pygame.init()
tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption('Mude de cor (espaço)')

cor = (30, 30, 60)

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            cor = (0,120,90)
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
            cor = (30, 30, 60)

    tela.fill(cor)
    pygame.display.flip()

pygame.quit()
