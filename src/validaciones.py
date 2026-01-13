"""
Funciones de validación usando expresiones regulares (regex).

REGEX = Patrones para verificar formato de texto.
Librería 're' viene incluida en Python.
"""

import re
from src.excepciones.correo_invalido import CorreoInvalidoError
from src.excepciones.cedula_invalida import CedulaInvalidaError
from src.excepciones.horas_invalidas import HorasInvalidasError


def validar_correo(correo):
    """Verifica que el correo termine en @live.uleam.edu.ec"""
    patron = r"^[\w.+-]+@live\.uleam\.edu\.ec$"
    if not re.match(patron, correo, re.IGNORECASE):
        raise CorreoInvalidoError(correo)
    return True


def validar_cedula(cedula):
    """Verifica que la cédula tenga 10 dígitos"""
    if not re.match(r"^\d{10}$", cedula):
        raise CedulaInvalidaError(cedula)
    return True


def validar_horas(horas):
    """Verifica que las horas estén entre 0 y 48"""
    try:
        h = float(horas)
        if h < 0 or h > 48:
            raise HorasInvalidasError(horas)
        return True
    except ValueError:
        raise HorasInvalidasError(horas)
