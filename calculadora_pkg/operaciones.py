"""
Modulo de operaciones aritmeticas.

MEJORA 1 (Practica 4): Refactorizacion de modulos.
Las operaciones se separan del flujo de entrada/salida (ver cli.py) y
de las validaciones (ver validaciones.py), siguiendo el principio de
responsabilidad unica. Antes, todo vivia en un unico archivo
(calculadora.py) con logica de entrada, validacion y calculo mezcladas.

MEJORA 2 (Practica 4): Optimizacion de rendimiento.
La funcion potencia() calculaba el resultado con un bucle de
"exponente" multiplicaciones (O(n)), heredado de v1.0. Se reemplaza
por exponenciacion rapida (exponenciacion binaria), que reduce el
numero de multiplicaciones a O(log n). Se agrega ademas un factorial
con cache (functools.lru_cache) para evitar recalculos repetidos.
"""
from functools import lru_cache

from .validaciones import validar_divisor_no_cero, validar_exponente_no_negativo


def sumar(a: float, b: float) -> float:
    return a + b


def restar(a: float, b: float) -> float:
    return a - b


def multiplicar(a: float, b: float) -> float:
    return a * b


def dividir(a: float, b: float) -> float:
    validar_divisor_no_cero(b)
    return a / b


def potencia(base: float, exponente: int) -> float:
    """Exponenciacion rapida: O(log n) multiplicaciones en vez de O(n).

    Antes:
        resultado = 1
        for _ in range(exponente):
            resultado *= base

    Ahora: se eleva la base al cuadrado en cada paso y se reduce el
    exponente a la mitad, acumulando el resultado solo cuando el bit
    correspondiente del exponente es 1 (exponenciacion binaria).
    """
    validar_exponente_no_negativo(exponente)
    resultado = 1
    b = base
    e = exponente
    while e > 0:
        if e % 2 == 1:
            resultado *= b
        b *= b
        e //= 2
    return resultado


@lru_cache(maxsize=256)
def factorial(n: int) -> int:
    """Factorial con memoizacion (cache) para evitar recalculos
    repetidos en llamadas sucesivas con el mismo valor."""
    if n < 0:
        raise ValueError("El factorial no esta definido para numeros negativos.")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)
