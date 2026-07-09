import pygame
import random

# ==========================
# Inicialização
# ==========================

pygame.init()
pygame.mixer.init() # Inicializa o módulo de som

# Tela
LARGURA = 600
ALTURA = 400

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Game Completo")

clock = pygame.time.Clock()

TAMANHO = 20
QTD_MACAS = 3 

# Cores
PRETO = (0, 0, 0)
VERDE = (0, 200, 0)
VERDE_CLARO = (80, 230, 80)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)
CINZA = (40, 40, 40)
AZUL = (30, 144, 255)
ROXO = (75, 0, 130)

# Fontes
titulo = pygame.font.SysFont("Arial", 50, True)
fonte = pygame.font.SysFont("Arial", 25)
fonte_pequena = pygame.font.SysFont("Arial", 20)

# ==========================
# Sons e Música
# ==========================

# Música do Menu
try:
    menu_music = pygame.mixer.Sound("C:\\Users\\Tec Info Noite\\Documents\\Samuel H\\python\\Joh\\01. Main Theme.mp3")
    menu_music.set_volume(0.3)
except FileNotFoundError:
    menu_music = None
    print("Aviso: Arquivo de música do menu não encontrado.")

# Música de Fundo do Jogo
try:
    fundo_music = pygame.mixer.Sound("C:\\Users\\Tec Info Noite\\Documents\\Samuel H\\python\\Joh\\01. Main Theme.mp3")
    fundo_music.set_volume(0.3)
except FileNotFoundError:
    fundo_music = None
    print("Aviso: Arquivo de música de fundo não encontrado.")

# Efeito sonoro da comida
try:
    som_comer = pygame.mixer.Sound("C:\\Users\\Tec Info Noite\\Documents\\Samuel H\\python\\Joh\\mario_coin_sound.mp3") 
except FileNotFoundError:
    som_comer = None
    print("Aviso: Arquivo de som 'mario_coin_sound.mp3' não encontrado.")

# Som de Game Over
try:
    som_game_over = pygame.mixer.Sound("C:\\Users\\Tec Info Noite\\Documents\\Samuel H\\python\\Joh\\gameover.mp3")
except FileNotFoundError:
    som_game_over = None
    print("Aviso: Arquivo de som 'gameover.mp3' não encontrado.")


# ==========================
# Desenhar cobra
# ==========================

def desenhar_cobra(cobra):
    # Corpo
    for bloco in cobra[:-1]:
        pygame.draw.rect(TELA, VERDE, (bloco[0], bloco[1], TAMANHO, TAMANHO))
        pygame.draw.rect(TELA, PRETO, (bloco[0], bloco[1], TAMANHO, TAMANHO), 1)

    # Cabeça
    x, y = cobra[-1]
    pygame.draw.rect(TELA, VERDE_CLARO, (x, y, TAMANHO, TAMANHO))
    pygame.draw.rect(TELA, PRETO, (x, y, TAMANHO, TAMANHO), 1)

    # Olhos
    pygame.draw.circle(TELA, BRANCO, (x + 6, y + 6), 3)
    pygame.draw.circle(TELA, BRANCO, (x + 14, y + 6), 3)

    # Pupilas
    pygame.draw.circle(TELA, PRETO, (x + 6, y + 6), 1)
    pygame.draw.circle(TELA, PRETO, (x + 14, y + 6), 1)

    # Língua
    pygame.draw.line(TELA, VERMELHO, (x + TAMANHO, y + 10), (x + TAMANHO + 8, y + 10), 2)


# ==========================
# Pontos e Velocidade
# ==========================

def mostrar_status(pontos, velocidade_atual):
    texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    texto_vel = fonte_pequena.render(f"Velocidade: {velocidade_atual}", True, BRANCO)

    TELA.blit(texto_pontos, (10, 10))
    TELA.blit(texto_vel, (LARGURA - 140, 10))


# ==========================
# Criar comida
# ==========================

def gerar_comida(cobra, outras_comidas):
    while True:
        x = random.randrange(0, LARGURA, TAMANHO)
        y = random.randrange(0, ALTURA, TAMANHO)

        # Garante que não vai aparecer na cobra e nem em cima de outra maçã
        if [x, y] not in cobra and [x, y] not in outras_comidas:
            return [x, y]


# ==========================
# Tela inicial
# ==========================

def tela_inicial():
    if menu_music:
        menu_music.play(-1) # -1 faz a música tocar em loop infinito

    while True:
        TELA.fill(AZUL)

        t1 = titulo.render("SNAKE GAME", True, BRANCO)
        t2 = fonte.render("ENTER - Jogar", True, BRANCO)
        t3 = fonte.render("ESC - Sair", True, BRANCO)

        TELA.blit(t1, (140, 90))
        TELA.blit(t2, (220, 200))
        TELA.blit(t3, (240, 240))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if menu_music:
                        menu_music.stop()
                    return

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()


# ==========================
# Tela de Seleção de Nível
# ==========================

def tela_selecao_nivel():
    while True:
        TELA.fill(ROXO)

        t1 = titulo.render("SELECIONE O NÍVEL", True, BRANCO)
        t2 = fonte.render("1 - FÁCIL (Velocidade constante)", True, BRANCO)
        t3 = fonte.render("2 - NORMAL (Mais rápido)", True, BRANCO)
        t4 = fonte.render("3 - DIFÍCIL (Acelera a cada fruta!)", True, VERMELHO)

        TELA.blit(t1, (60, 70))
        TELA.blit(t2, (120, 180))
        TELA.blit(t3, (120, 220))
        TELA.blit(t4, (120, 260))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_1, pygame.K_KP1]:
                    return "facil"
                if event.key in [pygame.K_2, pygame.K_KP2]:
                    return "normal"
                if event.key in [pygame.K_3, pygame.K_KP3]:
                    return "dificil"
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()


# ==========================
# Game Over
# ==========================

def tela_game_over(pontos):
    if fundo_music:
        fundo_music.stop()
        
    if som_game_over:
        som_game_over.play()

    while True:
        TELA.fill(PRETO)

        t1 = titulo.render("GAME OVER", True, VERMELHO)
        t2 = fonte.render(f"Pontos: {pontos}", True, BRANCO)
        t3 = fonte_pequena.render("ENTER - Jogar novamente", True, BRANCO)
        t4 = fonte_pequena.render("ESC - Sair", True, BRANCO)

        TELA.blit(t1, (135, 80))
        TELA.blit(t2, (230, 170))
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

def jogo(nivel):
    x = LARGURA // 2
    y = ALTURA // 2

    dx = TAMANHO
    dy = 0

    cobra = [[x, y]]
    comprimento = 1

    # Inicia a música de fundo durante a partida
    if fundo_music:
        fundo_music.play(-1)

    # Configuração inicial de velocidade baseada no nível escolhido
    if nivel == "facil":
        fps_atual = 12
    elif nivel == "normal":
        fps_atual = 18
    else:  # dificil
        fps_atual = 15

    # Lista para armazenar as coordenadas de múltiplas maçãs
    comidas = []
    for _ in range(QTD_MACAS):
        nova_comida = gerar_comida(cobra, comidas)
        comidas.append(nova_comida)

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
        for comida in comidas:
            if x == comida[0] and y == comida[1]:
                comprimento += 1
                
                # Lógica do modo difícil: aumenta a velocidade a cada fruta ganha
                if nivel == "dificil":
                    fps_atual += 1

                # Toca o som de mordida
                if som_comer:
                    som_comer.play()

                comidas.remove(comida) 
                comidas.append(gerar_comida(cobra, comidas)) 
                break 

        # Desenho
        TELA.fill(CINZA)

        # Desenha todas as maçãs da lista
        for comida in comidas:
            pygame.draw.rect(
                TELA,
                VERMELHO,
                (comida[0], comida[1], TAMANHO, TAMANHO)
            )

        desenhar_cobra(cobra)
        mostrar_status(comprimento - 1, fps_atual)

        pygame.display.update()
        clock.tick(fps_atual)

    return comprimento - 1


# ==========================
# Programa principal
# ==========================

while True:
    tela_inicial()
    
    nivel_escolhido = tela_selecao_nivel()
    
    pontos = jogo(nivel_escolhido)
    
    tela_game_over(pontos)