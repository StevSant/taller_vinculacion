"""
Error cuando el correo no es de ULEAM (@live.uleam.edu.ec)
"""


class CorreoInvalidoError(Exception):
    def __init__(self, correo):
        super().__init__(f"Correo inválido: {correo}. Debe ser @live.uleam.edu.ec")
