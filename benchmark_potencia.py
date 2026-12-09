"""
Benchmark: compara la implementacion original de potencia() (v1.0,
bucle O(n)) contra la version optimizada (v2.0, exponenciacion
binaria O(log n)).

Se usa como evidencia cuantitativa de la Mejora 2 (optimizacion de
rendimiento) en el informe de la Practica 4.
"""
import time

import calculadora as v1
from calculadora_pkg import operaciones as v2

CASOS = [1_000, 50_000, 200_000]

print(f"{'Exponente':>12} | {'v1.0 (bucle) s':>15} | {'v2.0 (binaria) s':>17} | Mejora")
print("-" * 65)
for exponente in CASOS:
    inicio = time.perf_counter()
    v1.potencia(2, exponente)
    t_v1 = time.perf_counter() - inicio

    inicio = time.perf_counter()
    v2.potencia(2, exponente)
    t_v2 = time.perf_counter() - inicio

    factor = t_v1 / t_v2 if t_v2 > 0 else float("inf")
    print(f"{exponente:>12} | {t_v1:>15.5f} | {t_v2:>17.5f} | {factor:>6.1f}x")
