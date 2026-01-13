# Manabi Programa

Sistema de Gestion Comunitaria

**Tema:** Desarrollo de Aplicaciones Robustas y Escalables con Python

## Requisitos

- Python 3.10 o superior
- [uv](https://docs.astral.sh/uv/) (gestor de paquetes)

## Instalación

1. **Instalar uv** (si no lo tienes)

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux/Mac
curl -LsSf https://astral.sh/uv/install.sh | sh
```

1. **Clonar el repositorio**

```bash
git clone https://github.com/StevSant/taller_vinculacion.git
cd taller_vinculacion
```

1. **Instalar dependencias**

```bash
uv sync
```

## Ejecución

Ejecutar el programa principal:

```bash
uv run python main.py demo
```

O directamente:

```bash
uv run manabi-programa demo
```

## Que aprenderas

| Fase | Tema | Contenido |
|------|------|-----------|
| 1 | Estructuracion | Organizar codigo en carpetas |
| 2 | Robustez | Validar datos con regex y try-except |
| 3 | Automatizacion | Usar librerias os y argparse |

## Ejecutar

```bash
python main.py demo
```

## Comandos Disponibles

| Comando | Descripcion |
|---------|-------------|
| `python main.py demo` | Ejecuta demostracion completa |
| `python main.py validar-correo <correo>` | Valida un correo ULEAM |
| `python main.py validar-cedula <cedula>` | Valida una cedula |
| `python main.py crear-carpetas <periodo>` | Crea carpetas del periodo |

## Estructura del Proyecto

```
vinculacion_taller/
|
├── main.py                        <- Punto de entrada (argparse)
|
└── src/
    ├── comandos/                  <- Comandos CLI
    |   ├── demo.py
    |   ├── validar_correo.py
    |   ├── validar_cedula.py
    |   └── crear_carpetas.py
    |
    ├── excepciones/               <- Errores personalizados
    |   ├── correo_invalido.py
    |   ├── cedula_invalida.py
    |   └── horas_invalidas.py
    |
    ├── modelos/                   <- Clases de datos
    |   ├── beneficiario.py
    |   └── estudiante.py
    |
    ├── validaciones.py            <- Regex
    ├── registro.py                <- Inscribir beneficiarios
    ├── asistencia.py              <- Control de 48 horas
    └── utilidades.py              <- Crear carpetas con os
```

## Conceptos Clave

### Expresiones Regulares (REGEX)

Un patron para verificar formato de texto.

```python
import re

patron = r"@live\.uleam\.edu\.ec$"
if re.match(patron, correo):
    print("Correo valido")
```

### Try-Except

Atrapar errores para que el programa no se caiga.

```python
try:
    resultado = 10 / 0
except:
    print("Error capturado")
```

### Libreria OS

Crear carpetas y trabajar con archivos.

```python
import os
os.makedirs("carpeta/subcarpeta", exist_ok=True)
```

### Argparse

Crear comandos para la terminal.

```python
import argparse
parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers(dest="comando")
subparsers.add_parser("demo")
```

## Creditos

Universidad Laica Eloy Alfaro de Manabi (ULEAM)
Programa de Vinculacion con la Sociedad
