"""ABA "ATRIBUTOS": pontos disponíveis e uma coluna por atributo."""

import tkinter as tk
from tkinter import ttk

from constantes import ATRIBUTO_BASE, COR_DESTAQUE, COR_FUNDO, COR_TEXTO, LISTA_ATRIBUTOS


class AbaAtributosMixin:

    def _montar_aba_atributos(self, parent):
        # Topo: pontos disponíveis para gastar
        topo = ttk.Frame(parent)
        topo.pack(fill="x", pady=(0, 10))
        ttk.Label(topo, text="Pontos disponíveis:", font=("TkDefaultFont", 13)).pack(side="left")
        self.label_pontos_disponiveis = tk.Label(
            topo, textvariable=self.var_pontos_disponiveis, bg=COR_FUNDO, fg=COR_DESTAQUE,
            font=("Arial", 20, "bold"), padx=10,
        )
        self.label_pontos_disponiveis.pack(side="left")

        # Uma coluna por atributo, de cima para baixo:
        #   nome / valor / modificador / botões [−] [+]
        bloco_atributos = ttk.LabelFrame(parent, text="Atributos", padding=10)
        bloco_atributos.pack(fill="x")

        for coluna, atributo in enumerate(LISTA_ATRIBUTOS):
            bloco_atributos.grid_columnconfigure(coluna, weight=1)

            # Linha 0: nome do atributo
            ttk.Label(bloco_atributos, text=atributo).grid(row=0, column=coluna, padx=8)

            # Linha 1: valor do atributo (número grande)
            label_valor = tk.Label(
                bloco_atributos, text=str(ATRIBUTO_BASE), bg=COR_FUNDO, fg=COR_TEXTO,
                font=("Arial", 22, "bold"),
            )
            label_valor.grid(row=1, column=coluna, padx=8, pady=(4, 0))
            self.labels_valor_atributo[atributo] = label_valor

            # Linha 2: modificador (+0, +1, ...)
            label_modificador = ttk.Label(bloco_atributos, text="+0", font=("TkDefaultFont", 11))
            label_modificador.grid(row=2, column=coluna)
            self.labels_modificador_atributo[atributo] = label_modificador

            # Linha 3: botões − e +
            # "a=atributo" guarda o atributo certo de cada botão dentro do lambda
            linha_de_botoes = ttk.Frame(bloco_atributos)
            linha_de_botoes.grid(row=3, column=coluna, pady=6)
            ttk.Button(
                linha_de_botoes, text="−", width=3,
                command=lambda a=atributo: self._mudar_atributo(a, -1),
            ).pack(side="left", padx=2)
            ttk.Button(
                linha_de_botoes, text="+", width=3,
                command=lambda a=atributo: self._mudar_atributo(a, +1),
            ).pack(side="left", padx=2)
