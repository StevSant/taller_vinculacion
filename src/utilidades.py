"""
Utilidades - Crear carpetas automaticamente con libreria os
"""

import os


def crear_carpetas(periodo):
    """Crea carpetas para un periodo academico"""
    for carpeta in ["beneficiarios", "asistencia", "evidencias"]:
        ruta = os.path.join("reportes", periodo, carpeta)
        os.makedirs(ruta, exist_ok=True)
        print(f"Creada: {ruta}")
