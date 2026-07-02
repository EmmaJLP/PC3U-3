# JELP
# Jonathan Emanuel López Pernillo
from rich.console import Console

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("J E L P")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
titulo = pyfiglet.figlet_format("P e r n i l l o")
print(Fore.YELLOW + titulo + Style.RESET_ALL)

print(Fore.CYAN + "")

console = Console()

console.print("🐳 [bold cyan]Nombre:[/bold cyan] Jonathan Emanuel")

class Universidad:
    def __init__(self, Nombre):
        self.Nombre = Nombre

# Clase Carrera (especialidad del Estudiante
class Carrera:
    def carrera(self, especialidad):
        self.especialidad = especialidad

# clase Estudiante que hereda de Universidad y Carrera
class Estudiante(Universidad, Carrera):
    def datos(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        # Imprimir los datos completos del Estudiante
        print(f"EL nombre del estudiante es {self.nombre}, tiene {self.edad} años, "
              f"su especialidad es {self.especialidad}, Estudia en la universidad {self.Nombre}")

# Creamos objeto Estudiante
persona = Estudiante("Harvad")
# Asignar la especialidad
persona.carrera("Ingieniero Mecatronico")
# Asignar mombre y edad e imprimir
persona.datos("Mike", 19)
