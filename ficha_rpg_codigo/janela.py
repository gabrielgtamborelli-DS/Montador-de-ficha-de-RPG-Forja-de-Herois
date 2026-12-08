"""A JANELA DO PROGRAMA: junta todas as partes e cria as variáveis da ficha."""

import tkinter as tk

from constantes import (
    ATRIBUTO_BASE, CAMPOS_APARENCIA, CAMPOS_BASICOS, COR_FUNDO, LISTA_ATRIBUTOS,
    NIVEL_INICIAL, NOMES_DAS_ABAS, PONTOS_TOTAIS,
)
from visual import VisualMixin
from aba_personagem import AbaPersonagemMixin
from aba_classe import AbaClasseMixin
from aba_atributos import AbaAtributosMixin
from logica_atributos import LogicaAtributosMixin
from logica_idiomas import LogicaIdiomasMixin
from arquivos import ArquivosMixin


class FichaRPG(
    VisualMixin, AbaPersonagemMixin, AbaClasseMixin, AbaAtributosMixin,
    LogicaAtributosMixin, LogicaIdiomasMixin, ArquivosMixin, tk.Tk,
):

    def __init__(self):
        super().__init__()

        self.title("Forja de Hérois")
        self.configure(bg=COR_FUNDO)
        self._centralizar_janela(largura=900, altura=560)
        self.minsize(820, 480)

        self._criar_variaveis()
        self.aba_atual = NOMES_DAS_ABAS[0]  # aba que está aparecendo

        # Monta o visual, na ordem: estilo -> barra -> páginas -> mostra a 1ª aba
        self._configurar_estilo()
        self._criar_barra_superior()
        self._criar_paginas()
        self._mostrar_aba(self.aba_atual)
        self._atualizar_tela_atributos()

    def _criar_variaveis(self):
        """Cria todas as variáveis que guardam os dados da ficha."""
        # Dados básicos: um StringVar para cada campo (Nome, Espécie, Classe, Alinhamento)
        self.var_nome_jogador = tk.StringVar()
        self.var_dados_basicos = {campo: tk.StringVar() for campo in CAMPOS_BASICOS}
        self.var_dados_aparencia = {campo: tk.StringVar() for campo in CAMPOS_APARENCIA}
        self.var_nivel = tk.IntVar(value=NIVEL_INICIAL)

        # Atributos: um IntVar para cada atributo (começam no valor base)
        self.var_atributos = {atributo: tk.IntVar(value=ATRIBUTO_BASE) for atributo in LISTA_ATRIBUTOS}
        self.var_pontos_disponiveis = tk.IntVar(value=PONTOS_TOTAIS)

        # Textos que aparecem na tela de cada atributo (preenchidos na aba Atributos)
        self.labels_valor_atributo = {}        # atributo -> label com o número
        self.labels_modificador_atributo = {}  # atributo -> label com o "+0", "+3"...

        # Idiomas
        self.var_idioma_selecionado = tk.StringVar()  # o que está escolhido no Combobox
        self.idiomas_conhecidos = []                  # idiomas já adicionados ao personagem
