"""ABA "CLASSE": espécie, classe, alinhamento e nível."""

from tkinter import ttk

from constantes import CAMPOS_BASICOS, OPCOES_POR_CAMPO


class AbaClasseMixin:

    def _montar_aba_classe(self, parent):
        bloco_classe = ttk.LabelFrame(parent, text="Quem é o seu personagem:", padding=10)
        bloco_classe.pack(fill="x")

        # Responsável pelos campos presentes nessa área
        campos_da_aba_classe = [campo for campo in CAMPOS_BASICOS if campo != "Nome"]

        # Os campos ficam em grade de 2 por linha (cada campo usa 2 colunas: rótulo + widget)
        for posicao, campo in enumerate(campos_da_aba_classe):
            linha = posicao // 2
            coluna_do_rotulo = (posicao % 2) * 2
            coluna_do_campo = coluna_do_rotulo + 1

            ttk.Label(bloco_classe, text=campo + ":").grid(
                row=linha, column=coluna_do_rotulo, sticky="e", padx=4, pady=3
            )

            if campo in OPCOES_POR_CAMPO:
                # Escolha numa lista (só aceita as opções, não dá para digitar)
                widget = ttk.Combobox(
                    bloco_classe, textvariable=self.var_dados_basicos[campo],
                    values=OPCOES_POR_CAMPO[campo], state="readonly", width=22,
                )
            else:
                widget = ttk.Entry(bloco_classe, textvariable=self.var_dados_basicos[campo], width=24)
            widget.grid(row=linha, column=coluna_do_campo, sticky="w", padx=4, pady=3)

        # Nível fixo em 1 (só exibição, não dá para alterar)
        ttk.Label(bloco_classe, text="Nível:").grid(row=1, column=2, sticky="e", padx=4, pady=3)
        ttk.Label(bloco_classe, textvariable=self.var_nivel, font=("TkDefaultFont", 12, "bold")).grid(
            row=1, column=3, sticky="w", padx=4, pady=3
        )
