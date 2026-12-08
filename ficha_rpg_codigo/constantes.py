"""
CONSTANTES da ficha de RPG.
Para mudar uma classe, um idioma ou uma cor, é só editar aqui.
"""

# --- Abas e campos ----------------------------------------------------------
NOMES_DAS_ABAS = ["Personagem", "Classe", "Atributos"]
CAMPOS_BASICOS = ["Nome", "Espécie", "Classe", "Alinhamento"]
CAMPOS_APARENCIA = ["Idade", "Altura", "Peso", "Olhos", "Pele", "Cabelo"]

# --- Listas de opções dos campos --------------------------------------------
LISTA_ESPECIES = ["Humano", "Elfo", "Anão", "Orc", "Goblin", "Gigante"]

LISTA_CLASSES = [
    "Cavaleiro", "Mago", "Feiticeiro", "Bruxo", "Bárbaro", "Samurai",
    "Shinobi", "Monge", "Ladino", "Clérigo", "Druída", "Bardo",
]

LISTA_IDIOMAS = ["Básico", "Élfico", "Khazurim", "Orc", "Gruktar", "Ignárico", "Verdês", "Kintsuri"]

LISTA_OLHOS = ["Castanhos-CLaros", "Castanhos-Escuros", "Pretos", "Azuis", "Verdes", "Cinzas", "Dourados", "Vermelhos", "Violetas"]

LISTA_PELE = ["Clara", "Morena", "Negra", "Azulada", "Acinzentada", "Esverdeada", "Avermelhada"]

LISTA_CABELO = ["Preto", "Castanho", "Loiro", "Ruivo", "Branco", "Rosa", "Azul", "Verde", "Careca"]

LISTA_ALINHAMENTOS = [
    "Leal e Bom", "Neutro e Bom", "Caotico e Bom",
    "Leal e Neutro", "Neutro", "Caotico e Neutro",
    "Leal e Mal", "Neutro e Mal", "Caotico e Mal",
]

LISTA_PESO = ["Abaixo do Peso", "Peso Normal", "Acima do Peso"]

LISTA_ATRIBUTOS = ["Vitalidade", "Vigor", "Força", "Inteligência", "Agilidade", "Fé", "Percepção", "Carisma"]

# Campos que o jogador ESCOLHE numa lista (em vez de digitar).
# Chave = nome do campo, valor = lista de opções dele.
OPCOES_POR_CAMPO = {
    "Espécie": LISTA_ESPECIES,
    "Classe": LISTA_CLASSES,
    "Peso": LISTA_PESO,
    "Olhos": LISTA_OLHOS,
    "Pele": LISTA_PELE,
    "Cabelo": LISTA_CABELO,
    "Alinhamento": LISTA_ALINHAMENTOS,
}

# --- Regras do jogo ---------------------------------------------------------
NIVEL_INICIAL = 1       # o personagem sempre fica no nível 1
MAX_IDIOMAS = 2         # quantidade máxima de idiomas que o personagem pode ter
MIN_IDIOMAS = 1         # quantidade mínima de idiomas para poder salvar (0 = não exige idioma)

ATRIBUTO_BASE = 8       # valor inicial (e mínimo) de cada atributo
ATRIBUTO_MAX = 20       # valor máximo de cada atributo
PONTOS_TOTAIS = 20      # pontos que o jogador pode gastar nos atributos

# --- Arquivos ---------------------------------------------------------------
EXTENSAO_FICHA = ".pdf"
TIPOS_DE_ARQUIVO = [("Ficha de RPG (PDF)", "*.pdf"), ("Todos os arquivos", "*.*")]
MARCA_DOS_DADOS = "FORJA_DE_HEROIS:"   # prefixo que identifica os dados escondidos no PDF
MENSAGEM_SEM_BIBLIOTECAS = "Para usar PDF, instale as bibliotecas no terminal:\n\npip install reportlab pypdf"

# --- Cores da tela ----------------------------------------------------------
COR_FUNDO = "black"
COR_TEXTO = "white"
COR_DESTAQUE = "Orange"   # campos de texto, aba selecionada, botão ativo
COR_HOVER = "#333333"     # cor ao passar o mouse
COR_BORDA = "#696969"     # linhas e bordas
COR_LISTA = "#222222"     # fundo das listas (idiomas e opções do Combobox)
COR_PDF_DESTAQUE = "#FF8C00"
