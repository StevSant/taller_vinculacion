"""
Comando: validar-cedula
Valida una cedula ecuatoriana
"""

from src.validaciones import validar_cedula
from src.excepciones.cedula_invalida import CedulaInvalidaError


def ejecutar(cedula):
    """Valida si una cedula tiene 10 digitos"""
    try:
        validar_cedula(cedula)
        print(f"{cedula} - Valido")
    except CedulaInvalidaError:
        print(f"{cedula} - Invalido (debe tener 10 digitos)")
