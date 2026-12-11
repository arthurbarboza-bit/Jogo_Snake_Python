import pygame
import random

# Inicializa o Pygame
pygame.init()

# --- Constantes de Configuração ---
TAMANHO_BLOCO = 20
GRID_LARGURA = 30  # 600 pixels / 20 = 30 blocos
GRID_ALTURA = 20   # 400 pixels / 20 = 20 blocos

VELOCIDADE_INICIAL = 10
# Largura e altura em pixels
LARGURA_TELA = GRID_LARGURA * TAMANHO_BLOCO
ALTURA_TELA = GRID_ALTURA * TAMANHO_BLOCO

# Cores (RGB)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)

# Cria a tela e o relógio
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption('SENAI Snake')
relogio = pygame.time.Clock()

# Fonte para pontuação
fonte = pygame.font.SysFont("bahnschrift", 25)


# --- Classes do Jogo ---

class Comida:
    def __init__(self):
        # A posição é na GRADE (ex: 5, 10), não em pixels
        self.x = random.randrange(0, GRID_LARGURA)
        self.y = random.randrange(0, GRID_ALTURA)
        self.cor = VERMELHO

    def desenhar(self, tela):
        # Na hora de desenhar, multiplicamos pelo TAMANHO_BLOCO
        pygame.draw.rect(tela, self.cor, [self.x * TAMANHO_BLOCO, 
                                         self.y * TAMANHO_BLOCO, 
                                         TAMANHO_BLOCO, 
                                         TAMANHO_BLOCO])

    def gerar_nova_posicao(self):
        # Gera uma nova posição aleatória na GRADE
        self.x = random.randrange(0, GRID_LARGURA)
        self.y = random.randrange(0, GRID_ALTURA)


class Cobra:
    def __init__(self):
        self.cor = VERDE
        # A cobra começa parada no centro da GRADE
        x_inicial = GRID_LARGURA // 2
        y_inicial = GRID_ALTURA // 2
        # O corpo é uma lista de coordenadas [x, y]
        self.corpo = [ [x_inicial, y_inicial] ]
        # Direção (x, y) - (0, 0) é parada
        self.direcao = (0, 0)

    def desenhar(self, tela):
        # Desenha cada bloco do corpo
        for bloco in self.corpo:
            pygame.draw.rect(tela, self.cor, [bloco[0] * TAMANHO_BLOCO, 
                                              bloco[1] * TAMANHO_BLOCO, 
                                              TAMANHO_BLOCO, 
                                              TAMANHO_BLOCO])

                                               # --- NOVO ---
    def checar_colisao(self):
        cabeca = self.corpo[0]

        # 1. Checar colisão com as paredes (usando a GRADE)
        if (cabeca[0] >= GRID_LARGURA or cabeca[0] < 0 or 
            cabeca[1] >= GRID_ALTURA or cabeca[1] < 0):
            return True # Bateu na parede

        # 2. Checar colisão com o próprio corpo
        # (Verifica se a cabeça está em qualquer lugar do corpo, *exceto* a cabeça)
        for bloco in self.corpo[1:]:
            if cabeca[0] == bloco[0] and cabeca[1] == bloco[1]:
                return True # Bateu no corpo

       # --- NOVO ---
    def mudar_direcao(self, tecla):
        # Pega a direção atual
        (dx, dy) = self.direcao

        # Impede a cobra de inverter a direção
        if tecla == pygame.K_UP and dy == 0:
            self.direcao = (0, -1) # (x=0, y=-1)
        elif tecla == pygame.K_DOWN and dy == 0:
            self.direcao = (0, 1)  # (x=0, y=1)
        elif tecla == pygame.K_LEFT and dx == 0:
            self.direcao = (-1, 0) # (x=-1, y=0)
        elif tecla == pygame.K_RIGHT and dx == 0:
            self.direcao = (1, 0)  # (x=1, y=0)



    def mover(self, crescer=False):
        # Se a cobra está parada, não faz nada
        if self.direcao == (0, 0):
            return

        # 1. Pega a cabeça atual (e faz uma cópia)
        cabeca_atual = self.corpo[0].copy()

        # 2. Calcula a nova posição da cabeça
        (dx, dy) = self.direcao
        nova_cabeca = [cabeca_atual[0] + dx, cabeca_atual[1] + dy]

        # 3. Adiciona a nova cabeça no início da lista
        self.corpo.insert(0, nova_cabeca)

        # 4. Remove o rabo
        if not crescer:
            self.corpo.pop()
        


def exibir_pontuacao(pontos):
    """Função para renderizar e exibir a pontuação na tela."""
    valor = fonte.render("Pontuação: " + str(pontos), True, BRANCO)
    tela.blit(valor, [10, 10])


def mensagem(msg, cor):
    """Função para exibir mensagens centralizadas na tela."""
    texto_surface = fonte.render(msg, True, cor)
    # Centraliza a mensagem na tela
    texto_rect = texto_surface.get_rect(center=(LARGURA_TELA / 2, ALTURA_TELA / 2))
    tela.blit(texto_surface, texto_rect)

def loop_jogo():
    game_over = False
    game_close = False
    comida = Comida()
    cobra = Cobra()


    pontos = 30 == 0

    
    velocidade_atual = VELOCIDADE_INICIAL # Define a velocidade no início

    # Loop principal do jogo
    while not game_over:


        # --- (Aqui vai o loop de Game Over) ---
         # --- NOVO: Loop de Game Over ---
        while game_close == True:
            tela.fill(PRETO)
            mensagem("Pressione C para jogar de novo ou ESC para sair.", VERMELHO)
            exibir_pontuacao(pontos)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        game_over = True  # Sai do loop principal
                        game_close = False # Sai do loop de game over
                    if event.key == pygame.K_c:
                        loop_jogo() # Reinicia o jogo (chama a função de novo)

      
        # --- 1. Eventos ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
    
            if event.type == pygame.KEYDOWN:
                cobra.mudar_direcao(event.key)


        # --- 2. Lógica do Jogo ---
         # --- MODIFICADO ---
        # Pega a posição da cabeça da cobra
        cabeca = cobra.corpo[0]

        if cabeca[0] == comida.x and cabeca[1] == comida.y:
            # 1. Gera nova comida
            comida.gerar_nova_posicao()
            # 2. Aumenta os pontos
            pontos += 10
            # 3. Move a cobra E avisa que ela cresceu
            cobra.mover(crescer=True)
        else:
            # Apenas move a cobra
            cobra.mover(crescer=False)

              # --- NOVO ---
        if cobra.checar_colisao():
            game_close = True


    
        # --- 3. Desenho ---
        tela.fill(PRETO)
        comida.desenhar(tela)
        cobra.desenhar(tela)

        # --- NOVO ---
        exibir_pontuacao(pontos)

        pygame.display.update()
        # ...


        # --- (Aqui vamos desenhar os objetos) ---

        pygame.display.update()

        # Controla o FPS
        relogio.tick(velocidade_atual) # Começa com velocidade 10

    # Fim do jogo
    pygame.quit()
    quit()

# Inicia o jogo
loop_jogo()