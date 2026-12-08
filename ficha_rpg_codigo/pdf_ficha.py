"""
GERAÇÃO E LEITURA DO PDF (não dependem da tela).

Bibliotecas extras (instalar uma vez):  pip install reportlab pypdf
"""

import base64
import json

from constantes import (
    ATRIBUTO_BASE, CAMPOS_APARENCIA, COR_PDF_DESTAQUE, LISTA_ATRIBUTOS,
    MARCA_DOS_DADOS, NIVEL_INICIAL, PONTOS_TOTAIS,
)
from funcoes import calcular_modificador

try:
    from reportlab.lib.colors import HexColor, black, white
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
    from pypdf import PdfReader
    BIBLIOTECAS_PDF_OK = True
except ImportError:
    BIBLIOTECAS_PDF_OK = False


def gerar_pdf_da_ficha(caminho: str, dados: dict):
    """
    Desenha a ficha em um PDF (uma página A4).
    Os mesmos dados também ficam escondidos nas propriedades do PDF (campo "Palavras-chave"),
    para que o botão "Abrir" consiga ler a ficha de volta.
    """
    largura, altura = A4
    margem = 50
    pdf = canvas.Canvas(caminho, pagesize=A4)

    nome_do_personagem = dados["dados_basicos"].get("Nome") or "Sem nome"
    pdf.setTitle(f"Ficha - {nome_do_personagem}")

    # Dados escondidos (JSON -> base64, para não ter problema com acentos)
    dados_em_texto = base64.b64encode(json.dumps(dados, ensure_ascii=False).encode("utf-8")).decode("ascii")
    pdf.setKeywords(MARCA_DOS_DADOS + dados_em_texto)

    # Faixa laranja no topo com o título
    pdf.setFillColor(HexColor(COR_PDF_DESTAQUE))
    pdf.rect(0, altura - 70, largura, 70, stroke=0, fill=1)
    pdf.setFillColor(white)
    pdf.setFont("Helvetica-Bold", 26)
    pdf.drawString(margem, altura - 45, "FORJA DE HÉROIS")

    # Posição vertical atual (vai descendo conforme escrevemos)
    y = altura - 100

    def desenhar_secao(titulo: str):
        nonlocal y
        y -= 10
        pdf.setFillColor(HexColor(COR_PDF_DESTAQUE))
        pdf.setFont("Helvetica-Bold", 14)
        pdf.drawString(margem, y, titulo.upper())
        pdf.setStrokeColor(HexColor(COR_PDF_DESTAQUE))
        pdf.line(margem, y - 5, largura - margem, y - 5)
        y -= 25

    def desenhar_linha(rotulo: str, valor: str):
        nonlocal y
        pdf.setFillColor(black)
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(margem, y, f"{rotulo}:")
        pdf.setFont("Helvetica", 11)
        pdf.drawString(margem + 110, y, valor if valor else "-")
        y -= 18

    # Personagem
    desenhar_secao("Personagem")
    desenhar_linha("Personagem", dados["dados_basicos"].get("Nome", ""))
    desenhar_linha("Jogador", dados.get("nome_jogador", ""))

    # Classe
    desenhar_secao("Classe")
    desenhar_linha("Espécie", dados["dados_basicos"].get("Espécie", ""))
    desenhar_linha("Classe", dados["dados_basicos"].get("Classe", ""))
    desenhar_linha("Alinhamento", dados["dados_basicos"].get("Alinhamento", ""))
    desenhar_linha("Nível", str(NIVEL_INICIAL))

    # Aparência
    desenhar_secao("Aparência")
    for campo in CAMPOS_APARENCIA:
        desenhar_linha(campo, dados["aparencia"].get(campo, ""))

    # Idiomas
    desenhar_secao("Idiomas")
    desenhar_linha("Conhece", ", ".join(dados.get("idiomas", [])))

    # Atributos
    desenhar_secao("Atributos")
    pontos_gastos = 0
    for atributo in LISTA_ATRIBUTOS:
        valor = dados["atributos"].get(atributo, ATRIBUTO_BASE)
        pontos_gastos += max(0, valor - ATRIBUTO_BASE)
        desenhar_linha(atributo, f"{valor}  ({calcular_modificador(valor):+d})")
    desenhar_linha("Pontos livres", str(max(0, PONTOS_TOTAIS - pontos_gastos)))

    pdf.showPage()
    pdf.save()


def ler_dados_do_pdf(caminho: str) -> dict:
    """Lê de volta os dados escondidos em um PDF criado por este programa."""
    metadados = PdfReader(caminho).metadata
    palavras_chave = (metadados.keywords if metadados else None) or ""

    if not palavras_chave.startswith(MARCA_DOS_DADOS):
        raise ValueError("Este PDF não foi criado pela Forja de Heróis.")

    dados_em_texto = palavras_chave[len(MARCA_DOS_DADOS):]
    return json.loads(base64.b64decode(dados_em_texto).decode("utf-8"))
