import pygame

# --- Cores e Fontes (pode ajustar) ---
COR_CAIXA_INATIVA = pygame.Color('lightskyblue3')
COR_CAIXA_ATIVA = pygame.Color('dodgerblue2')
COR_TEXTO = (255, 255, 255)
FONTE = None # Será inicializada no main

def inicializar_fontes():
    """Inicializa a fonte global para os componentes."""
    global FONTE
    FONTE = pygame.font.Font(None, 32)

# --- Classe Caixa de Texto ---
class CaixaDeTexto:
    def __init__(self, x, y, w, h, texto='', is_password=False):
        self.rect = pygame.Rect(x, y, w, h)
        self.cor = COR_CAIXA_INATIVA
        self.texto = texto
        self.superficie_texto = FONTE.render(texto, True, COR_TEXTO)
        self.ativa = False
        self.is_password = is_password # NOVO: para esconder a senha

    def lidar_com_evento(self, evento):
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(evento.pos):
                self.ativa = not self.ativa
            else:
                self.ativa = False
            self.cor = COR_CAIXA_ATIVA if self.ativa else COR_CAIXA_INATIVA
        
        if evento.type == pygame.KEYDOWN:
            if self.ativa:
                if evento.key == pygame.K_RETURN:
                    return "enter" # Retorna um sinal de que Enter foi pressionado
                elif evento.key == pygame.K_BACKSPACE:
                    self.texto = self.texto[:-1]
                else:
                    self.texto += evento.unicode
                
    def atualizar_texto(self):
        """Atualiza a superfície de texto a ser desenhada."""
        # NOVO: Se for uma senha, mostra asteriscos.
        texto_a_mostrar = self.texto
        if self.is_password:
            texto_a_mostrar = '*' * len(self.texto)
        self.superficie_texto = FONTE.render(texto_a_mostrar, True, COR_TEXTO)

    def desenhar(self, tela):
        self.atualizar_texto() # Atualiza o texto antes de desenhar
        tela.blit(self.superficie_texto, (self.rect.x + 5, self.rect.y + 5))
        pygame.draw.rect(tela, self.cor, self.rect, 2)

# --- Classe Botão ---
class Botao:
    def __init__(self, x, y, w, h, texto, cor_fundo=(100, 100, 100), cor_hover=(150, 150, 150)):
        self.rect = pygame.Rect(x, y, w, h)
        self.texto = texto
        self.cor_fundo = cor_fundo
        self.cor_hover = cor_hover
        self.cor_atual = cor_fundo
        self.superficie_texto = FONTE.render(texto, True, COR_TEXTO)
        self.texto_rect = self.superficie_texto.get_rect(center=self.rect.center)

    def verificar_hover(self, pos_rato):
        if self.rect.collidepoint(pos_rato):
            self.cor_atual = self.cor_hover
        else:
            self.cor_atual = self.cor_fundo

    def verificar_clique(self, evento):
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(evento.pos):
                return True
        return False

    def desenhar(self, tela):
        pygame.draw.rect(tela, self.cor_atual, self.rect)
        tela.blit(self.superficie_texto, self.texto_rect)
