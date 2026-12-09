# CHANGELOG - Calculadora Evolutiva

## v1.0 - Version inicial (Practica 3)
Sistema base de consola: sumar, restar, multiplicar, dividir, potencia.
Sin validaciones de entrada ni manejo de errores. Codigo duplicado en
la lectura de operandos. Potencia calculada con bucle simple (O(n)).

## v2.0 - Mejora 1: Refactorizacion de modulos y validaciones
- Se separa el codigo en 3 modulos: operaciones.py, validaciones.py, cli.py.
- Se elimina el codigo duplicado de lectura de operandos.
- Se agregan validaciones de entrada (numeros/enteros) y control de
  division entre cero mediante la excepcion ErrorDeValidacion.

## v2.1 - Mejora 2: Optimizacion de rendimiento
- potencia() pasa de O(n) (bucle) a O(log n) (exponenciacion binaria).
- Se agrega factorial() con cache (functools.lru_cache).
- Benchmark (benchmark_potencia.py): hasta 578x mas rapido con
  exponente = 200000.

## v2.2 - Pruebas de software
- Suite de pruebas funcionales y de validacion con pytest
  (tests/test_operaciones_v2.py): 14 pruebas, 100% exitosas.
- Pruebas de linea base contra v1.0 (tests/test_baseline_v1.py) que
  documentan el comportamiento original (division entre cero sin
  controlar, rendimiento de potencia).
