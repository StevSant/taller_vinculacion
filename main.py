"""
MANABI PROGRAMA - Sistema de Gestion Comunitaria

Uso:
    python main.py demo
    python main.py validar-correo <correo>
    python main.py validar-cedula <cedula>
    python main.py crear-carpetas <periodo>
"""

import argparse
from src.comandos import demo
from src.comandos import validar_correo
from src.comandos import validar_cedula
from src.comandos import crear_carpetas


def main():
    # Crear parser principal
    parser = argparse.ArgumentParser(
        prog="manabi", description="Sistema de Gestion Comunitaria"
    )

    # Crear subcomandos
    subparsers = parser.add_subparsers(dest="comando", help="Comandos disponibles")

    # Comando: demo
    subparsers.add_parser("demo", help="Ejecuta demostracion del sistema")

    # Comando: validar-correo
    p_correo = subparsers.add_parser("validar-correo", help="Valida un correo ULEAM")
    p_correo.add_argument("correo", help="Correo a validar")

    # Comando: validar-cedula
    p_cedula = subparsers.add_parser("validar-cedula", help="Valida una cedula")
    p_cedula.add_argument("cedula", help="Cedula a validar")

    # Comando: crear-carpetas
    p_carpetas = subparsers.add_parser(
        "crear-carpetas", help="Crea carpetas de periodo"
    )
    p_carpetas.add_argument("periodo", help="Periodo academico (ej: 2025-2)")

    # Parsear argumentos
    args = parser.parse_args()

    # Ejecutar comando correspondiente
    if args.comando == "demo":
        demo.ejecutar()
    elif args.comando == "validar-correo":
        validar_correo.ejecutar(args.correo)
    elif args.comando == "validar-cedula":
        validar_cedula.ejecutar(args.cedula)
    elif args.comando == "crear-carpetas":
        crear_carpetas.ejecutar(args.periodo)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
