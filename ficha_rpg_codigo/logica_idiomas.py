"""LÓGICA DOS IDIOMAS: adicionar, remover e mostrar na lista."""

from tkinter import messagebox

from constantes import MAX_IDIOMAS


class LogicaIdiomasMixin:

    def _atualizar_listbox_idiomas(self):
        """Redesenha a lista da tela com os idiomas que o personagem conhece."""
        self.listbox_idiomas.delete(0, "end")
        for idioma in self.idiomas_conhecidos:
            self.listbox_idiomas.insert("end", idioma)

    def _adicionar_idioma(self):
        idioma = self.var_idioma_selecionado.get()
        if not idioma:
            return
        if idioma in self.idiomas_conhecidos:
            messagebox.showinfo("Idiomas", f"O personagem já conhece {idioma}.")
            return
        if len(self.idiomas_conhecidos) >= MAX_IDIOMAS:
            messagebox.showinfo("Idiomas", f"O personagem só pode ter {MAX_IDIOMAS} idiomas.")
            return
        self.idiomas_conhecidos.append(idioma)
        self._atualizar_listbox_idiomas()

    def _remover_idioma(self):
        itens_selecionados = self.listbox_idiomas.curselection()
        if not itens_selecionados:
            return
        posicao = itens_selecionados[0]
        del self.idiomas_conhecidos[posicao]
        self._atualizar_listbox_idiomas()
