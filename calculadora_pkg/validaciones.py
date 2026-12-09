"""
Modulo de validaciones.

MEJORA 1 (Practica 4): Mejora en validaciones.
Antes, la entrada del usuario se convertia directamente con float()/int()
sin control alguno, por lo que un texto no numerico o una division entre
cero provocaban el cierre abrupto del programa (traceback visible al
usuario). Este modulo centraliza la validacion para que los errores se
manejen de forma controlada en toda la aplicacion.
"""


class ErrorDeValidacion(Exception):
    """Error de validacion de entrada, manejable por la capa de interfaz."""


def validar_numero(valor_texto: str, nombre_campo: str = "numero") -> float:
    """Convierte un texto a float, lanzando ErrorDeValidacion si no es valido."""
    try:
        return float(valor_texto)
    except (TypeError, ValueError):
        raise ErrorDeValidacion(
            f"'{valor_texto}' no es un {nombre_campo} valido. Ingresa un valor numerico."
        )


def validar_entero(valor_texto: str, nombre_campo: str = "numero entero") -> int:
    """Convierte un texto a int, lanzando ErrorDeValidacion si no es valido."""
    try:
        return int(valor_texto)
    except (TypeError, ValueError):
        raise ErrorDeValidacion(
            f"'{valor_texto}' no es un {nombre_campo} valido. Ingresa un numero entero."
        )


def validar_divisor_no_cero(divisor: float) -> None:
    """Lanza ErrorDeValidacion si el divisor es cero."""
    if divisor == 0:
        raise ErrorDeValidacion("No es posible dividir entre cero.")


def validar_exponente_no_negativo(exponente: int) -> None:
    """La implementacion de potencia rapida de este sistema solo admite
    exponentes enteros no negativos."""
    if exponente < 0:
        raise ErrorDeValidacion(
            "El exponente debe ser un numero entero mayor o igual a 0."
        )
