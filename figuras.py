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

import math

# Clase base
class Figura(object):
    def __init__(self, nombre):
        self.nombre = nombre

    def area(self):
        pass

    def perimetro(self):
        pass


# Clase Rectangulo
class Rectangulo(Figura):
    def __init__(self, base, altura):
        super().__init__(__class__.__name__)
        self.base = float(base)
        self.altura = float(altura)

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return (2 * self.base) + (2 * self.altura)

    def __str__(self):
        return f"Rectangulo base:{self.base} altura:{self.altura}]"


# Clase Circulo
class Circulo(Figura):
    def __init__(self, radio):
        super().__init__(__class__.__name__)
        self.radio = float(radio)

    def area(self):
        return math.pi * (self.radio ** 2)

    def perimetro(self):
        return 2 * math.pi * self.radio

    def __str__(self):
        return f"Circulo[radio:{self.radio}]"


# Función para probar figuras
def probar_figura(figura):
    print(figura)
    print("Area:", figura.area())
    print("Perimetro:", figura.perimetro())
