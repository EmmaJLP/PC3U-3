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


# Importamos las clases Perro, Gato y la funcion probar_animal
from animales import Perro, Gato, probar_animal
def main():
    while True:
        menu = """

        PROGRAMA DE ANIMALES
        1 - Crear Perro
        2 - Crear Gato
        3 - Salir
        Ingrese una opción: """

        opcion = input(menu)

        if opcion == '1':
            nombre = input("Ingrese el nombre del perro: ")
            raza = input("Ingrese la raza del perro: ")
            perro = Perro(nombre, raza)
            probar_animal(perro)

        elif opcion == '2' :
            nombre = input("Ingrese el nombre del gato: ")
            color = input("Ingrese el color del gato: ")
            gato = Gato(nombre, color)
            probar_animal(gato)
        elif opcion == '3':
            print("Cerrando sistema ... ")
            break

        else:
            print("Opción incorrecta, intente de nuevo.")

if __name__ == '__main__':

    main()
