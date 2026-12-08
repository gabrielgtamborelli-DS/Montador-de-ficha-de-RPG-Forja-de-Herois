"""VISUAL: estilo, barra superior e páginas (uma por aba)."""

import tkinter as tk
from tkinter import ttk

from constantes import (
    COR_BORDA, COR_DESTAQUE, COR_FUNDO, COR_HOVER, COR_LISTA, COR_TEXTO, NOMES_DAS_ABAS,
)


class VisualMixin:

    def _centralizar_janela(self, largura: int, altura: int):
        """Define o tamanho da janela e a coloca no centro da tela."""
        largura_da_tela = self.winfo_screenwidth()
        altura_da_tela = self.winfo_screenheight()

        posicao_x = (largura_da_tela - largura) // 2
        posicao_y = (altura_da_tela - altura) // 2 - 50  # -50: um pouco acima do centro

        self.geometry(f"{largura}x{altura}+{posicao_x}+{posicao_y}")

    def _configurar_estilo(self):
        """Tema escuro para os widgets ttk (fundo preto, campos laranja)."""
        estilo = ttk.Style(self)
        estilo.theme_use("clam")

        estilo.configure(".", background=COR_FUNDO, foreground=COR_TEXTO)
        estilo.configure("TFrame", background=COR_FUNDO)
        estilo.configure("TLabel", background=COR_FUNDO, foreground=COR_TEXTO)
        estilo.configure("TLabelframe", background=COR_FUNDO, bordercolor=COR_BORDA)
        estilo.configure("TLabelframe.Label", background=COR_FUNDO, foreground=COR_TEXTO)
        estilo.configure(
            "TEntry", fieldbackground=COR_DESTAQUE, foreground=COR_TEXTO, insertcolor=COR_TEXTO
        )
        estilo.configure("TButton", background=COR_HOVER, foreground=COR_TEXTO, bordercolor=COR_BORDA)
        estilo.map("TButton", background=[("active", COR_DESTAQUE)])

        # Lista de escolha (Combobox): campo laranja, seta branca
        estilo.configure(
            "TCombobox", fieldbackground=COR_DESTAQUE, foreground=COR_TEXTO,
            background=COR_HOVER, arrowcolor=COR_TEXTO, bordercolor=COR_BORDA,
        )
        estilo.map(
            "TCombobox",
            fieldbackground=[("readonly", COR_DESTAQUE)],
            foreground=[("readonly", COR_TEXTO)],
            selectbackground=[("readonly", COR_DESTAQUE)],
            selectforeground=[("readonly", COR_TEXTO)],
            background=[("active", COR_DESTAQUE)],
        )
        # Cores da lista que se abre ao clicar no Combobox
        self.option_add("*TCombobox*Listbox.background", COR_LISTA)
        self.option_add("*TCombobox*Listbox.foreground", COR_TEXTO)
        self.option_add("*TCombobox*Listbox.selectBackground", COR_DESTAQUE)
        self.option_add("*TCombobox*Listbox.selectForeground", COR_TEXTO)

    # --- Pequenas "fábricas" de widgets (evitam repetir o mesmo código) ------
    def _criar_rotulo(self, parent, texto: str, tamanho_fonte: int) -> tk.Label:
        """Texto branco sobre fundo preto."""
        return tk.Label(
            parent, text=texto, bg=COR_FUNDO, fg=COR_TEXTO, font=("Arial", tamanho_fonte),
        )

    def _criar_entrada(self, parent, variavel: tk.StringVar) -> tk.Entry:
        """Campo de digitação laranja ligado a uma variável."""
        return tk.Entry(
            parent, textvariable=variavel,
            bg=COR_DESTAQUE, fg=COR_TEXTO, insertbackground=COR_TEXTO,
            font=("Arial", 16), width=16,
        )

    def _criar_botao_da_barra(self, parent, texto, ao_clicar, esta_selecionado=lambda: False):
        """
        Item clicável da barra superior (usa Label para manter as cores em qualquer sistema).
        - ao_clicar: função chamada quando o item é clicado
        - esta_selecionado: função que diz se o item deve ficar laranja
        """
        botao = tk.Label(
            parent, text=texto, bg=COR_FUNDO, fg=COR_TEXTO,
            font=("Arial", 12), padx=14, pady=6, cursor="hand2",
        )
        botao.bind("<Button-1>", lambda evento: ao_clicar())
        botao.bind(
            "<Enter>",  # mouse entrou
            lambda evento: botao.config(bg=COR_DESTAQUE if esta_selecionado() else COR_HOVER),
        )
        botao.bind(
            "<Leave>",  # mouse saiu
            lambda evento: botao.config(bg=COR_DESTAQUE if esta_selecionado() else COR_FUNDO),
        )
        return botao

    # --- Barra superior ------------------------------------------------------
    def _criar_barra_superior(self):
        """Uma única barra com o menu Arquivo e as abas Personagem / Classe / Atributos."""
        barra = tk.Frame(self, bg=COR_FUNDO)
        barra.pack(fill="x", padx=8, pady=(8, 0))

        # Menu Arquivo (a lista que abre ao clicar em "Arquivo")
        self.menu_arquivo = tk.Menu(
            self, tearoff=0, bg=COR_FUNDO, fg=COR_TEXTO,
            activebackground=COR_DESTAQUE, activeforeground=COR_TEXTO,
        )

        self.menu_arquivo.add_command(label="Nova ficha", command=self._nova_ficha)
        self.menu_arquivo.add_command(label="Abrir...", command=self._abrir_ficha)
        self.menu_arquivo.add_command(label="Salvar PDF...", command=self._salvar_ficha)
        self.menu_arquivo.add_separator()
        self.menu_arquivo.add_command(label="Sair", command=self.destroy)

        self.botao_arquivo = self._criar_botao_da_barra(barra, "Arquivo", self._abrir_menu_arquivo)
        self.botao_arquivo.pack(side="left")

        # Separador visual entre o menu e as abas
        tk.Frame(barra, bg=COR_BORDA, width=1).pack(side="left", fill="y", padx=8, pady=4)

        # Botões das abas: nome da aba -> botão
        self.botoes_das_abas = {}
        for nome_da_aba in NOMES_DAS_ABAS:
            botao = self._criar_botao_da_barra(
                barra, nome_da_aba,

                # "n=nome_da_aba" guarda o nome certo de cada botão dentro do lambda
                ao_clicar=lambda n=nome_da_aba: self._mostrar_aba(n),
                esta_selecionado=lambda n=nome_da_aba: self.aba_atual == n,
            )
            botao.pack(side="left", padx=(0, 4))
            self.botoes_das_abas[nome_da_aba] = botao

        # Linha fina embaixo da barra
        tk.Frame(self, bg=COR_BORDA, height=1).pack(fill="x", padx=8)

    def _abrir_menu_arquivo(self):
        """Abre o menu Arquivo logo abaixo do botão 'Arquivo'."""
        x = self.botao_arquivo.winfo_rootx()
        y = self.botao_arquivo.winfo_rooty() + self.botao_arquivo.winfo_height()
        try:
            self.menu_arquivo.tk_popup(x, y)
        finally:
            self.menu_arquivo.grab_release()

    # --- Páginas (uma por aba, todas empilhadas no mesmo lugar) --------------
    def _criar_paginas(self):
        """Cria uma página por aba, empilhadas; só a que está em cima aparece."""
        container = tk.Frame(self, bg=COR_FUNDO)
        container.pack(fill="both", expand=True, padx=8, pady=8)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.paginas_das_abas = {}
        for nome_da_aba in NOMES_DAS_ABAS:
            pagina = ttk.Frame(container, padding=12)
            pagina.grid(row=0, column=0, sticky="nsew")  # todas na mesma célula
            self.paginas_das_abas[nome_da_aba] = pagina

        self._montar_aba_personagem(self.paginas_das_abas["Personagem"])
        self._montar_aba_classe(self.paginas_das_abas["Classe"])
        self._montar_aba_atributos(self.paginas_das_abas["Atributos"])

    def _mostrar_aba(self, nome_da_aba: str):
        """Traz a página da aba para a frente e destaca o botão dela na barra."""
        self.aba_atual = nome_da_aba
        self.paginas_das_abas[nome_da_aba].tkraise()
        for nome, botao in self.botoes_das_abas.items():
            botao.config(bg=COR_DESTAQUE if nome == nome_da_aba else COR_FUNDO)
