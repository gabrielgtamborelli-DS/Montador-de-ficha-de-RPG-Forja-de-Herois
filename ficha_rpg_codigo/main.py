"""
PONTO DE ENTRADA: rode este arquivo para abrir a ficha.

    python main.py

Bibliotecas extras (instalar uma vez):  pip install reportlab pypdf
"""

from janela import FichaRPG
from splash import Splash

if __name__ == "__main__":
    app = FichaRPG()
    app.withdraw()                                   # esconde o programa enquanto a logo aparece
    Splash(app, ao_terminar=app.deiconify)           # quando a logo some, mostra o programa
    app.mainloop()
