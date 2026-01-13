"""
Control de Asistencia - Registrar horas de vinculación
"""

from src.validaciones import validar_correo, validar_horas
from src.modelos.estudiante import Estudiante


class ControlAsistencia:
    def __init__(self):
        self.estudiantes = {}

    def registrar(self, codigo, nombre, correo=""):
        if correo:
            validar_correo(correo)
        est = Estudiante(codigo, nombre, correo)
        self.estudiantes[codigo] = est
        return est

    def agregar_horas(self, codigo, horas, actividad=""):
        validar_horas(horas)
        self.estudiantes[codigo].agregar_horas(float(horas))

    def ver_progreso(self, codigo):
        est = self.estudiantes[codigo]
        porcentaje = min(100, (est.horas / 48) * 100)
        barra = "█" * int(porcentaje / 10) + "░" * (10 - int(porcentaje / 10))
        return f"{est.nombre}\n{barra} {porcentaje:.0f}% ({est.horas}/48 horas)"
