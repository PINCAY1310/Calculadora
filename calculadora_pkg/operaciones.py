"""
Modulo de operaciones aritmeticas.

MEJORA 1 (Practica 4): Refactorizacion de modulos.
Las operaciones se separan del flujo de entrada/salida (ver cli.py) y
de las validaciones (ver validaciones.py), siguiendo el principio de
responsabilidad unica. Antes, todo vivia en un unico archivo
(calculadora.py) con logica de entrada, validacion y calculo mezcladas.
"""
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
    """Calcula base elevado a exponente (version inicial refactorizada:
    misma logica de v1.0 -- bucle de 'exponente' multiplicaciones --
    pero ahora con validacion de entrada). La optimizacion de
    rendimiento de esta funcion se aplica en un cambio posterior
    (ver Mejora 2 en el historial de commits)."""
    validar_exponente_no_negativo(exponente)
    resultado = 1
    for _ in range(exponente):
        resultado = resultado * base
    return resultado
