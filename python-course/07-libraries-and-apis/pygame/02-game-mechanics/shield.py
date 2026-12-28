import pygame, random
pygame.init()
L, A = 600, 600
tela = pygame.display.set_mode((600, 600))
pygame.display.set_caption('Escudo')
fonte = pygame.font.SysFont("Arial", 16, bold=True)
clock = pygame.time.Clock()

CINZA = (150,150,150)
AZUL = (90,170,240)
VEL_NAVE = 7

nave = pygame.Rect(L // 2 - 25, A - 80, 50, 50)
vidas = 3
escudo_ate = 0

def novo_meteoro():
    d = random.randint(34, 54)
    return pygame.Rect(random.randint(10, L - d), random.randint(-300,-40), d, d)

meteoros = [novo_meteoro() for _ in range(4)]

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

def desenhar_meteoro(met):
    r = met.width // 2
    cx, cy = met.center

    # Formato rochoso irregular baseado no centro e raio do Rect
    pontos = [
        (cx - r * 0.25, cy - r * 0.95),
        (cx + r * 0.55, cy - r * 0.80),
        (cx + r * 0.95, cy - r * 0.15),
        (cx + r * 0.75, cy + r * 0.65),
        (cx + r * 0.10, cy + r * 0.95),
        (cx - r * 0.65, cy + r * 0.75),
        (cx - r * 0.95, cy + r * 0.10),
        (cx - r * 0.75, cy - r * 0.55)
    ]
    pygame.draw.polygon(tela, (115, 105, 100), pontos)         # Corpo da rocha
    pygame.draw.polygon(tela, (175, 165, 160), pontos, 2)      # Borda iluminada

    # Crateras internas
    pygame.draw.circle(
        tela,
        (80, 72, 68),
        (int(cx - r * 0.30), int(cy - r * 0.20)),
        max(3, int(r * 0.28)),
    )
    pygame.draw.circle(
        tela,
        (80, 72, 68),
        (int(cx + r * 0.32), int(cy + r * 0.25)),
        max(2, int(r * 0.20)),
    )
    pygame.draw.circle(
        tela,
        (90, 82, 78),
        (int(cx - r * 0.15), int(cy + r * 0.45)),
        max(2, int(r * 0.14)),
    )

rodando = True
while rodando:
    agora = pygame.time.get_ticks()
    escudo_ligado = agora < escudo_ate

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            rodando = False
        if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
            escudo_ate = agora + 3000

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]: nave.x -= VEL_NAVE
    if teclas[pygame.K_RIGHT]: nave.x += VEL_NAVE
    nave.clamp_ip(tela.get_rect())

    for met in meteoros:
        met.y += 5
        bateu = nave.colliderect(met)
        if bateu and not escudo_ligado:
            vidas -= 1
        if bateu or met.top > A:
            d = random.randint(34, 54)
            met.update(random.randint(10, L - d), random.randint(-200,-40), d, d)

    if vidas <= 0:
        rodando = False

    tela.fill((12,14,28))
    for met in meteoros:
        # Meteoro anterior (círculo simples):
        # pygame.draw.circle(tela, CINZA, met.center, met.width // 2)
        desenhar_meteoro(met)

    # Nave anterior (triângulo simples):
    # pygame.draw.polygon(
    #     tela,
    #     AZUL,
    #     [
    #         (nave.centerx, nave.top),
    #         (nave.left, nave.bottom),
    #         (nave.right, nave.bottom),
    #     ],
    # )
    desenhar_nave()

    if escudo_ligado: # bolha de escudo ao redor da nave
        pygame.draw.circle(tela, (120, 200, 255), nave.center, 42, 3)
        restante = (escudo_ate - agora) // 1000 + 1
        texto_escudo = fonte.render(f"Escudo: {restante}s", True, (120, 200, 255))
        tela.blit(texto_escudo, (L - 170, 12))

    tela.blit(fonte.render(f"Vidas: {vidas}", True, (255, 110, 110)), (15, 12))
    tela.blit(fonte.render("ESPAÇO = escudo", True, (210, 210, 210)), (15, A - 34))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
