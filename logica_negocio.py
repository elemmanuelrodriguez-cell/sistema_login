import csv
import re
from pathlib import Path
from usuario import Usuario


class LogicaNegocio:

    PATRON_CORREO = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"

    def __init__(self, ruta_csv: str = "usuarios.csv"):
        self.ruta_csv = Path(__file__).parent / ruta_csv
        self._inicializar_archivo_pruebas()

    def _inicializar_archivo_pruebas(self):
        if not self.ruta_csv.exists():
            with open(self.ruta_csv, "w", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow(["correo", "contrasenia"])
                escritor.writerow(["emmanuel@gmail.com", "Emmanuel123"])

    def validar_formato_correo(self, correo: str) -> bool:
        return bool(re.match(self.PATRON_CORREO, correo))

    def validar_seguridad_contrasenia(self, contrasenia: str) -> bool:
        tiene_mayuscula = any(letra.isupper() for letra in contrasenia)
        tiene_minuscula = any(letra.islower() for letra in contrasenia)
        tiene_numero = any(letra.isdigit() for letra in contrasenia)

        return (
            len(contrasenia) >= 8
            and tiene_mayuscula
            and tiene_minuscula
            and tiene_numero
        )

    def verificar_credenciales(self, usuario_ingresado: Usuario) -> bool:

        with open(self.ruta_csv, "r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)

            for usuario in lector:
                if (
                    usuario["correo"] == usuario_ingresado.correo
                    and usuario["contrasenia"] == usuario_ingresado.contrasenia
                ):
                    return True

        return False