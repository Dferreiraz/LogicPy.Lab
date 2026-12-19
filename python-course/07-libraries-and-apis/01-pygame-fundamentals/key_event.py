import pygame

pygame.init()
tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption('Evento de teclado')

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                rodando = False

    tela.fill((40, 40, 40))
    pygame.display.flip()

pygame.quit()
