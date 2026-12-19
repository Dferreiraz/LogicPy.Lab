import pygame

pygame.init()
tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption('')
clock = pygame.time.Clock()

x,y = 300,200
PASSO = 20

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT: x -= PASSO
            if evento.key == pygame.K_RIGHT: x += PASSO
            if evento.key == pygame.K_UP: y -= PASSO
            if evento.key == pygame.K_DOWN: y += PASSO

    tela.fill((0,0,0))
    pygame.draw.rect(tela, (0,82,155), (x,y,40,40))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
