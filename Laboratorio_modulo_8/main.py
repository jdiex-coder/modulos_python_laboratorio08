"""
Archivo principal del proyecto.
Demuestra el uso de módulos, paquetes y namespaces en Python.
"""

# Importación completa de módulos del paquete
from Operaciones import matematica
from Operaciones import geometria

# Importación con alias (para exploración de namespaces)
import Operaciones.matematica as mat
import Operaciones.geometria as geo


def mostrar_resultado(descripcion, valor):
    """Imprime un resultado con su descripción de forma legible."""
    print(f"  {descripcion}: {valor}")


def seccion(titulo):
    """Imprime un separador visual para organizar la salida."""
    print(f"\n{'='*45}")
    print(f"  {titulo}")
    print(f"{'='*45}")

# SECCIÓN 1: Uso de operaciones matemáticas
seccion("OPERACIONES MATEMÁTICAS")

try:
    mostrar_resultado("Suma       (8 + 3)", matematica.suma(8, 3))
    mostrar_resultado("Resta      (10 - 4)", matematica.resta(10, 4))
    mostrar_resultado("Multiplic. (6 * 7)", matematica.multiplicacion(6, 7))
    mostrar_resultado("División   (15 / 3)", matematica.division(15, 3))
    mostrar_resultado("División   (9 / 0)", matematica.division(9, 0))  # Provocará error
except ValueError as e:
    print(f"  [!] {e}")

# SECCIÓN 2: Uso de operaciones geométricas
seccion("OPERACIONES GEOMÉTRICAS")

try:
    mostrar_resultado("Área círculo       (r=5)", geometria.area_circulo(5))
    mostrar_resultado("Perímetro círculo  (r=5)", geometria.perimetro_circulo(5))
    mostrar_resultado("Área rectángulo    (b=10, h=4)", geometria.area_rectangulo(10, 4))
    mostrar_resultado("Perímetro rectáng. (b=10, h=4)", geometria.perimetro_rectangulo(10, 4))
    mostrar_resultado("Área círculo       (r=-3)", geometria.area_circulo(-3))  # Provocará error
except ValueError as e:
    print(f"  [!] {e}")

# SECCIÓN 3: Exploración de Namespaces (con alias)
seccion("EXPLORACIÓN DE NAMESPACES (con alias)")

print(f"  mat.multiplicacion(10, 5) = {mat.multiplicacion(10, 5)}")
print(f"  mat.division(10, 5)       = {mat.division(10, 5)}")
print(f"  geo.area_rectangulo(10, 5)      = {geo.area_rectangulo(10, 5)}")
print(f"  geo.perimetro_rectangulo(10, 5) = {geo.perimetro_rectangulo(10, 5)}")