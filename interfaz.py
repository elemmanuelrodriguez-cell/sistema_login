import tkinter as tk
from tkinter import messagebox

from usuario import Usuario
from logica_negocio import LogicaNegocio


class VentanaLogin:

    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        self.logica = LogicaNegocio()

        self.raiz.title("Sistema de Login")
        self.raiz.geometry("900x600")
        self.raiz.minsize(560, 320)
        self.raiz.resizable(True, True)

        self._construir_interfaz()

    def _construir_interfaz(self):

        # Contenedor principal
        contenedor = tk.Frame(self.raiz)
        contenedor.pack(
            expand=True,
            fill="both",
            padx=60,
            pady=40
        )

        contenedor.columnconfigure(1, weight=1)

        # Variables
        self.var_correo = tk.StringVar()
        self.var_contra = tk.StringVar()

        # Título
        titulo = tk.Label(
            contenedor,
            text="INICIO DE SESIÓN",
            font=("Arial", 22, "bold")
        )
        titulo.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(25, 50)
        )

        # Correo electrónico
        label_correo = tk.Label(
            contenedor,
            text="Correo Electrónico:"
        )
        label_correo.grid(
            row=1,
            column=0,
            padx=10,
            pady=15
        )

        self.txt_correo = tk.Entry(
            contenedor,
            textvariable=self.var_correo
        )
        self.txt_correo.grid(
            row=1,
            column=1,
            sticky="ew",
            pady=15
        )

        # Contraseña
        label_contra = tk.Label(
            contenedor,
            text="Contraseña:"
        )
        label_contra.grid(
            row=2,
            column=0,
            padx=10,
            pady=15
        )

        self.txt_contra = tk.Entry(
            contenedor,
            textvariable=self.var_contra,
            show="*"
        )
        self.txt_contra.grid(
            row=2,
            column=1,
            sticky="ew",
            pady=15
        )

        # Botón ingresar
        boton = tk.Button(
            contenedor,
            text="Ingresar",
            command=self.intentar_ingreso
        )
        boton.grid(
            row=3,
            column=0,
            columnspan=2,
            pady=40
        )

    def intentar_ingreso(self):

        correo = self.var_correo.get().strip()
        contrasenia = self.var_contra.get()

        # Validar campos vacíos
        if not correo or not contrasenia:
            messagebox.showwarning(
                "Advertencia",
                "Completa todos los campos"
            )
            return

        # Validar correo
        if not self.logica.validar_formato_correo(correo):
            messagebox.showerror(
                "Error",
                "El correo no es válido"
            )
            return

        # Validar contraseña
        if not self.logica.validar_seguridad_contrasenia(contrasenia):
            messagebox.showerror(
                "Error",
                "La contraseña no cumple los requisitos"
            )
            return

        # Crear usuario
        usuario = Usuario(correo, contrasenia)

        # Verificar credenciales
        if self.logica.verificar_credenciales(usuario):
            messagebox.showinfo(
                "Bienvenido",
                "Inicio de sesión exitoso"
            )
        else:
            messagebox.showerror(
                "Error",
                "Credenciales incorrectas"
            )