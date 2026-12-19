# MELHORIAS DO "GUARDIÃO ESTELAR" - 03 de 10 (Nível: Fácil)
# Guardar o RECORDE da sessão: sempre que os pontos passam do recorde, atualiza.
# Também mostra "NOVO RECORDE!" quando acontece. (Setas movem; R zera os pontos.)

import pygame, random
pygame.init()
L, A = 600, 600
tela = pygame.display.set_mode((600, 600))
pygame.display.set_caption('Estrela Dourada')
fonte = pygame.font.SysFont("Arial", 16, bold=True)
clock = pygame.time.Clock()

AMARELO = (204, 205, 50)
VEL_NAVE = 7

nave = pygame.Rect(L // 2 - 25, A - 80, 50, 50)
placar = 0
recorde = 0

def nova_estrela():
    return pygame.Rect(random.randint(10, L - 34), random.randint(-200, -30), 24, 24)

estrelas = [nova_estrela() for _ in range(5)]

def desenhar_nave():
    # 1. Fogo do propulsor (oscila aleatoriamente para parecer motor ligado)
    chama = random.randint(8, 18)
    pygame.draw.polygon(tela, (255, 120, 20), [
        (nave.centerx - 8, nave.bottom - 8),
        (nave.centerx + 8, nave.bottom - 8),
        (nave.centerx, nave.bottom + chama)
    ])
    pygame.draw.polygon(tela, (255, 230, 80), [
        (nave.centerx - 4, nave.bottom - 8),
        (nave.centerx + 4, nave.bottom - 8),
        (nave.centerx, nave.bottom + chama - 5)
    ])

    # 2. Asas / Turbinas laterais
    pygame.draw.polygon(tela, (220, 60, 80), [
        (nave.left + 8, nave.centery),
        (nave.left, nave.bottom),
        (nave.left + 15, nave.bottom - 5)
    ])
    pygame.draw.polygon(tela, (220, 60, 80), [
        (nave.right - 8, nave.centery),
        (nave.right, nave.bottom),
        (nave.right - 15, nave.bottom - 5)
    ])

    # 3. Fuselagem principal
    pontos_corpo = [
        (nave.centerx, nave.top),               # Bico
        (nave.right - 4, nave.bottom - 4),      # Ponta direita
        (nave.centerx, nave.bottom - 12),       # Recorte central traseiro
        (nave.left + 4, nave.bottom - 4)        # Ponta esquerda
    ]
    pygame.draw.polygon(tela, (70, 150, 230), pontos_corpo)
    pygame.draw.polygon(tela, (170, 220, 255), pontos_corpo, 2)  # Contorno claro

    # 4. Cabine do piloto
    cabine = pygame.Rect(nave.centerx - 5, nave.centery - 6, 10, 16)
    pygame.draw.ellipse(tela, (20, 40, 70), cabine)
    pygame.draw.ellipse(tela, (130, 240, 255), cabine, 2)

rodando = True
while rodando:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            rodando = False
        if e.type == pygame.KEYDOWN and e.key == pygame.K_r:
            placar = 0

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]: nave.x -= VEL_NAVE
    if teclas[pygame.K_RIGHT]: nave.x += VEL_NAVE
    nave.clamp_ip(tela.get_rect())

    for estrela in estrelas:
        estrela.y += 4
        pegou = nave.colliderect(estrela)
        if pegou:
            placar += 10
            if placar > recorde:
                recorde = placar
        if pegou or estrela.top > A:
            estrela.x = random.randint(10, L - 34)
            estrela.y = random.randint(-120, -30)

    tela.fill((12,14,28))
    for estrela in estrelas:
        cx, cy = estrela.center
        pygame.draw.polygon(
            tela,
            AMARELO,
            [(cx, cy - 12), (cx + 12, cy), (cx, cy + 12), (cx - 12, cy)],
        )

    # Nave anterior (triângulo simples):
    # pygame.draw.polygon(
    #     tela,
    #     (90, 170, 240),
    #     [
    #         (nave.centerx, nave.top),
    #         (nave.left, nave.bottom),
    #         (nave.right, nave.bottom),
    #     ],
    # )
    desenhar_nave()

    tela.blit(fonte.render(f"Pontos: {placar}", True, (255, 255, 255)), (15, 12))
    tela.blit(fonte.render(f"Recorde: {recorde}", True, AMARELO), (15, 44))
    if placar == recorde and placar > 0:
        msg = fonte.render("NOVO RECORDE", True, (120,230,120))
        tela.blit(msg, (L // 2 - msg.get_width() // 2, 14))
    tela.blit(fonte.render("R zera os pontos", True, (210,210,210)), (450, 12))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
