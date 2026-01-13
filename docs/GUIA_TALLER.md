# GUIA DEL TALLER - Paso a Paso

Desarrollo de Aplicaciones Robustas y Escalables con Python

## Objetivo

Aprender a crear aplicaciones profesionales en Python aplicando:

- Estructuracion modular (carpetas)
- Validacion de datos (regex)
- Manejo de errores (try-except)
- Automatizacion (os, argparse)

# FASE 1: ESTRUCTURACION

## Por que no escribir todo en un solo archivo?

Mal: Todo en programa.py (500+ lineas)
Bien: Codigo separado en carpetas y archivos pequenos

## Paso 1.1: Crear la estructura de carpetas

```
mi_proyecto/
├── main.py
└── src/
    ├── comandos/
    ├── excepciones/
    ├── modelos/
```

Comando en terminal:

```bash
mkdir src
mkdir src/comandos
mkdir src/excepciones
mkdir src/modelos
```

## Paso 1.2: Crear los archivos __init__.py

Cada carpeta necesita un __init__.py para ser un "paquete" de Python.

Archivo: src/__init__.py

```python
# Este archivo puede estar vacio
```

Archivo: src/comandos/__init__.py

```python
# Este archivo puede estar vacio
```

Archivo: src/excepciones/__init__.py

```python
# Este archivo puede estar vacio
```

Archivo: src/modelos/__init__.py

```python
# Este archivo puede estar vacio
```

## Paso 1.3: Crear la clase Beneficiario

Archivo: src/modelos/beneficiario.py

```python
"""
Clase Beneficiario - Persona que recibe capacitaciones
"""

class Beneficiario:
    def __init__(self, cedula, nombre, comunidad=""):
        self.cedula = cedula
        self.nombre = nombre
        self.comunidad = comunidad

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"
```

## Paso 1.4: Crear la clase Estudiante

Archivo: src/modelos/estudiante.py

```python
"""
Clase Estudiante - Estudiante que cumple 48 horas
"""

class Estudiante:
    def __init__(self, codigo, nombre, correo=""):
        self.codigo = codigo
        self.nombre = nombre
        self.correo = correo
        self.horas = 0

    def agregar_horas(self, cantidad):
        self.horas += cantidad

    def completado(self):
        return self.horas >= 48
```

# FASE 2: ROBUSTEZ (Validaciones y Errores)

## Paso 2.1: Crear excepciones personalizadas

Que es una excepcion?
Es un error que podemos "lanzar" cuando algo sale mal.

Archivo: src/excepciones/correo_invalido.py

```python
"""
Error cuando el correo no es de ULEAM
"""

class CorreoInvalidoError(Exception):
    def __init__(self, correo):
        super().__init__(f"Correo invalido: {correo}")
```

Archivo: src/excepciones/cedula_invalida.py

```python
"""
Error cuando la cedula no tiene 10 digitos
"""

class CedulaInvalidaError(Exception):
    def __init__(self, cedula):
        super().__init__(f"Cedula invalida: {cedula}")
```

Archivo: src/excepciones/horas_invalidas.py

```python
"""
Error cuando las horas son negativas
"""

class HorasInvalidasError(Exception):
    def __init__(self, horas):
        super().__init__(f"Horas invalidas: {horas}")
```

## Paso 2.2: Crear validaciones con REGEX

Que es REGEX?
Es un "patron" para verificar si un texto tiene el formato correcto.

Archivo: src/validaciones.py

```python
"""
Validaciones usando expresiones regulares
"""

import re
from src.excepciones.correo_invalido import CorreoInvalidoError
from src.excepciones.cedula_invalida import CedulaInvalidaError
from src.excepciones.horas_invalidas import HorasInvalidasError


def validar_correo(correo):
    """Verifica que termine en @live.uleam.edu.ec"""
    patron = r"@live\.uleam\.edu\.ec$"
    if not re.search(patron, correo):
        raise CorreoInvalidoError(correo)
    return True


def validar_cedula(cedula):
    """Verifica que tenga 10 digitos"""
    if not re.match(r"^\d{10}$", cedula):
        raise CedulaInvalidaError(cedula)
    return True


def validar_horas(horas):
    """Verifica que este entre 0 y 48"""
    try:
        h = float(horas)
        if h < 0 or h > 48:
            raise HorasInvalidasError(horas)
    except ValueError:
        raise HorasInvalidasError(horas)
    return True
```

## Paso 2.3: Usar TRY-EXCEPT

Que es try-except?
Permite "atrapar" errores para que el programa no se caiga.

Ejemplo:

```python
from src.validaciones import validar_correo
from src.excepciones.correo_invalido import CorreoInvalidoError

# Sin try-except: el programa se cae
validar_correo("correo@gmail.com")  # ERROR!

# Con try-except: el programa continua
try:
    validar_correo("correo@gmail.com")
except CorreoInvalidoError as e:
    print(f"Error: {e}")
    # El programa sigue funcionando
```

# FASE 3: AUTOMATIZACION

## Paso 3.1: Usar la libreria OS

Que es OS?
Permite crear carpetas y trabajar con el sistema de archivos.

Archivo: src/utilidades.py

```python
"""
Utilidades - Crear carpetas automaticamente
"""

import os


def crear_carpetas(periodo):
    """Crea carpetas para un periodo academico"""
    for carpeta in ["beneficiarios", "asistencia", "evidencias"]:
        ruta = os.path.join("reportes", periodo, carpeta)
        os.makedirs(ruta, exist_ok=True)
        print(f"Creada: {ruta}")
```

Uso:

```python
from src.utilidades import crear_carpetas

crear_carpetas("2025-2")
# Crea:
# reportes/2025-2/beneficiarios/
# reportes/2025-2/asistencia/
# reportes/2025-2/evidencias/
```

## Paso 3.2: Crear el registro de beneficiarios

Archivo: src/registro.py

```python
"""
Registro de Beneficiarios
"""

from src.validaciones import validar_cedula
from src.modelos.beneficiario import Beneficiario


class RegistroBeneficiarios:
    def __init__(self):
        self.lista = {}

    def inscribir(self, cedula, nombre, comunidad=""):
        validar_cedula(cedula)
        persona = Beneficiario(cedula, nombre, comunidad)
        self.lista[cedula] = persona
        return persona

    def total(self):
        return len(self.lista)
```

## Paso 3.3: Crear el control de asistencia

Archivo: src/asistencia.py

```python
"""
Control de Asistencia
"""

from src.validaciones import validar_correo, validar_horas
from src.modelos.estudiante import Estudiante


class ControlAsistencia:
    def __init__(self):
        self.estudiantes = {}

    def registrar(self, codigo, nombre, correo=""):
        if correo:
            validar_correo(correo)
        est = Estudiante(codigo, nombre, correo)
        self.estudiantes[codigo] = est
        return est

    def agregar_horas(self, codigo, horas):
        validar_horas(horas)
        self.estudiantes[codigo].agregar_horas(float(horas))
```

## Paso 3.4: Crear los comandos CLI

Cada comando va en su propio archivo dentro de src/comandos/.

Archivo: src/comandos/demo.py

```python
"""
Comando: demo
"""

from src.registro import RegistroBeneficiarios
from src.asistencia import ControlAsistencia
from src.utilidades import crear_carpetas


def ejecutar():
    print("MANABI PROGRAMA - DEMOSTRACION\n")

    registro = RegistroBeneficiarios()
    registro.inscribir("1312345678", "Maria Garcia")
    print(f"Beneficiarios: {registro.total()}")

    control = ControlAsistencia()
    control.registrar("E001", "Bryan", "bryan@live.uleam.edu.ec")
    control.agregar_horas("E001", 20)

    crear_carpetas("2025-2")
```

Archivo: src/comandos/validar_correo.py

```python
"""
Comando: validar-correo
"""

from src.validaciones import validar_correo
from src.excepciones.correo_invalido import CorreoInvalidoError


def ejecutar(correo):
    try:
        validar_correo(correo)
        print(f"{correo} - Valido")
    except CorreoInvalidoError:
        print(f"{correo} - Invalido")
```

Archivo: src/comandos/validar_cedula.py

```python
"""
Comando: validar-cedula
"""

from src.validaciones import validar_cedula
from src.excepciones.cedula_invalida import CedulaInvalidaError


def ejecutar(cedula):
    try:
        validar_cedula(cedula)
        print(f"{cedula} - Valido")
    except CedulaInvalidaError:
        print(f"{cedula} - Invalido")
```

Archivo: src/comandos/crear_carpetas.py

```python
"""
Comando: crear-carpetas
"""

from src.utilidades import crear_carpetas


def ejecutar(periodo):
    print(f"Creando carpetas para {periodo}:")
    crear_carpetas(periodo)
```

## Paso 3.5: Crear el archivo principal con argparse

Que es argparse?
Permite crear comandos para usar el programa desde la terminal.

Archivo: main.py

```python
"""
Archivo principal - Comandos CLI con argparse
"""

import argparse
from src.comandos import demo
from src.comandos import validar_correo
from src.comandos import validar_cedula
from src.comandos import crear_carpetas


def main():
    parser = argparse.ArgumentParser(
        prog="manabi",
        description="Sistema de Gestion Comunitaria"
    )

    subparsers = parser.add_subparsers(dest="comando")

    # Comando: demo
    subparsers.add_parser("demo")

    # Comando: validar-correo
    p_correo = subparsers.add_parser("validar-correo")
    p_correo.add_argument("correo")

    # Comando: validar-cedula
    p_cedula = subparsers.add_parser("validar-cedula")
    p_cedula.add_argument("cedula")

    # Comando: crear-carpetas
    p_carpetas = subparsers.add_parser("crear-carpetas")
    p_carpetas.add_argument("periodo")

    args = parser.parse_args()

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
```

Uso desde terminal:

```bash
python main.py demo
python main.py validar-correo bryan@live.uleam.edu.ec
python main.py validar-cedula 1312345678
python main.py crear-carpetas 2025-2
```

# RESUMEN

| Fase | Que aprendiste |
|------|----------------|
| 1 | Organizar codigo en carpetas (src/) |
| 2 | Validar con regex y manejar errores con try-except |
| 3 | Automatizar con os y argparse |

## Ejercicios Propuestos

1. Agrega una validacion para el numero de telefono (10 digitos)
2. Crea una excepcion TelefonoInvalidoError
3. Modifica el registro para incluir telefono del beneficiario

## Documentacion

- Expresiones Regulares: <https://docs.python.org/3/library/re.html>
- Libreria OS: <https://docs.python.org/3/library/os.html>
- Excepciones: <https://docs.python.org/3/tutorial/errors.html>
