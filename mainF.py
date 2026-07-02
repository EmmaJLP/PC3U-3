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

from figuras import Rectangulo, Circulo, probar_figura


def main():
    while True:
        print("\nAREA Y PERIMETRO DE FIGURAS GEOMETRICAS")
        print("1 - Rectangulo")
        print("2 - Circulo")
        print("3 - Salir")

        opcion = input("Ingrese una Opcion: ")

        if opcion == "1":
            base = float(input("Ingrese Base: "))
            altura = float(input("Ingrese Altura: "))
            rectangulo = Rectangulo(base, altura)
            probar_figura(rectangulo)

        elif opcion == "2":
            radio = float(input("Ingrese Radio: "))
            circulo = Circulo(radio)
            probar_figura(circulo)

        elif opcion == "3":
            print("Cerrando sistema")
            break

        else:
            print("Opción incorrecta")


if __name__ == "__main__":
    main()