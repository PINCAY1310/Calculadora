"""
Pruebas funcionales y de validacion contra la version mejorada
(calculadora_pkg, v2.0 + v2.1).

Estas mismas pruebas, adaptadas, fallaban o directamente no se podian
escribir contra la v1.0 (ver tests/test_baseline_v1.py) porque el
programa no exponia un manejo de errores controlado.
"""
import pytest

from calculadora_pkg import operaciones as ops
from calculadora_pkg.validaciones import (
    ErrorDeValidacion,
    validar_numero,
    validar_entero,
)


# ---------- Pruebas funcionales ----------

def test_sumar():
    assert ops.sumar(2, 3) == 5


def test_restar():
    assert ops.restar(5, 3) == 2


def test_multiplicar():
    assert ops.multiplicar(4, 3) == 12


def test_dividir_normal():
    assert ops.dividir(10, 2) == 5


def test_potencia_resultado_correcto():
    assert ops.potencia(2, 10) == 1024


def test_potencia_coincide_con_metodo_naive():
    # Verifica que la version optimizada (binaria) da el mismo resultado
    # que la definicion matematica de potencia para varios casos.
    for base, exp in [(2, 0), (3, 1), (5, 4), (2, 15), (7, 6)]:
        assert ops.potencia(base, exp) == base ** exp


def test_factorial_casos_conocidos():
    assert ops.factorial(0) == 1
    assert ops.factorial(1) == 1
    assert ops.factorial(5) == 120


def test_factorial_negativo_lanza_error():
    with pytest.raises(ValueError):
        ops.factorial(-1)


# ---------- Pruebas de validacion (antes rompian el programa en v1.0) ----------

def test_division_por_cero_ahora_controlada():
    with pytest.raises(ErrorDeValidacion):
        ops.dividir(10, 0)


def test_potencia_exponente_negativo_controlado():
    with pytest.raises(ErrorDeValidacion):
        ops.potencia(2, -3)


def test_validar_numero_con_texto_invalido():
    with pytest.raises(ErrorDeValidacion):
        validar_numero("abc")


def test_validar_numero_con_texto_valido():
    assert validar_numero("3.5") == 3.5


def test_validar_entero_con_texto_invalido():
    with pytest.raises(ErrorDeValidacion):
        validar_entero("3.5")


def test_validar_entero_con_texto_valido():
    assert validar_entero("7") == 7
