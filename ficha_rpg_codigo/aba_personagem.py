"""ABA "PERSONAGEM": nomes, idade, altura, aparência e idiomas."""

import tkinter as tk
from tkinter import ttk

from constantes import (
    CAMPOS_APARENCIA, COR_DESTAQUE, COR_LISTA, COR_TEXTO, LISTA_IDIOMAS, OPCOES_POR_CAMPO,
)


class AbaPersonagemMixin:

    def _montar_aba_personagem(self, parent):
        titulo = self._criar_rotulo(parent, "SUA FICHA", tamanho_fonte=32)

        grade = tk.Frame(parent, bg="black")

        rotulo_nome_personagem = self._criar_rotulo(grade, "Nome do Personagem: ", 16)
        entrada_nome_personagem = self._criar_entrada(grade, self.var_dados_basicos["Nome"])
        rotulo_nome_jogador = self._criar_rotulo(grade, "Nome do Jogador: ", 16)
        entrada_nome_jogador = self._criar_entrada(grade, self.var_nome_jogador)

        rotulo_idade = self._criar_rotulo(grade, "Idade: ", 16)
        entrada_idade = self._criar_entrada(grade, self.var_dados_aparencia["Idade"])
        rotulo_altura = self._criar_rotulo(grade, "Altura (em cm): ", 16)
        entrada_altura = self._criar_entrada(grade, self.var_dados_aparencia["Altura"])

        titulo.pack(pady=10)
        grade.pack(pady=10)

        # Linha 0: nomes | Linha 1: idade e altura
        # Colunas: 0 = rótulo, 1 = campo, 2 = rótulo, 3 = campo
        # Rótulos à direita (sticky="e"): os textos terminam todos na mesma linha vertical, logo antes dos campos.
        # Campos à esquerda (sticky="w"): os campos começam todos no mesmo ponto.
        rotulo_nome_personagem.grid(row=0, column=0, sticky="e", padx=5, pady=6)
        entrada_nome_personagem.grid(row=0, column=1, sticky="w", padx=5, pady=6)
        rotulo_nome_jogador.grid(row=0, column=2, sticky="e", padx=5, pady=6)
        entrada_nome_jogador.grid(row=0, column=3, sticky="w", padx=5, pady=6)

        rotulo_idade.grid(row=1, column=0, sticky="e", padx=5, pady=6)
        entrada_idade.grid(row=1, column=1, sticky="w", padx=5, pady=6)
        rotulo_altura.grid(row=1, column=2, sticky="e", padx=5, pady=6)
        entrada_altura.grid(row=1, column=3, sticky="w", padx=5, pady=6)

        bloco_personagem = ttk.LabelFrame(parent, text="Aparência", padding=10)
        bloco_personagem.pack(fill="x")

        # Responsável pelos campos presentes nessa área
        campos_da_aba_personagem = [campo for campo in CAMPOS_APARENCIA if campo != "Idade" and campo != "Altura"]

        # Os campos ficam em grade de 2 por linha (cada campo usa 2 colunas: rótulo + widget)
        for posicao, campo in enumerate(campos_da_aba_personagem):
            linha = posicao // 2
            coluna_do_rotulo = (posicao % 2) * 2
            coluna_do_campo = coluna_do_rotulo + 1

            ttk.Label(bloco_personagem, text=campo + ":").grid(
                row=linha, column=coluna_do_rotulo, sticky="e", padx=4, pady=3
            )

            if campo in OPCOES_POR_CAMPO:
                # Escolha numa lista (só aceita as opções, não dá para digitar)
                widget = ttk.Combobox(
                    bloco_personagem, textvariable=self.var_dados_aparencia[campo],
                    values=OPCOES_POR_CAMPO[campo], state="readonly", width=22,
                )
            else:
                widget = ttk.Entry(bloco_personagem, textvariable=self.var_dados_aparencia[campo], width=24)
            widget.grid(row=linha, column=coluna_do_campo, sticky="w", padx=4, pady=3)

        self._montar_area_idiomas(parent)

    def _montar_area_idiomas(self, parent):
        """Área de idiomas: escolhe um idioma na lista, adiciona e vê os que o personagem conhece."""
        bloco = ttk.LabelFrame(parent, text="Idiomas", padding=10)
        bloco.pack(pady=10)

        # Linha de cima: escolha + botões
        linha_de_escolha = ttk.Frame(bloco)
        linha_de_escolha.pack(fill="x")

        ttk.Combobox(
            linha_de_escolha, textvariable=self.var_idioma_selecionado,
            values=LISTA_IDIOMAS, state="readonly", width=22,
        ).pack(side="left", padx=(0, 8))
        ttk.Button(linha_de_escolha, text="Adicionar", command=self._adicionar_idioma).pack(side="left", padx=2)
        ttk.Button(linha_de_escolha, text="Remover", command=self._remover_idioma).pack(side="left", padx=2)

        # Lista (Listbox) que mostra os idiomas que o personagem conhece
        self.listbox_idiomas = tk.Listbox(
            bloco, height=4, width=40, bg=COR_LISTA, fg=COR_TEXTO,
            selectbackground=COR_DESTAQUE, selectforeground=COR_TEXTO,
            highlightthickness=0, borderwidth=0, exportselection=False,
            font=("Arial", 12),
        )
        self.listbox_idiomas.pack(fill="x", pady=(8, 0))
        self._atualizar_listbox_idiomas()
