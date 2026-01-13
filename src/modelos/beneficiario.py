"""
Clase Beneficiario - Persona de la comunidad que recibe capacitaciones
"""


class Beneficiario:
    def __init__(self, cedula, nombre, comunidad=""):
        self.cedula = cedula
        self.nombre = nombre
        self.comunidad = comunidad

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"
