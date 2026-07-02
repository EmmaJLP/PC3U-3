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

class Persona:
# Constructor: permite crear el objeto con valores vacios o inicializados
    def __init__ (self, nombre="", edad=0, dpi=""):

        self._nombre = nombre   #Etributo Privado
        self._edad = edad       #Atributo Privado
        self._dpi = dpi         #Atributo Privado

# Getters (obtener valores)

    def get_nombre(self):
        return self._nombre

    def get_edad(self):
        return self._edad

    def get_dpi(self):
        return self._dpi

# Setters (asignar valores con validacion

    def set_nombre(self, nombre):
    # Validar que no esté vacio y solo contenga letras
        if nombre.strip() and nombre.replace(" ", "").isalpha():
            self._nombre = nombre
        else:
            print("Error: El nombre debe contener solo letras y no estar vacio.")


    def set_edad(self, edad):
        # Validar que sea un numero entero y positivo
        if isinstance(edad, int) and edad >= 0:
            self._edad = edad

        else:
            print("Error: La edad debe ser un número entero positivo.")


    def set_dpi(self, dpi):
        # Validar que el DPI tenga solo digitos y 13 caracteres
        if dpi.isdigit() and len(dpi) == 13:
            self._dpi = dpi
        else:
            print("Error: El DPI debe tener 13 digitos numéricos.")

    # Metodos adicionales
    def mostrar(self):
        """Muestra los datos de la persona"""
        print(f"Nombre: {self._nombre}")
        print(f"Edad: {self._edad}")
        print(f"DPI: {self._dpi}")
    def esMayorDeEdad(self):
        """Devuelve True si es mayor de edad, False si no """
        return self._edad >= 18

# crear objeto persona vacio
p1 = Persona()

# Asignar valores usando Setters
p1.set_nombre("Jonathan")
p1.set_edad(20)
p1.set_dpi("1234567890123")

# Mostramos los datos
p1.mostrar()

# verificar si es mayor de edad
print("¿Es mayor de Edad?:", p1.esMayorDeEdad())

# crear objeto con valores iniciales
p2 = Persona("Ana", 16, "9876543210123")
p2.mostrar()
print("¿Es mayor de edad?:", p2.esMayorDeEdad())
