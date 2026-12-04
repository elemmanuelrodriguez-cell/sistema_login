import tkinter as tk
from interfaz import VentanaLogin


def main():

    raiz = tk.Tk()

    ventana = VentanaLogin(raiz)

    raiz.mainloop()


if __name__ == "__main__":
    main()