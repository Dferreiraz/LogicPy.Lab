# MELHORIAS DO "GUARDIÃO ESTELAR" - 02 de 10 (Nível: Fácil)
# Dois tipos de item: estrela comum (amarela, +10) e estrela DOURADA rara (+50)
# Mostra como usar um campo "tipo" para dar comportamentos diferentes.
import pygame, random
pygame.init()
L, A = 600, 600
tela = pygame.display.set_mode((600, 600))
pygame.display.set_caption('Estrela Dourada')
fonte = pygame.font.SysFont("Arial", 16, bold=True)
clock = pygame.time.Clock()

AMARELO = (204, 205, 50)
DOURADO = (255, 150, 20)
VEL_NAVE = 7

nave = pygame.Rect(L // 2 - 25, A - 80, 50, 50)
placar = 0


def nova_estrela():
    # 1 em 5 vezes a estrela nasce dourada
    tipo = "dourada" if random.randint(1, 5) == 1 else "comum"
    r = pygame.Rect(random.randint(10, L - 34), random.randint(-200, -30), 24, 24)
    return {"rect": r, "tipo": tipo}


estrelas = [nova_estrela() for _ in range(5)]


def desenhar_estrela(est):
    cx, cy = est["rect"].center
    cor = DOURADO if est["tipo"] == "dourada" else AMARELO
    tam = 15 if est["tipo"] == "dourada" else 12
    pygame.draw.polygon(tela, cor, [
        (cx, cy - tam),
        (cx + tam, cy),
        (cx, cy + tam),
        (cx - tam, cy)
    ])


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
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        nave.x -= VEL_NAVE
    if teclas[pygame.K_RIGHT]:
        nave.x += VEL_NAVE
    nave.clamp_ip(tela.get_rect())

    for est in estrelas:
        est["rect"].y += 4
        pegou = nave.colliderect(est["rect"])
        if pegou:
            placar += 50 if est["tipo"] == "dourada" else 10
        if pegou or est["rect"].top > A:
            novo = nova_estrela()
            est["rect"], est["tipo"] = novo["rect"], novo["tipo"]

    tela.fill((12, 14, 28))
    for est in estrelas:
        desenhar_estrela(est)

    desenhar_nave()

    tela.blit(fonte.render(f"Pontos: {placar}", True, (255, 255, 255)), (15, 12))
    tela.blit(fonte.render("Dourada vale 50! (Setas <-  ->)", True, DOURADO), (350, 12))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
