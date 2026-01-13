"""
Error cuando las horas son negativas o mayores a 48
"""


class HorasInvalidasError(Exception):
    def __init__(self, horas):
        super().__init__(f"Horas inválidas: {horas}. Deben ser entre 0 y 48")
