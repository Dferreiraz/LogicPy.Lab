import pygame

pygame.init()
L,A = 600,500
tela = pygame.display.set_mode((L,A))
pygame.display.set_caption('Temas e Cores')
fonte = pygame.font.SysFont("Arial", 16, bold=True)
clock = pygame.time.Clock()

TEMAS = {
    "1": {"nome": "Espaço", "fundo":(12,14,28), "Nave":(90,170,240)},
    "2": {"nome": "Nebulosa", "fundo":(30,10,10), "Nave":(230,120,220)},
    "3": {"nome": "Aurora", "fundo":(6,30,26), "Nave":(90,230,160)},
}

tema = TEMAS["1"]
nave = pygame.Rect(L//2 - 25, A - 80,50,50)

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.unicode in TEMAS:
                tema = TEMAS[evento.unicode]

    tela.fill(tema["fundo"])
    pygame.draw.polygon(tela, tema["Nave"],
                        [
                            (nave.centerx, nave.top),
                            (nave.left, nave.bottom),
                            (nave.right, nave.bottom)
                        ])
    tela.blit(fonte.render(f"Tema: {tema['nome']}", True, (255,255,255)), (15,12))
    aviso = fonte.render("Aperte 1, 2 ou 3 para trocar", True, (210, 210, 210))
    tela.blit(aviso, (15, A - 34))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
