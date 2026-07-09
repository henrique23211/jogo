import pygame
import sys

# Inicializa o pygame
pygame.init()

# Configurações da tela
largura, altura = 800, 400
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Boneco Pulando")

# Cores
branco = (255, 255, 255)
azul = (0, 0, 255)
preto = (0, 0, 0)

# Propriedades do boneco
x = 100
y = 300
largura_boneco = 50
altura_boneco = 50
velocidade_y = 1
gravidade = 1
pulando = False

clock = pygame.time.Clock()

# Loop principal
while True:
    clock.tick(30)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Aperta espaço para pular
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE and not pulando:
                velocidade_y = -25
                pulando = True

    # Aplica gravidade
    velocidade_y += gravidade
    y += velocidade_y

    # Detecta chão
    if y >= 300:
        y = 300
        pulando = False

    # Desenho
    tela.fill(branco)
    pygame.draw.rect(tela, azul, (x, y, largura_boneco, altura_boneco))

    # Linha do chão
    pygame.draw.line(tela, preto, (0, 350), (800, 350), 2)

    pygame.display.update()
