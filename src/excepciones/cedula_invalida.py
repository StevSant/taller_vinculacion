"""
Error cuando la cédula no tiene 10 dígitos
"""


class CedulaInvalidaError(Exception):
    def __init__(self, cedula):
        super().__init__(f"Cédula inválida: {cedula}. Debe tener 10 dígitos")
