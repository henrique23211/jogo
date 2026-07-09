import pygame
import random

# ==========================
# Inicialização
# ==========================
pygame.init()

LARGURA = 600
ALTURA = 400
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Game - Comidas Infinitas")

clock = pygame.time.Clock()
FPS = 10

TAMANHO = 20

# Cores
PRETO = (0, 0, 0)
VERDE = (0, 200, 0)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)
CINZA = (40, 40, 40)
AZUL = (30, 144, 255)

# Fontes
titulo = pygame.font.SysFont("Arial", 50, True)
fonte = pygame.font.SysFont("Arial", 25)
fonte_pequena = pygame.font.SysFont("Arial", 20)


# ==========================
# Funções
# ==========================

def desenhar_cobra(cobra):
    for bloco in cobra:
        pygame.draw.rect(TELA, VERDE, (bloco[0], bloco[1], TAMANHO, TAMANHO))
        pygame.draw.rect(TELA, PRETO, (bloco[0], bloco[1], TAMANHO, TAMANHO), 1)


def mostrar_pontos(pontos):
    texto = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    TELA.blit(texto, (10, 10))


def gerar_comida(cobra, comidas):
    while True:
        x = random.randrange(0, LARGURA, TAMANHO)
        y = random.randrange(0, ALTURA, TAMANHO)

        if [x, y] not in cobra and (x, y) not in comidas:
            return (x, y)


# ==========================
# Tela Inicial
# ==========================

def tela_inicial():

    while True:

        TELA.fill(AZUL)

        texto1 = titulo.render("SNAKE GAME", True, BRANCO)
        texto2 = fonte.render("ENTER - Jogar", True, BRANCO)
        texto3 = fonte.render("ESC - Sair", True, BRANCO)

        TELA.blit(texto1, (140, 90))
        TELA.blit(texto2, (190, 200))
        TELA.blit(texto3, (210, 240))

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()


# ==========================
# Tela Game Over
# ==========================

def tela_game_over(pontos):

    while True:

        TELA.fill(PRETO)

        t1 = titulo.render("GAME OVER", True, VERMELHO)
        t2 = fonte.render(f"Pontuação: {pontos}", True, BRANCO)
        t3 = fonte_pequena.render("ENTER - Jogar novamente", True, BRANCO)
        t4 = fonte_pequena.render("ESC - Sair", True, BRANCO)

        TELA.blit(t1, (130, 80))
        TELA.blit(t2, (210, 170))
        TELA.blit(t3, (170, 240))
        TELA.blit(t4, (240, 270))

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return True

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()

        clock.tick(10)


# ==========================
# Jogo
# ==========================

def jogo():

    x = LARGURA // 2
    y = ALTURA // 2

    dx = 0
    dy = 0

    cobra = [[x, y]]
    comprimento = 1

    # Lista de comidas
    comidas = []
    comidas.append(gerar_comida(cobra, comidas))

    while True:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -TAMANHO
                    dy = 0

                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = TAMANHO
                    dy = 0

                elif event.key == pygame.K_UP and dy == 0:
                    dx = 0
                    dy = -TAMANHO

                elif event.key == pygame.K_DOWN and dy == 0:
                    dx = 0
                    dy = TAMANHO

        x += dx
        y += dy

        # Colisão com parede
        if x < 0 or x >= LARGURA or y < 0 or y >= ALTURA:
            break

        cabeca = [x, y]
        cobra.append(cabeca)

        if len(cobra) > comprimento:
            del cobra[0]

        # Colisão consigo mesma
        if cabeca in cobra[:-1]:
            break

        # Comer comida
        for comida in comidas[:]:

            if (x, y) == comida:

                comidas.remove(comida)

                comprimento += 1

                # Aparecem DUAS novas comidas
                comidas.append(gerar_comida(cobra, comidas))
                comidas.append(gerar_comida(cobra, comidas))

        # Desenho
        TELA.fill(CINZA)

        for comida in comidas:
            pygame.draw.rect(
                TELA,
                VERMELHO,
                (comida[0], comida[1], TAMANHO, TAMANHO)
            )

        desenhar_cobra(cobra)
        mostrar_pontos(comprimento - 1)

        pygame.display.update()

        clock.tick(FPS)

    return comprimento - 1


# ==========================
# Programa Principal
# ==========================

while True:

    tela_inicial()

    pontos = jogo()

    if not tela_game_over(pontos):
        break