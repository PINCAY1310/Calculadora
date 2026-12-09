"""
Calculadora - Version inicial (Practica 3)
Sistema de consola con operaciones aritmeticas basicas.

NOTA: Esta es la version "antes" que se usara como punto de partida
para la Practica 4 (gestion de versiones y mantenimiento evolutivo).
Conserva deliberadamente las limitaciones detectadas en la evaluacion
de calidad de la practica anterior:
  - No valida el tipo de dato ingresado por el usuario.
  - No controla la division entre cero.
  - Codigo duplicado al leer los dos operandos en cada operacion.
  - La potencia se calcula con un bucle simple (ineficiente para
    exponentes grandes).
"""


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    return a / b  # BUG: no controla division entre cero


def potencia(base, exponente):
    # Ineficiente: O(n) multiplicaciones en lugar de O(log n)
    resultado = 1
    for _ in range(exponente):
        resultado = resultado * base
    return resultado


def menu():
    print("\n--- Calculadora ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Salir")


def main():
    while True:
        menu()
        opcion = input("Elige una opcion: ")

        if opcion == "6":
            print("Hasta luego.")
            break

        if opcion == "1":
            a = float(input("Ingresa el primer numero: "))  # sin validacion
            b = float(input("Ingresa el segundo numero: "))
            print("Resultado:", sumar(a, b))
        elif opcion == "2":
            a = float(input("Ingresa el primer numero: "))
            b = float(input("Ingresa el segundo numero: "))
            print("Resultado:", restar(a, b))
        elif opcion == "3":
            a = float(input("Ingresa el primer numero: "))
            b = float(input("Ingresa el segundo numero: "))
            print("Resultado:", multiplicar(a, b))
        elif opcion == "4":
            a = float(input("Ingresa el primer numero: "))
            b = float(input("Ingresa el segundo numero: "))
            print("Resultado:", dividir(a, b))
        elif opcion == "5":
            a = float(input("Ingresa la base: "))
            b = int(input("Ingresa el exponente: "))
            print("Resultado:", potencia(a, b))
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()
