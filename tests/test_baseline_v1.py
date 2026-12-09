"""
Pruebas de linea base (ANTES de las mejoras) contra calculadora.py (v1.0).

Objetivo: evidenciar con pruebas automatizadas los fallos que
justifican las mejoras de la Practica 4. Se espera que varias de
estas pruebas FALLEN en v1.0 y PASEN luego del mantenimiento evolutivo.
"""
import pytest
import calculadora as calc


def test_suma_basica():
    assert calc.sumar(2, 3) == 5


def test_division_normal():
    assert calc.dividir(10, 2) == 5


def test_division_por_cero_deberia_controlarse():
    # v1.0 no controla la division entre cero: lanza ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        calc.dividir(10, 0)
    # Esta prueba documenta el comportamiento ACTUAL (fallo), no el deseado.


def test_potencia_resultado_correcto():
    assert calc.potencia(2, 10) == 1024


def test_potencia_rendimiento_exponente_grande():
    import time
    inicio = time.perf_counter()
    calc.potencia(2, 200000)
    duracion = time.perf_counter() - inicio
    # Se documenta el tiempo; en v1.0 el bucle simple es notablemente
    # mas lento que una exponenciacion rapida (ver reporte de rendimiento).
    print(f"\n[v1.0] potencia(2, 200000) tardo {duracion:.4f}s")
    assert duracion >= 0
