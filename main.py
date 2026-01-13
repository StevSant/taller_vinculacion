"""
MANABI PROGRAMA - Sistema de Gestion Comunitaria
Ejecutar: python main.py
"""

from src.registro import RegistroBeneficiarios
from src.asistencia import ControlAsistencia
from src.validaciones import validar_correo, validar_cedula
from src.utilidades import crear_carpetas
from src.excepciones.correo_invalido import CorreoInvalidoError
from src.excepciones.cedula_invalida import CedulaInvalidaError


def demo():
    print("\nMANABI PROGRAMA - DEMOSTRACION\n")

    # PARTE 1: Registro de Beneficiarios
    print("PARTE 1: REGISTRO DE BENEFICIARIOS")
    print("-" * 40)

    registro = RegistroBeneficiarios()
    registro.inscribir("1311234567", "Maria Garcia", "San Mateo")
    registro.inscribir("1312345678", "Juan Perez", "Tarqui")

    print(f"Total inscritos: {registro.total()}\n")

    # PARTE 2: Control de Horas
    print("PARTE 2: CONTROL DE HORAS")
    print("-" * 40)

    control = ControlAsistencia()
    control.registrar("E001", "Bryan Garcia", "bryan@live.uleam.edu.ec")
    control.agregar_horas("E001", 20)

    print(control.ver_progreso("E001"))
    print()

    # PARTE 3: Validaciones con REGEX
    print("PARTE 3: VALIDACIONES CON REGEX")
    print("-" * 40)

    # Correo valido
    try:
        validar_correo("bryan@live.uleam.edu.ec")
        print("bryan@live.uleam.edu.ec - Valido")
    except CorreoInvalidoError as e:
        print(f"Error: {e}")

    # Correo invalido
    try:
        validar_correo("bryan@gmail.com")
        print("bryan@gmail.com - Valido")
    except CorreoInvalidoError:
        print("bryan@gmail.com - No es @live.uleam.edu.ec")

    print()

    # PARTE 4: Try-Except
    print("PARTE 4: MANEJO DE ERRORES (TRY-EXCEPT)")
    print("-" * 40)

    try:
        control.agregar_horas("E001", -5)
    except Exception as e:
        print(f"Error capturado: {e}")
        print("El programa no se cayo\n")

    # PARTE 5: Libreria OS
    print("PARTE 5: CREAR CARPETAS CON OS")
    print("-" * 40)
    crear_carpetas("2025-2")

    print("\nDemo completada")


if __name__ == "__main__":
    demo()
