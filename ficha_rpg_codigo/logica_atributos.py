"""LÓGICA DOS ATRIBUTOS: pontos, mínimo e máximo."""

import tkinter as tk

from constantes import ATRIBUTO_BASE, ATRIBUTO_MAX, COR_DESTAQUE, COR_TEXTO, PONTOS_TOTAIS
from funcoes import calcular_modificador


class LogicaAtributosMixin:

    def _ler_inteiro(self, variavel: tk.IntVar, valor_se_der_erro: int) -> int:
        """Lê o número de uma IntVar; se o campo estiver vazio/inválido, devolve um valor padrão."""
        try:
            return int(variavel.get())
        except (tk.TclError, ValueError):
            return valor_se_der_erro

    def _calcular_pontos_gastos(self) -> int:
        """Soma quantos pontos já foram gastos (cada ponto acima do valor base conta 1)."""
        return sum(
            max(0, self._ler_inteiro(variavel, ATRIBUTO_BASE) - ATRIBUTO_BASE)
            for variavel in self.var_atributos.values()
        )

    def _mudar_atributo(self, atributo: str, variacao: int):
        """Soma (+1) ou tira (-1) um ponto do atributo, respeitando mínimo, máximo e pontos disponíveis."""
        variavel = self.var_atributos[atributo]
        valor_atual = self._ler_inteiro(variavel, ATRIBUTO_BASE)
        novo_valor = valor_atual + variacao

        # Não deixa passar do mínimo nem do máximo
        if novo_valor < ATRIBUTO_BASE or novo_valor > ATRIBUTO_MAX:
            return
        # Não deixa gastar ponto se não sobrou nenhum
        if variacao > 0 and self.var_pontos_disponiveis.get() <= 0:
            return

        variavel.set(novo_valor)
        self._atualizar_tela_atributos()

    def _atualizar_tela_atributos(self):
        """Atualiza na tela os valores, os modificadores e os pontos que ainda restam."""
        for atributo, variavel in self.var_atributos.items():
            valor = self._ler_inteiro(variavel, ATRIBUTO_BASE)
            self.labels_valor_atributo[atributo].config(text=str(valor))
            self.labels_modificador_atributo[atributo].config(text=f"{calcular_modificador(valor):+d}")

        pontos_restantes = max(0, PONTOS_TOTAIS - self._calcular_pontos_gastos())
        self.var_pontos_disponiveis.set(pontos_restantes)
        # Laranja enquanto ainda há pontos; branco quando acabam
        self.label_pontos_disponiveis.config(fg=COR_DESTAQUE if pontos_restantes > 0 else COR_TEXTO)
