import pygame

pygame.init()
tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption('Bandeira')

VERDE = (0,140,60)
AMARELO = (255,210,0)
AZUL = (0,50,120)
BRANCO = (255,255,255)

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    tela.fill(VERDE)
    pygame.draw.polygon(tela, AMARELO, [(320,90), (560,240), (320,390), (80,240)])
    pygame.draw.circle(tela, AZUL, (320,240), 80)
    pygame.draw.line(tela, BRANCO, (255,255), (385, 255), 5)

    pygame.display.flip()

pygame.quit()
