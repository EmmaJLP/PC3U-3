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


# Clase base Animal

class Animal:
    def __init__ (self, nombre):
        self.nombre = nombre # Nombre del animal

    def sonido(self):
        pass # Metodo que será sobrescrito por las clases hijas

    def descripcion(self):
     return f"Soy un animal llamado {self.nombre}"

# Clase hija Perro


class Perro(Animal):
    def __init__ (self, nombre, raza):
        super().__init__(nombre) # Llamamos al constructor de Animal
        self.raza = raza # Atributo propio del perro

    def sonido(self):
         return "Guau Guau" # Sonido del perro

    def descripcion(self):
        return f"Soy un perro llamado {self.nombre}, de raza {self.raza}"

# Clase hija Gato

class Gato(Animal):
    def __init__(self, nombre, color):
        super().__init__(nombre) # Llamamos al constructor de Animal
        self.color = color # Atributo propio del gato

    def sonido(self):
        return "Miau Miau" # Sonido del gato

    def descripcion(self):
        return f"Soy un gato llamado {self.nombre}, de color {self.color}"

# Funcion para probar animales
def probar_animal(animal):
    print(animal.descripcion())
    print("Sonido:", animal.sonido())