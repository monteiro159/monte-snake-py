import sqlite3
import bcrypt
from datetime import datetime

class GestorDeDados:
    """
    Classe responsável por todas as operações da base de dados do jogo.
    """
    def __init__(self, db_name='vetor_cobra.db'):
        """Inicializa e cria as tabelas se não existirem."""
        self.conexao = sqlite3.connect(db_name)
        self.cursor = self.conexao.cursor()
        self.criar_tabelas()

    def criar_tabelas(self):
        """Cria as tabelas 'jogadores' e 'pontuacoes'."""
        # Tabela para guardar as informações dos jogadores
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS jogadores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                senha_hash TEXT NOT NULL
            )
        """)
        # Tabela para guardar as pontuações, com uma referência ao jogador
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS pontuacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                jogador_id INTEGER NOT NULL,
                pontos INTEGER NOT NULL,
                data TEXT NOT NULL,
                FOREIGN KEY (jogador_id) REFERENCES jogadores (id)
            )
        """)
        self.conexao.commit()

    def registar_jogador(self, username, senha):
        """Regista um novo jogador na base de dados com senha hasheada."""
        if len(username) < 3 or len(senha) < 4:
            return False, "Utilizador e senha devem ter pelo menos 3 e 4 caracteres."
        
        try:
            senha_bytes = senha.encode('utf-8')
            senha_hash = bcrypt.hashpw(senha_bytes, bcrypt.gensalt())
            self.cursor.execute(
                "INSERT INTO jogadores (username, senha_hash) VALUES (?, ?)",
                (username, senha_hash.decode('utf-8'))
            )
            self.conexao.commit()
            return True, "Jogador registado com sucesso!"
        except sqlite3.IntegrityError:
            return False, "Este nome de utilizador já existe."

    def verificar_login(self, username, senha):
        """Verifica as credenciais de um jogador e retorna o seu ID se forem válidas."""
        self.cursor.execute("SELECT id, senha_hash FROM jogadores WHERE username = ?", (username,))
        resultado = self.cursor.fetchone() # fetchone() retorna uma única linha ou None
        
        if resultado:
            jogador_id, senha_hash_armazenada = resultado
            senha_hash_armazenada_bytes = senha_hash_armazenada.encode('utf-8')
            senha_fornecida_bytes = senha.encode('utf-8')
            
            if bcrypt.checkpw(senha_fornecida_bytes, senha_hash_armazenada_bytes):
                return jogador_id # Login bem-sucedido, retorna o ID do jogador
        
        return None # Login falhou

    def guardar_pontuacao(self, jogador_id, pontos):
        """Guarda uma nova pontuação para um jogador específico."""
        data_atual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute(
            "INSERT INTO pontuacoes (jogador_id, pontos, data) VALUES (?, ?, ?)",
            (jogador_id, pontos, data_atual)
        )
        self.conexao.commit()

    def obter_ranking(self, limite=10):
        """
        Obtém a MELHOR pontuação de cada jogador para o ranking.
        """
        # Esta nova consulta usa GROUP BY para agrupar todas as pontuações por jogador
        # e MAX(p.pontos) para selecionar apenas a maior pontuação de cada grupo.
        self.cursor.execute("""
            SELECT j.username, MAX(p.pontos) as max_pontos
            FROM pontuacoes p
            JOIN jogadores j ON p.jogador_id = j.id
            GROUP BY j.username
            ORDER BY max_pontos DESC
            LIMIT ?
        """, (limite,))
        return self.cursor.fetchall()

    def fechar(self):
        """Fecha a conexão com a base de dados."""
        self.conexao.close()
