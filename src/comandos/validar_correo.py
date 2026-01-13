"""
Comando: validar-correo
Valida un correo institucional ULEAM
"""

from src.validaciones import validar_correo
from src.excepciones.correo_invalido import CorreoInvalidoError


def ejecutar(correo):
    """Valida si un correo es institucional (@live.uleam.edu.ec)"""
    try:
        validar_correo(correo)
        print(f"{correo} - Valido")
    except CorreoInvalidoError:
        print(f"{correo} - Invalido (debe ser @live.uleam.edu.ec)")
