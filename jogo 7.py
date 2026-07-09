import pygame
import random

# ==========================
# Inicialização
# ==========================

pygame.init()

# Tela
LARGURA = 600
ALTURA = 400

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
FPS = 15

TAMANHO = 20


# Cores
PRETO = (0, 0, 0)
VERDE = (0, 200, 0)
VERDE_CLARO = (80, 230, 80)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)
CINZA = (40, 40, 40)
AZUL = (30, 144, 255)


# Fontes
titulo = pygame.font.SysFont("Arial", 50, True)
fonte = pygame.font.SysFont("Arial", 25)
fonte_pequena = pygame.font.SysFont("Arial", 20)


# ==========================
# Desenhar cobra
# ==========================

def desenhar_cobra(cobra):

    # Corpo
    for bloco in cobra[:-1]:

        pygame.draw.rect(
            TELA,
            VERDE,
            (bloco[0], bloco[1], TAMANHO, TAMANHO)
        )

        pygame.draw.rect(
            TELA,
            PRETO,
            (bloco[0], bloco[1], TAMANHO, TAMANHO),
            1
        )


    # Cabeça
    x, y = cobra[-1]

    pygame.draw.rect(
        TELA,
        VERDE_CLARO,
        (x, y, TAMANHO, TAMANHO)
    )

    pygame.draw.rect(
        TELA,
        PRETO,
        (x, y, TAMANHO, TAMANHO),
        1
    )


    # Olhos
    pygame.draw.circle(
        TELA,
        BRANCO,
        (x + 6, y + 6),
        3
    )

    pygame.draw.circle(
        TELA,
        BRANCO,
        (x + 14, y + 6),
        3
    )


    # Pupilas
    pygame.draw.circle(
        TELA,
        PRETO,
        (x + 6, y + 6),
        1
    )

    pygame.draw.circle(
        TELA,
        PRETO,
        (x + 14, y + 6),
        1
    )


    # Língua
    pygame.draw.line(
        TELA,
        VERMELHO,
        (x + TAMANHO, y + 10),
        (x + TAMANHO + 8, y + 10),
        2
    )


# ==========================
# Pontos
# ==========================

def mostrar_pontos(pontos):

    texto = fonte.render(
        f"Pontos: {pontos}",
        True,
        BRANCO
    )

    TELA.blit(texto, (10, 10))


# ==========================
# Criar comida
# ==========================

def gerar_comida(cobra):

    while True:

        x = random.randrange(
            0,
            LARGURA,
            TAMANHO
        )

        y = random.randrange(
            0,
            ALTURA,
            TAMANHO
        )

        if [x, y] not in cobra:
            return x, y


# ==========================
# Tela inicial
# ==========================

def tela_inicial():

    while True:

        TELA.fill(AZUL)

        t1 = titulo.render(
            "SNAKE GAME",
            True,
            BRANCO
        )

        t2 = fonte.render(
            "ENTER - Jogar",
            True,
            BRANCO
        )

        t3 = fonte.render(
            "ESC - Sair",
            True,
            BRANCO
        )


        TELA.blit(t1, (140, 90))
        TELA.blit(t2, (190, 200))
        TELA.blit(t3, (220, 240))


        pygame.display.update()


        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                quit()


            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()



# ==========================
# Game Over
# ==========================

def tela_game_over(pontos):

    while True:

        TELA.fill(PRETO)


        t1 = titulo.render(
            "GAME OVER",
            True,
            VERMELHO
        )

        t2 = fonte.render(
            f"Pontos: {pontos}",
            True,
            BRANCO
        )

        t3 = fonte_pequena.render(
            "ENTER - Jogar novamente",
            True,
            BRANCO
        )

        t4 = fonte_pequena.render(
            "ESC - Sair",
            True,
            BRANCO
        )


        TELA.blit(t1, (135, 80))
        TELA.blit(t2, (220, 170))
        TELA.blit(t3, (180, 240))
        TELA.blit(t4, (240, 275))


        pygame.display.update()


        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                quit()


            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return True

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()


        clock.tick(10)



# ==========================
# Jogo
# ==========================

def jogo():

    x = LARGURA // 2
    y = ALTURA // 2


    dx = TAMANHO
    dy = 0


    cobra = [[x, y]]

    comprimento = 1


    comida_x, comida_y = gerar_comida(cobra)



    while True:


        for event in pygame.event.get():


            if event.type == pygame.QUIT:
                pygame.quit()
                quit()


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



        # Bateu na parede

        if x < 0 or x >= LARGURA or y < 0 or y >= ALTURA:

            break



        cabeca = [x, y]

        cobra.append(cabeca)



        if len(cobra) > comprimento:

            del cobra[0]



        # Bateu no próprio corpo

        if cabeca in cobra[:-1]:

            break



        # Comeu

        if x == comida_x and y == comida_y:

            comprimento += 1

            comida_x, comida_y = gerar_comida(cobra)



        # Desenho

        TELA.fill(CINZA)



        pygame.draw.rect(
            TELA,
            VERMELHO,
            (
                comida_x,
                comida_y,
                TAMANHO,
                TAMANHO
            )
        )


        desenhar_cobra(cobra)


        mostrar_pontos(comprimento - 1)



        pygame.display.update()


        clock.tick(FPS)



    return comprimento - 1



# ==========================
# Programa principal
# ==========================

while True:

    tela_inicial()

    pontos = jogo()

    tela_game_over(pontos)