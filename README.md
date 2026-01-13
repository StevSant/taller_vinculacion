# Manabi Programa

Sistema de Gestion Comunitaria

**Tema:** Desarrollo de Aplicaciones Robustas y Escalables con Python

## Que aprenderas

| Fase | Tema | Contenido |
|------|------|-----------|
| 1 | Estructuracion | Organizar codigo en carpetas |
| 2 | Robustez | Validar datos con regex y try-except |
| 3 | Automatizacion | Usar librerias os y argparse |

## Ejecutar

```bash
python main.py
```

## Estructura del Proyecto

```
vinculacion_taller/
|
├── main.py                        <- Punto de entrada
|
└── src/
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

## Creditos

Universidad Laica Eloy Alfaro de Manabi (ULEAM)
Programa de Vinculacion con la Sociedad
