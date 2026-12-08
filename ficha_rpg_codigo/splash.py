"""TELA DE ABERTURA: a logo da empresa aparece (fade in), fica um instante e some (fade out)."""

import os
import tkinter as tk

from constantes import COR_FUNDO

ARQUIVO_DA_LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")

PASSOS_DO_FADE = 30        # em quantos "degraus" a logo aparece / some
INTERVALO_DO_PASSO = 30    # milissegundos entre os degraus (30 x 30 = ~0,9 s de fade)
TEMPO_PARADA = 1200        # milissegundos com a logo totalmente visível


class Splash(tk.Toplevel):
    """
    Janela sem bordas, no centro da tela, que faz fade in -> pausa -> fade out.
    - janela_principal: a janela do programa (fica escondida enquanto a logo aparece)
    - ao_terminar: função chamada quando a logo some (ou quando o jogador clica para pular)
    """

    def __init__(self, janela_principal, ao_terminar):
        super().__init__(janela_principal)
        self.ao_terminar = ao_terminar
        self.encerrada = False
        self.passo = 0

        try:
            self.imagem = tk.PhotoImage(file=ARQUIVO_DA_LOGO)  # guarda a imagem (senão ela some)
        except tk.TclError:
            # Sem a logo, pula direto para o programa em vez de dar erro
            self._encerrar()
            return

        self.overrideredirect(True)              # sem barra de título nem bordas
        self.configure(bg=COR_FUNDO)
        self.attributes("-topmost", True)
        self.fade_funciona = self._definir_transparencia(0.0)

        tk.Label(self, image=self.imagem, bg=COR_FUNDO, borderwidth=0).pack()
        self._centralizar()

        # Clicar ou apertar qualquer tecla pula a abertura
        self.bind("<Button-1>", lambda evento: self._encerrar())
        self.bind("<Key>", lambda evento: self._encerrar())
        self.focus_force()

        self._fade_in()

    def _centralizar(self):
        self.update_idletasks()
        largura, altura = self.imagem.width(), self.imagem.height()
        x = (self.winfo_screenwidth() - largura) // 2
        y = (self.winfo_screenheight() - altura) // 2
        self.geometry(f"{largura}x{altura}+{x}+{y}")

    def _definir_transparencia(self, valor: float) -> bool:
        """Muda a transparência da janela (0 = invisível, 1 = normal). Devolve False se o sistema não suporta."""
        try:
            self.attributes("-alpha", valor)
            return True
        except tk.TclError:
            return False

    def _fade_in(self):
        if self.encerrada:
            return
        self.passo += 1
        self._definir_transparencia(min(1.0, self.passo / PASSOS_DO_FADE))
        if self.passo < PASSOS_DO_FADE:
            self.after(INTERVALO_DO_PASSO, self._fade_in)
        else:
            self.after(TEMPO_PARADA, self._fade_out)

    def _fade_out(self):
        if self.encerrada:
            return
        self.passo -= 1
        self._definir_transparencia(max(0.0, self.passo / PASSOS_DO_FADE))
        if self.passo > 0:
            self.after(INTERVALO_DO_PASSO, self._fade_out)
        else:
            self._encerrar()

    def _encerrar(self):
        """Fecha a abertura (uma única vez) e chama o programa."""
        if self.encerrada:
            return
        self.encerrada = True
        try:
            self.destroy()
        finally:
            self.ao_terminar()
