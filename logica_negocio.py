import csv
import re
from pathlib import Path

from usuario import Usuario


class LogicaNegocio:
    PATRON_CORREO = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"

    # Cuenta de prueba para verificar el funcionamiento del proyecto.
    CORREO_PRUEBA = "emmanuel@gmail.com"
    CONTRASENIA_PRUEBA = "Emmanuel123"

    def __init__(self, ruta_csv: str = "usuarios.csv"):
        # El archivo CSV queda en la misma carpeta de este archivo .py.
        self.ruta_csv = Path(__file__).parent / ruta_csv
        self._inicializar_archivo_pruebas()

    def _inicializar_archivo_pruebas(self):
        """Crea el CSV y agrega la cuenta de prueba sin borrar otros usuarios."""
        if not self.ruta_csv.exists() or self.ruta_csv.stat().st_size == 0:
            with open(self.ruta_csv, "w", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow(["correo", "contrasenia"])

        # Comprueba que el archivo tenga las columnas que utiliza el programa.
        with open(self.ruta_csv, "r", newline="", encoding="utf-8-sig") as archivo:
            lector = csv.DictReader(archivo)
            columnas = lector.fieldnames or []

            if "correo" not in columnas or "contrasenia" not in columnas:
                raise ValueError(
                    "El archivo usuarios.csv debe tener las columnas: "
                    "correo,contrasenia"
                )

            usuarios = list(lector)

        # Si la cuenta de prueba no existe, la agrega sin reemplazar los datos.
        cuenta_prueba_existe = any(
            (fila.get("correo") or "").strip().casefold()
            == self.CORREO_PRUEBA.casefold()
            for fila in usuarios
        )

        if not cuenta_prueba_existe:
            with open(self.ruta_csv, "a", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow([self.CORREO_PRUEBA, self.CONTRASENIA_PRUEBA])

    def validar_formato_correo(self, correo: str) -> bool:
        return bool(re.match(self.PATRON_CORREO, correo.strip()))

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
        """Compara el correo sin distinguir mayúsculas y la contraseña exacta."""
        if not self.ruta_csv.exists():
            return False

        correo_ingresado = usuario_ingresado.correo.strip().casefold()

        with open(self.ruta_csv, "r", newline="", encoding="utf-8-sig") as archivo:
            lector = csv.DictReader(archivo)

            for usuario in lector:
                correo_guardado = (usuario.get("correo") or "").strip().casefold()
                contrasenia_guardada = usuario.get("contrasenia") or ""

                if (
                    correo_guardado == correo_ingresado
                    and contrasenia_guardada == usuario_ingresado.contrasenia
                ):
                    return True

        return False
