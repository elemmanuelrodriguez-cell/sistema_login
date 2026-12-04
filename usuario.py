class Usuario:

    def __init__(self, correo: str, contrasenia: str):
        self.__correo = correo
        self.__contrasenia = contrasenia

    @property
    def correo(self) -> str:
        return self.__correo

    @correo.setter
    def correo(self, nuevo_correo: str):
        self.__correo = nuevo_correo

    @property
    def contrasenia(self) -> str:
        return self.__contrasenia

    @contrasenia.setter
    def contrasenia(self, nueva_contrasenia: str):
        self.__contrasenia = nueva_contrasenia

    def __str__(self) -> str:
        return f"Usuario: {self.__correo}"