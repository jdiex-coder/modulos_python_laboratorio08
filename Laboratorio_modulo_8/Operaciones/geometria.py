"""
Módulo de cálculos geométricos.
Contiene funciones para calcular áreas y perímetros de figuras básicas.
"""

import math

def area_circulo(radio):
    if radio < 0:
        raise ValueError("Error: El radio no puede ser un valor negativo.")
    return math.pi * radio ** 2


def perimetro_circulo(radio):
    if radio < 0:
        raise ValueError("Error: El radio no puede ser un valor negativo.")
    return 2 * math.pi * radio


def area_rectangulo(base, altura):
    if base < 0 or altura < 0:
        raise ValueError("Error: La base y la altura deben ser valores positivos.")
    return base * altura


def perimetro_rectangulo(base, altura):
    if base < 0 or altura < 0:
        raise ValueError("Error: La base y la altura deben ser valores positivos.")
    return 2 * (base + altura)