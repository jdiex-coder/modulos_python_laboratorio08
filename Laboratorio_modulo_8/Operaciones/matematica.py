"""
Módulo de operaciones matemáticas básicas.
Contiene funciones para realizar suma, resta, multiplicación y división.
"""
def suma(a, b):
    return a + b


def resta(a, b):
    return a - b


def multiplicacion(a, b):
    return a * b


def division(a, b):
    if b == 0:
        raise ValueError("Error: No es posible dividir entre cero.")
    return a / b