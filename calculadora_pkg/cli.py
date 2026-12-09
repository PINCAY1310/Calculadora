"""
Interfaz de linea de comandos.

MEJORA 1 (Practica 4): Refactorizacion + validaciones.
Antes, cada opcion del menu repetia el mismo bloque de lectura de dos
numeros (codigo duplicado) y un valor no numerico o una division entre
cero detenian el programa con un traceback. Ahora la lectura usa una
funcion generica reutilizable y los errores de validacion se capturan
y se muestran como mensaje, permitiendo continuar usando el programa.
"""
from . import operaciones as ops
from .validaciones import ErrorDeValidacion, validar_numero, validar_entero


def _pedir_numero(mensaje: str) -> float:
    while True:
        texto = input(mensaje)
        try:
            return validar_numero(texto)
        except ErrorDeValidacion as e:
            print(f"Error: {e}")


def _pedir_entero(mensaje: str) -> int:
    while True:
        texto = input(mensaje)
        try:
            return validar_entero(texto)
        except ErrorDeValidacion as e:
            print(f"Error: {e}")


def menu():
    print("\n--- Calculadora (v2.0) ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Factorial")
    print("7. Salir")


def main():
    while True:
        menu()
        opcion = input("Elige una opcion: ")

        if opcion == "7":
            print("Hasta luego.")
            break

        try:
            if opcion in ("1", "2", "3", "4"):
                a = _pedir_numero("Ingresa el primer numero: ")
                b = _pedir_numero("Ingresa el segundo numero: ")
                operacion = {
                    "1": ops.sumar,
                    "2": ops.restar,
                    "3": ops.multiplicar,
                    "4": ops.dividir,
                }[opcion]
                print("Resultado:", operacion(a, b))
            elif opcion == "5":
                base = _pedir_numero("Ingresa la base: ")
                exponente = _pedir_entero("Ingresa el exponente (entero >= 0): ")
                print("Resultado:", ops.potencia(base, exponente))
            elif opcion == "6":
                n = _pedir_entero("Ingresa un numero entero >= 0: ")
                print("Resultado:", ops.factorial(n))
            else:
                print("Opcion invalida")
        except ErrorDeValidacion as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
