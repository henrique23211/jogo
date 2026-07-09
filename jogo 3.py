import pygame
import random
# Inicializacao
pygame.init()
pygame.mixer.init()
# Configuracoes da tela
LARGURA = 600
ALTURA = 400
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Game")
# Cores
PRETO = (0, 0, 0)
VERDE = (0, 200, 0)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)
CINZA = (40, 40, 40)
# Tamanho do bloco
TAMANHO = 20
# Fonte
fonte = pygame.font.SysFont("Arial", 25)
fonte_game_over = pygame.font.SysFont("Arial", 20)
# Relogio
clock = pygame.time.Clock()
FPS = 10
def desenhar_cobra(lista_cobra):
    for bloco in lista_cobra:
        pygame.draw.rect(TELA, VERDE, (bloco[0], bloco[1], TAMANHO, TAMANHO))
        pygame.draw.rect(TELA, PRETO, (bloco[0], bloco[1], TAMANHO, TAMANHO), 1)
def mostrar_pontuacao(pontos):
    texto = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    TELA.blit(texto, (10, 10))
def gerar_comida(cobra):
    while True:
        comida_x = random.randrange(0, LARGURA, TAMANHO)
        comida_y = random.randrange(0, ALTURA, TAMANHO)
        if [comida_x, comida_y] not in cobra:
            return comida_x, comida_y
def tela_game_over(pontos):
    TELA.fill(PRETO)
    msg1 = fonte_game_over.render(
        "Game Over! Pressione C para continuar", True, VERMELHO
    )
    msg2 = fonte_game_over.render(
        "Pressione Q para sair", True, BRANCO
    )
    score = fonte.render(f"Pontuacao final: {pontos}", True, BRANCO)
    TELA.blit(msg1, (120, ALTURA // 2 - 40))
    TELA.blit(msg2, (190, ALTURA // 2))
    TELA.blit(score, (180, ALTURA // 2 + 40))
    pygame.display.update()
def jogo():
    while True:
        # Posicao inicial da cobra
        x = LARGURA // 2
        y = ALTURA // 2
        # Direcao inicial
        dx = 0
        dy = 0
        # Corpo da cobra
        cobra = [[x, y]]
        comprimento = 1
        # Comida
        comida_x, comida_y = gerar_comida(cobra)
        rodando = True
        game_over = False
        while rodando:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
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
            # Atualiza posicao
            x += dx
            y += dy
            # Colisao com borda
            if x < 0 or x >= LARGURA or y < 0 or y >= ALTURA:
                game_over = True
            # Atualiza corpo da cobra
            cabeca = [x, y]
            cobra.append(cabeca)
            if len(cobra) > comprimento:
                del cobra[0]
            # Colisao com o proprio corpo
            if cabeca in cobra[:-1]:
                game_over = True
            # Comer comida
            if x == comida_x and y == comida_y:
                comprimento += 1
                comida_x, comida_y = gerar_comida(cobra)
            # Desenho
            TELA.fill(CINZA)
            pygame.draw.rect(TELA, VERMELHO, (comida_x, comida_y, TAMANHO, TAMANHO))
            desenhar_cobra(cobra)
            mostrar_pontuacao(comprimento - 1)
            pygame.display.update()
            # Se perdeu, entra na tela de game over
            while game_over:
                tela_game_over(comprimento - 1)
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        return
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_q:
                            pygame.quit()
                            return
                        elif event.key == pygame.K_c:
                            rodando = False
                            game_over = False
                clock.tick(10)
            clock.tick(FPS)
# Iniciar o jogo
jogo()

       