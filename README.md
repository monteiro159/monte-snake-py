🐍 Monte Snake Py
(Dica: Grave um GIF curto da sua aplicação a funcionar, mostrando o login, o jogo e o ranking, e substitua o link acima!)

Sobre o projeto
Monte Snake Py é um clone single-player do popular jogo slither.io, desenvolvido inteiramente em Python com a biblioteca Pygame. Este projeto foi construído como um estudo aprofundado para aplicar e solidificar competências em desenvolvimento de jogos, programação orientada a objetos e integração com bases de dados.

Aprendizados
Desenvolvimento de Jogos com Pygame: Utilização do game loop, gestão de estados (menus, jogo, game over), renderização de gráficos e processamento de eventos do utilizador (rato e teclado).

Programação Orientada a Objetos (POO): Estrutura do código com classes para Jogo, Cobra, Comida, GestorDeDados e componentes de UI, garantindo um código limpo e modular.

Matemática de Vetores: Aplicação de pygame.Vector2 para criar o movimento fluido da cobra, calculando direção e velocidade em tempo real.

Integração com Base de Dados: Utilização de SQLite para guardar dados de jogadores e pontuações, criando um sistema persistente.

Segurança Básica: Implementação de um sistema de registo e login com hashing de senhas usando a biblioteca bcrypt.

Criação de UI do Zero: Desenvolvimento de componentes de interface reutilizáveis, como botões e caixas de texto com validação, diretamente no Pygame.

Funcionalidades e Mecânicas Únicas
Este projeto vai além de um clone básico, incorporando mecânicas personalizadas para criar uma experiência mais desafiadora e única:

Dificuldade Progressiva: A velocidade da cobra aumenta à medida que o jogador acumula pontos.

Mecânica de Fome: O jogador é incentivado a ser ativo, pois a cobra encolhe e perde pontos se ficar muito tempo sem comer.

Ranking Persistente: O jogo guarda a melhor pontuação de cada jogador, criando um ranking competitivo.

Como jogar
Use o rato para guiar a direção da sua cobra. Coma as bolinhas coloridas para crescer e aumentar a sua pontuação. Tenha cuidado para não bater nas paredes da arena!

Como Executar o Projeto Localmente
Para rodar este projeto na sua máquina, siga os passos abaixo:

Clone o repositório:

git clone [URL_DO_SEU_REPOSITORIO_NO_GITHUB]

Navegue até a pasta do projeto:

cd nome-da-pasta-do-projeto

Crie e ative o ambiente virtual e instale as dependências:

# Crie o ambiente
python -m venv .venv
# Ative o ambiente (Windows)
.\.venv\Scripts\Activate.ps1
# Instale as bibliotecas
pip install pygame bcrypt

Execute a aplicação:

python main.py
