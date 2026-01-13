"""
Comando: crear-carpetas
Crea estructura de carpetas para un periodo academico
"""

from src.utilidades import crear_carpetas


def ejecutar(periodo):
    """Crea carpetas para organizar archivos del periodo"""
    print(f"Creando carpetas para periodo {periodo}:")
    crear_carpetas(periodo)
