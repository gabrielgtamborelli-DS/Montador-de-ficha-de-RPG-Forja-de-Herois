"""SALVAMENTO DE ARQUIVOS EM PDF: nova ficha, abrir e salvar."""

from tkinter import messagebox, filedialog

from constantes import (
    ATRIBUTO_BASE, ATRIBUTO_MAX, CAMPOS_APARENCIA, CAMPOS_BASICOS, EXTENSAO_FICHA,
    LISTA_IDIOMAS, MAX_IDIOMAS, MENSAGEM_SEM_BIBLIOTECAS, MIN_IDIOMAS, TIPOS_DE_ARQUIVO,
)
from pdf_ficha import BIBLIOTECAS_PDF_OK, gerar_pdf_da_ficha, ler_dados_do_pdf


class ArquivosMixin:

    def _coletar_dados_da_ficha(self) -> dict:
        """Junta tudo o que está na ficha em um dicionário."""
        return {
            "nome_jogador": self.var_nome_jogador.get(),
            "dados_basicos": {campo: var.get() for campo, var in self.var_dados_basicos.items()},
            "aparencia": {campo: var.get() for campo, var in self.var_dados_aparencia.items()},
            "atributos": {atributo: self._ler_inteiro(var, ATRIBUTO_BASE) for atributo, var in self.var_atributos.items()},
            "idiomas": list(self.idiomas_conhecidos),
        }

    def _aplicar_dados_na_ficha(self, dados: dict):
        """Coloca os dados lidos do arquivo de volta nos campos da tela."""
        self.var_nome_jogador.set(dados.get("nome_jogador", ""))

        for campo, variavel in self.var_dados_basicos.items():
            variavel.set(dados.get("dados_basicos", {}).get(campo, ""))
        for campo, variavel in self.var_dados_aparencia.items():
            variavel.set(dados.get("aparencia", {}).get(campo, ""))

        # Atributos: garante que o valor fique entre o mínimo e o máximo
        for atributo, variavel in self.var_atributos.items():
            valor = dados.get("atributos", {}).get(atributo, ATRIBUTO_BASE)
            variavel.set(max(ATRIBUTO_BASE, min(ATRIBUTO_MAX, int(valor))))

        # Idiomas: só aceita os que existem na lista e respeita o máximo
        idiomas = [idioma for idioma in dados.get("idiomas", []) if idioma in LISTA_IDIOMAS]
        self.idiomas_conhecidos = idiomas[:MAX_IDIOMAS]

        self._atualizar_listbox_idiomas()
        self._atualizar_tela_atributos()

    def _listar_campos_vazios(self) -> list:
        """Confere a ficha toda e devolve o que ainda falta preencher: [(nome do campo, aba onde ele fica), ...]."""
        vazios = []  # começa sem nada faltando; cada campo vazio é adicionado aqui

        def conferir(nome_na_tela: str, variavel, aba: str):
            # .strip() tira os espaços das pontas: um campo só com espaços conta como vazio
            if not variavel.get().strip():
                vazios.append((nome_na_tela, aba))

        # Aba Personagem: nomes e aparência (a ordem aqui é a ordem em que aparecem na mensagem)
        conferir("Nome do Personagem", self.var_dados_basicos["Nome"], "Personagem")
        conferir("Nome do Jogador", self.var_nome_jogador, "Personagem")
        for campo in CAMPOS_APARENCIA:
            conferir(campo, self.var_dados_aparencia[campo], "Personagem")

        # Aba Personagem: idiomas (precisa ter pelo menos MIN_IDIOMAS)
        if len(self.idiomas_conhecidos) < MIN_IDIOMAS:
            vazios.append((f"Idiomas (pelo menos {MIN_IDIOMAS})", "Personagem"))

        # Aba Classe: espécie, classe e alinhamento (o Nome já foi conferido acima)
        for campo in CAMPOS_BASICOS:
            if campo != "Nome":
                conferir(campo, self.var_dados_basicos[campo], "Classe")

        return vazios

    def _salvar_ficha(self):
        """Pede um local e grava a ficha em um arquivo .pdf (só se todos os campos estiverem preenchidos)."""
        if not BIBLIOTECAS_PDF_OK:
            messagebox.showerror("Salvar", MENSAGEM_SEM_BIBLIOTECAS)
            return

        # Não deixa salvar com campo vazio: leva o jogador até a aba do primeiro campo que falta
        campos_vazios = self._listar_campos_vazios()
        if campos_vazios:
            self._mostrar_aba(campos_vazios[0][1])
            lista_de_campos = "\n".join(f"• {nome} — aba {aba}" for nome, aba in campos_vazios)
            messagebox.showwarning(
                "Salvar", f"Preencha todos os campos antes de salvar.\n\nFaltam:\n{lista_de_campos}",
            )
            return

        caminho = filedialog.asksaveasfilename(
            title="Salvar ficha em PDF", defaultextension=EXTENSAO_FICHA, filetypes=TIPOS_DE_ARQUIVO,
            initialfile=self.var_dados_basicos["Nome"].get() or "ficha",
        )
        if not caminho:  # o jogador cancelou
            return
        try:
            gerar_pdf_da_ficha(caminho, self._coletar_dados_da_ficha())
        except Exception as erro:
            messagebox.showerror("Salvar", f"Não foi possível salvar o PDF:\n{erro}")
            return
        messagebox.showinfo("Salvar", "Ficha salva em PDF com sucesso!")

    def _abrir_ficha(self):
        """Pede um PDF criado por este programa e carrega a ficha na tela."""
        if not BIBLIOTECAS_PDF_OK:
            messagebox.showerror("Abrir", MENSAGEM_SEM_BIBLIOTECAS)
            return

        caminho = filedialog.askopenfilename(title="Abrir ficha", filetypes=TIPOS_DE_ARQUIVO)
        if not caminho:
            return
        try:
            dados = ler_dados_do_pdf(caminho)
            self._aplicar_dados_na_ficha(dados)
        except Exception as erro:
            messagebox.showerror("Abrir", f"Não foi possível abrir a ficha:\n{erro}")

    def _nova_ficha(self):
        """Limpa a ficha inteira, depois de confirmar."""
        if not messagebox.askyesno("Nova ficha", "Apagar tudo e começar uma ficha em branco?"):
            return
        self._aplicar_dados_na_ficha({})
