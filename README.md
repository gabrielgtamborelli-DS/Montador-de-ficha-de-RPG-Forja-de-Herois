# Montador-de-ficha-de-RPG-Forja-de-Heróis
Programa de **ficha de personagem de RPG** feito em Python com tkinter como projeto final de termo no Senai. Você cria o personagem escolhendo espécie, classe e alinhamento, distribui pontos entre os atributos e salva tudo em um **PDF** que também pode ser aberto de volta no programa.

## Baixar o programa (Windows)

Não precisa instalar Python.

1. Abra a aba [Releases](../../releases) deste repositório.
2. Baixe o arquivo **FichaRPG.exe**.
3. Dê dois cliques para abrir.

> Como o programa não é assinado digitalmente, o Windows pode mostrar o aviso "O Windows protegeu seu PC". Clique em **Mais informações** e depois em **Executar assim mesmo**.

## O que o programa faz

- **Três abas:** Personagem, Classe e Atributos.
- **Dados do personagem:** nome do personagem e do jogador, espécie, classe e alinhamento, escolhidos em listas.
- **Aparência:** idade, altura, peso, olhos, pele e cabelo.
- **Idiomas:** o personagem pode ter no máximo 2.
- **Atributos com pontos para gastar:** são 8 atributos (Vitalidade, Vigor, Força, Inteligência, Agilidade, Fé, Percepção e Carisma). Todos começam em 8, podem chegar a 20 e você tem 20 pontos para distribuir.
- **Salvar e abrir em PDF:** o menu **Arquivo** tem as opções Nova ficha, Abrir e Salvar. A ficha só pode ser salva com os campos preenchidos.
- **Tela de abertura** com a logo, e visual preto com detalhes em laranja.
- O personagem sempre começa no **nível 1**.

## Opções disponíveis

| Campo | Opções |
|---|---|
| Espécie | Humano, Elfo, Anão, Orc, Goblin, Gigante |
| Classe | Cavaleiro, Mago, Feiticeiro, Bruxo, Bárbaro, Samurai, Shinobi, Monge, Ladino, Clérigo, Druída, Bardo |
| Alinhamento | Leal, Neutro ou Caótico combinado com Bom, Neutro ou Mal (9 combinações) |
| Idiomas | Básico, Élfico, Khazurim, Orc, Gruktar, Ignárico, Verdês, Kintsuri |

## Rodar pelo código

Requer Python 3 com tkinter (já vem na instalação padrão do Python no Windows).

```bash
pip install -r requirements.txt
python main.py
```

## Gerar o .exe

```bash
pip install pyinstaller
pyinstaller FichaRPG.spec
```

O executável é criado em `dist/FichaRPG.exe`.

## Estrutura do projeto

| Arquivo | Função |
|---|---|
| `main.py` | Ponto de entrada: abre a tela de abertura e a ficha |
| `janela.py` | Janela principal e abas |
| `visual.py` | Aparência da interface (cores, menu, abas) |
| `aba_personagem.py` | Aba Personagem (nomes, aparência, idiomas) |
| `aba_classe.py` | Aba Classe |
| `aba_atributos.py` | Aba Atributos |
| `logica_atributos.py` | Regras dos pontos de atributo |
| `logica_idiomas.py` | Regras da escolha de idiomas |
| `arquivos.py` | Nova ficha, abrir e salvar |
| `pdf_ficha.py` | Geração e leitura do PDF |
| `splash.py` | Tela de abertura com a logo |
| `constantes.py` | Listas de opções, regras e cores (edite aqui para personalizar) |
| `funcoes.py` | Funções auxiliares |

## Personalizando

Quase tudo se muda em `constantes.py`: para adicionar uma classe, um idioma ou trocar uma cor, basta editar a lista ou o valor correspondente.
