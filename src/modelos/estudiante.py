"""
Clase Estudiante - Estudiante de vinculación que cumple 48 horas
"""


class Estudiante:
    def __init__(self, codigo, nombre, correo=""):
        self.codigo = codigo
        self.nombre = nombre
        self.correo = correo
        self.horas = 0

    def agregar_horas(self, cantidad):
        self.horas += cantidad

    def completado(self):
        return self.horas >= 48

    def __str__(self):
        return f"{self.nombre}: {self.horas}/48 horas"
