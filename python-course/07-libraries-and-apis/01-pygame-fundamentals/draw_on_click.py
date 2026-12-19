import pygame

pygame.init()
tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption('Clique para desenhar')

pontos = []

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.MOUSEBUTTONDOWN:
            pontos.append(evento.pos)

    tela.fill((0,0,0))
    for p in pontos:
        pygame.draw.circle(tela, (245,130,32), p,15)

    pygame.display.flip()

pygame.quit()
