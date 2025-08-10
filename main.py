# -------------------------------------------------------------------
# JOGO: Monte Snake Py
# AUTOR: Guilherme Monteiro (com a assistência de IA)
# DESCRIÇÃO: Um clone do jogo slither.io com sistema de login,
#            ranking, e mecânicas de jogo personalizadas.
# -------------------------------------------------------------------

# --- 1. IMPORTAÇÕES ---
# Importação das bibliotecas necessárias para o jogo.
import pygame
import sys
import random
import math
# Importação dos ficheiros de código do próprio projeto.
from database import GestorDeDados
from ui_components import CaixaDeTexto, Botao, inicializar_fontes

# --- 2. INICIALIZAÇÃO ---
# Inicializa o Pygame antes de usar as suas funções.
pygame.init()
# Função do ficheiro ui_components.py para preparar a fonte dos textos.
inicializar_fontes()

# --- 3. CONFIGURAÇÕES GERAIS E CONSTANTES ---
# Guardar configurações em variáveis no início do código é uma boa prática.
# Facilita a alteração de valores como o tamanho da tela ou as cores.
LARGURA_TELA = 800
ALTURA_TELA = 600
FPS = 60
NOME_JOGO = "Monte Snake Py"

# Cores no formato RGB (Vermelho, Verde, Azul)
COR_FUNDO = (10, 20, 30)
COR_COBRA = (50, 205, 50)
COR_COMIDA = (255, 69, 0)
COR_TEXTO = (255, 255, 255)
COR_BARRA_FOME = (255, 255, 0)

# --- 4. CONFIGURAÇÃO DA JANELA E FONTES ---
# Cria a janela principal do jogo.
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
# Define o título que aparece na barra da janela.
pygame.display.set_caption(NOME_JOGO)
# O clock é essencial para controlar a velocidade do jogo (FPS).
clock = pygame.time.Clock()
# Cria diferentes tamanhos de fonte para usar nos textos.
fonte_titulo = pygame.font.Font(None, 74)
fonte_normal = pygame.font.Font(None, 36)
fonte_ranking = pygame.font.Font(None, 40)

# --- 5. CLASSES DO JOGO ---
# Usar classes (Programação Orientada a Objetos) é a melhor forma de organizar
# os elementos de um jogo. Cada classe é um "molde" para um objeto.

class Cobra:
    """
    Esta classe representa a cobra do jogador. Ela sabe tudo sobre si mesma:
    a sua posição, o seu tamanho, a sua velocidade, e como se mover e desenhar.
    """
    def __init__(self):
        # Define valores padrão que a cobra usará.
        self.velocidade_inicial = 3
        self.velocidade_maxima = 8
        self.incremento_velocidade = 0.2
        self.comprimento_minimo = 10
        # Chama o método resetar() para colocar a cobra no estado inicial.
        self.resetar()

    def resetar(self):
        """Este método é chamado no início de cada jogo para reiniciar a cobra."""
        self.posicao_cabeca = pygame.Vector2(LARGURA_TELA / 2, ALTURA_TELA / 2)
        self.corpo = [self.posicao_cabeca.copy()]
        self.comprimento = 15
        self.velocidade = self.velocidade_inicial
        self.raio = 10
        self.direcao = pygame.Vector2(1, 0)
        self.pontos = 0
        self.pontos_para_velocidade = 0

    def mover(self, pos_mouse):
        """Calcula a direção para o mouse e move a cabeça da cobra."""
        # A direção é um vetor que aponta da cabeça da cobra para o mouse.
        self.direcao = pos_mouse - self.posicao_cabeca
        # Normaliza o vetor (comprimento 1) para que a velocidade seja constante.
        if self.direcao.length() > 0:
            self.direcao.normalize_ip()
        # Move a cabeça na direção calculada.
        self.posicao_cabeca += self.direcao * self.velocidade
        # Adiciona a nova posição da cabeça ao corpo, criando o rasto.
        self.corpo.insert(0, self.posicao_cabeca.copy())
        # Mantém o corpo com o comprimento correto.
        if len(self.corpo) > self.comprimento:
            self.corpo.pop()

    def crescer(self):
        """Chamado quando a cobra come. Aumenta o comprimento, pontos e velocidade."""
        self.comprimento += 5
        self.pontos += 10
        self.pontos_para_velocidade += 10
        # A cada 40 pontos, a velocidade aumenta.
        if self.pontos_para_velocidade >= 40 and self.velocidade < self.velocidade_maxima:
            self.velocidade += self.incremento_velocidade
            self.pontos_para_velocidade = 0

    def encolher_de_fome(self):
        """Chamado quando a cobra fica muito tempo sem comer."""
        if self.comprimento > self.comprimento_minimo:
            self.comprimento -= 1
        if self.pontos > 0:
            self.pontos -= 1

    def desenhar(self, tela_jogo):
        """Desenha cada segmento da cobra no ecrã."""
        for i, ponto in enumerate(self.corpo):
            # A cauda fica mais fina, um efeito visual interessante.
            raio_segmento = self.raio * (1 - i / (self.comprimento + 1))
            if raio_segmento > 1:
                pygame.draw.circle(tela_jogo, COR_COBRA, (int(ponto.x), int(ponto.y)), int(raio_segmento))
        # Desenha a cabeça e os olhos.
        pygame.draw.circle(tela_jogo, COR_COBRA, (int(self.posicao_cabeca.x), int(self.posicao_cabeca.y)), self.raio)
        olho_esq_x = self.posicao_cabeca.x + self.direcao.y * self.raio * 0.5
        olho_esq_y = self.posicao_cabeca.y - self.direcao.x * self.raio * 0.5
        olho_dir_x = self.posicao_cabeca.x - self.direcao.y * self.raio * 0.5
        olho_dir_y = self.posicao_cabeca.y + self.direcao.x * self.raio * 0.5
        pygame.draw.circle(tela_jogo, (255,255,255), (int(olho_esq_x), int(olho_esq_y)), 3)
        pygame.draw.circle(tela_jogo, (255,255,255), (int(olho_dir_x), int(olho_dir_y)), 3)

    def verificar_colisao_comida(self, comida):
        """Verifica se a cabeça da cobra tocou na comida."""
        return self.posicao_cabeca.distance_to(comida.posicao) < self.raio + comida.raio

    def verificar_colisao_paredes(self):
        """Verifica se a cabeça da cobra bateu nas bordas da tela."""
        return not (self.raio <= self.posicao_cabeca.x <= LARGURA_TELA - self.raio and 
                    self.raio <= self.posicao_cabeca.y <= ALTURA_TELA - self.raio)

class Comida:
    """Esta classe representa a comida. Sabe como aparecer num lugar aleatório e como se desenhar."""
    def __init__(self):
        self.raio = 7
        self.posicao = self.gerar_nova_posicao()

    def gerar_nova_posicao(self):
        x = random.randint(self.raio, LARGURA_TELA - self.raio)
        y = random.randint(self.raio, ALTURA_TELA - self.raio)
        return pygame.Vector2(x, y)

    def desenhar(self, tela_jogo):
        pygame.draw.circle(tela_jogo, COR_COMIDA, (int(self.posicao.x), int(self.posicao.y)), self.raio)

# --- 6. CLASSE PRINCIPAL DO JOGO ---
# Esta classe é o "maestro" da aplicação. Ela gere as diferentes telas (login, jogo, ranking)
# e controla o fluxo geral do programa.

class Jogo:
    def __init__(self):
        # O jogo tem um gestor de base de dados.
        self.db_manager = GestorDeDados()
        # O "estado" diz ao jogo qual tela mostrar. Começa no login.
        self.estado_app = "TELA_LOGIN"
        self.jogador_logado_id = None
        self.jogador_logado_username = ""

        # Cria todos os elementos de interface (botões, caixas de texto) aqui.
        self.caixa_username = CaixaDeTexto(300, 250, 200, 40)
        self.caixa_senha = CaixaDeTexto(300, 300, 200, 40, is_password=True)
        self.botao_login = Botao(300, 360, 200, 40, "Login")
        self.botao_registar = Botao(300, 410, 200, 40, "Registar")
        self.elementos_login = [self.caixa_username, self.caixa_senha]
        self.mensagem_feedback = ""

        self.botao_jogar = Botao(300, 250, 200, 50, "Jogar")
        self.botao_ranking = Botao(300, 320, 200, 50, "Ranking")
        self.botao_sair = Botao(300, 390, 200, 50, "Sair (Logout)")

        self.botao_voltar_menu = Botao(300, 500, 200, 50, "Voltar ao Menu")
        self.ranking_data = []

        # Cria os objetos do jogo aqui.
        self.cobra = Cobra()
        self.comida = Comida()
        self.limite_tempo_fome = 10000
        self.ultimo_tempo_comida = 0

    # --- MÉTODOS DE GESTÃO DE TELAS ---
    # Cada tela tem o seu próprio método para lidar com eventos e para se desenhar.

    def tela_login(self, evento, pos_mouse):
        """Gere os eventos e o desenho da tela de login."""
        for caixa in self.elementos_login: caixa.lidar_com_evento(evento)
        if self.botao_login.verificar_clique(evento):
            username = self.caixa_username.texto; senha = self.caixa_senha.texto
            jogador_id = self.db_manager.verificar_login(username, senha)
            if jogador_id:
                self.jogador_logado_id = jogador_id
                self.jogador_logado_username = username
                self.estado_app = "MENU_PRINCIPAL"
            else: self.mensagem_feedback = "Utilizador ou senha incorretos."
        if self.botao_registar.verificar_clique(evento):
            username = self.caixa_username.texto; senha = self.caixa_senha.texto
            sucesso, msg = self.db_manager.registar_jogador(username, senha)
            self.mensagem_feedback = msg
        
        tela.fill(COR_FUNDO)
        self.botao_login.verificar_hover(pos_mouse); self.botao_registar.verificar_hover(pos_mouse)
        titulo = fonte_titulo.render(NOME_JOGO, True, COR_TEXTO)
        tela.blit(titulo, (LARGURA_TELA/2 - titulo.get_width()/2, 150))
        for caixa in self.elementos_login: caixa.desenhar(tela)
        self.botao_login.desenhar(tela); self.botao_registar.desenhar(tela)
        feedback = fonte_normal.render(self.mensagem_feedback, True, (255, 100, 100))
        tela.blit(feedback, (LARGURA_TELA/2 - feedback.get_width()/2, 500))

    def menu_principal(self, evento, pos_mouse):
        """Gere os eventos e o desenho do menu principal."""
        if self.botao_jogar.verificar_clique(evento):
            self.resetar_jogo()
            self.estado_app = "JOGANDO"
        if self.botao_ranking.verificar_clique(evento):
            self.ranking_data = self.db_manager.obter_ranking()
            self.estado_app = "RANKING"
        if self.botao_sair.verificar_clique(evento):
            self.jogador_logado_id = None
            self.jogador_logado_username = ""
            self.estado_app = "TELA_LOGIN"
        
        tela.fill(COR_FUNDO)
        self.botao_jogar.verificar_hover(pos_mouse)
        self.botao_ranking.verificar_hover(pos_mouse)
        self.botao_sair.verificar_hover(pos_mouse)
        titulo = fonte_titulo.render(NOME_JOGO, True, COR_TEXTO)
        bem_vindo = fonte_normal.render(f"Bem-vindo, {self.jogador_logado_username}!", True, COR_TEXTO)
        tela.blit(titulo, (LARGURA_TELA/2 - titulo.get_width()/2, 100))
        tela.blit(bem_vindo, (LARGURA_TELA/2 - bem_vindo.get_width()/2, 180))
        self.botao_jogar.desenhar(tela)
        self.botao_ranking.desenhar(tela)
        self.botao_sair.desenhar(tela)

    def tela_ranking(self, evento, pos_mouse):
        """Gere os eventos e o desenho da tela de ranking."""
        if self.botao_voltar_menu.verificar_clique(evento):
            self.estado_app = "MENU_PRINCIPAL"
        
        tela.fill(COR_FUNDO)
        self.botao_voltar_menu.verificar_hover(pos_mouse)
        titulo = fonte_titulo.render("Ranking", True, COR_TEXTO)
        tela.blit(titulo, (LARGURA_TELA/2 - titulo.get_width()/2, 50))
        
        y_pos = 150
        for i, (nome, pontos) in enumerate(self.ranking_data):
            texto_rank = fonte_ranking.render(f"{i+1}. {nome} - {pontos} pontos", True, COR_TEXTO)
            tela.blit(texto_rank, (LARGURA_TELA/2 - texto_rank.get_width()/2, y_pos))
            y_pos += 40
        
        self.botao_voltar_menu.desenhar(tela)

    def tela_jogo(self):
        """Gere toda a lógica de atualização e desenho enquanto o jogo está a decorrer."""
        pos_mouse = pygame.mouse.get_pos()
        self.cobra.mover(pygame.Vector2(pos_mouse))
        if self.cobra.verificar_colisao_comida(self.comida):
            self.cobra.crescer()
            self.comida.posicao = self.comida.gerar_nova_posicao()
            self.ultimo_tempo_comida = pygame.time.get_ticks()
        
        tempo_atual = pygame.time.get_ticks()
        if tempo_atual - self.ultimo_tempo_comida > self.limite_tempo_fome:
            self.cobra.encolher_de_fome()

        if self.cobra.verificar_colisao_paredes():
            if self.jogador_logado_id:
                self.db_manager.guardar_pontuacao(self.jogador_logado_id, self.cobra.pontos)
            self.estado_app = "GAME_OVER"
        
        tela.fill(COR_FUNDO)
        self.cobra.desenhar(tela)
        self.comida.desenhar(tela)
        self.desenhar_hud()

    def tela_game_over(self, evento):
        """Gere os eventos e o desenho da tela de Game Over."""
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
            self.estado_app = "MENU_PRINCIPAL"
        
        tela.fill(COR_FUNDO)
        self.cobra.desenhar(tela); self.comida.desenhar(tela)
        self.desenhar_hud(); self.desenhar_tela_game_over()

    def desenhar_hud(self):
        """Desenha as informações na tela durante o jogo (pontos, velocidade, etc.)."""
        texto_pontos = fonte_normal.render(f"Pontos: {self.cobra.pontos}", True, COR_TEXTO)
        texto_velocidade = fonte_normal.render(f"Velocidade: {self.cobra.velocidade:.1f}", True, COR_TEXTO)
        tela.blit(texto_pontos, (10, 10)); tela.blit(texto_velocidade, (10, 40))
        tempo_desde_comida = pygame.time.get_ticks() - self.ultimo_tempo_comida
        percentagem_fome = max(0, 1 - (tempo_desde_comida / self.limite_tempo_fome))
        largura_barra, altura_barra = 200, 15
        pygame.draw.rect(tela, (80,80,80), (LARGURA_TELA - largura_barra - 10, 10, largura_barra, altura_barra))
        pygame.draw.rect(tela, COR_BARRA_FOME, (LARGURA_TELA - largura_barra - 10, 10, largura_barra * percentagem_fome, altura_barra))

    def desenhar_tela_game_over(self):
        """Desenha a sobreposição da tela de Game Over."""
        s = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA); s.fill((0,0,0,150)); tela.blit(s, (0,0))
        texto_game_over = fonte_titulo.render("GAME OVER", True, (255, 0, 0))
        texto_pontuacao_final = fonte_normal.render(f"Pontuação Final: {self.cobra.pontos}", True, COR_TEXTO)
        texto_instrucao = fonte_normal.render("Pressione ENTER para voltar ao Menu", True, COR_TEXTO)
        tela.blit(texto_game_over, (LARGURA_TELA/2 - texto_game_over.get_width()/2, ALTURA_TELA/2 - 100))
        tela.blit(texto_pontuacao_final, (LARGURA_TELA/2 - texto_pontuacao_final.get_width()/2, ALTURA_TELA/2 - 50))
        tela.blit(texto_instrucao, (LARGURA_TELA/2 - texto_instrucao.get_width()/2, ALTURA_TELA/2 + 50))

    def resetar_jogo(self):
        """Reinicia o estado do jogo para uma nova partida."""
        self.cobra.resetar(); self.comida.posicao = self.comida.gerar_nova_posicao()
        self.ultimo_tempo_comida = pygame.time.get_ticks()

    def rodar(self):
        """O loop principal que gere o estado da aplicação e chama os métodos corretos."""
        while True:
            pos_mouse = pygame.mouse.get_pos()
            
            # O loop de eventos é o primeiro a ser processado.
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.db_manager.fechar(); pygame.quit(); sys.exit()
                
                # Envia o evento para a tela que está ativa no momento.
                if self.estado_app == "TELA_LOGIN": self.tela_login(evento, pos_mouse)
                elif self.estado_app == "MENU_PRINCIPAL": self.menu_principal(evento, pos_mouse)
                elif self.estado_app == "RANKING": self.tela_ranking(evento, pos_mouse)
                elif self.estado_app == "GAME_OVER": self.tela_game_over(evento)

            # A lógica de atualização e desenho também depende do estado atual.
            if self.estado_app == "JOGANDO": self.tela_jogo()
            
            # Atualiza o ecrã uma vez por frame, no final de tudo.
            pygame.display.update()
            # Controla a velocidade do jogo.
            clock.tick(FPS)

# --- 7. PONTO DE ENTRADA DO PROGRAMA ---
# Esta é a parte que efetivamente inicia o jogo.
if __name__ == '__main__':
    # Cria uma instância da classe principal Jogo.
    jogo = Jogo()
    # E chama o método que contém o loop infinito.
    jogo.rodar()
