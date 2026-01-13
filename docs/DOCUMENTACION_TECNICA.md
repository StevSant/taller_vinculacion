# DOCUMENTACION TECNICA

Sistema de Gestion Comunitaria - Manabi Programa

## Informacion General

| Campo | Valor |
|-------|-------|
| Nombre | Manabi Programa |
| Version | 1.0.0 |
| Python | 3.10+ |
| Dependencias | Ninguna (solo libreria estandar) |


## Arquitectura

El proyecto sigue una arquitectura modular con separacion de responsabilidades:

```
src/
├── comandos/        -> Capa de comandos CLI
├── excepciones/     -> Capa de errores
├── modelos/         -> Capa de datos
├── validaciones.py  -> Capa de validacion
├── registro.py      -> Capa de negocio
├── asistencia.py    -> Capa de negocio
└── utilidades.py    -> Capa de utilidades
```


## Modulos

### comandos/

Contiene los comandos ejecutables desde la terminal.

| Archivo | Funcion | Descripcion |
|---------|---------|-------------|
| demo.py | ejecutar() | Ejecuta demostracion completa |
| validar_correo.py | ejecutar(correo) | Valida correo ULEAM |
| validar_cedula.py | ejecutar(cedula) | Valida cedula ecuatoriana |
| crear_carpetas.py | ejecutar(periodo) | Crea carpetas del periodo |


### excepciones/

Contiene las clases de error personalizadas.

| Archivo | Clase | Descripcion |
|---------|-------|-------------|
| correo_invalido.py | CorreoInvalidoError | Correo no es @live.uleam.edu.ec |
| cedula_invalida.py | CedulaInvalidaError | Cedula no tiene 10 digitos |
| horas_invalidas.py | HorasInvalidasError | Horas fuera del rango 0-48 |


### modelos/

Contiene las clases de datos (entidades).

| Archivo | Clase | Atributos |
|---------|-------|-----------|
| beneficiario.py | Beneficiario | cedula, nombre, comunidad |
| estudiante.py | Estudiante | codigo, nombre, correo, horas |


### validaciones.py

Funciones de validacion usando expresiones regulares.

| Funcion | Parametro | Validacion |
|---------|-----------|------------|
| validar_correo(correo) | str | Termina en @live.uleam.edu.ec |
| validar_cedula(cedula) | str | Exactamente 10 digitos numericos |
| validar_horas(horas) | int/float | Valor entre 0 y 48 |


### registro.py

Clase para gestionar beneficiarios.

```
RegistroBeneficiarios
├── __init__()           -> Inicializa lista vacia
├── inscribir(cedula, nombre, comunidad) -> Agrega beneficiario
└── total()              -> Retorna cantidad de inscritos
```


### asistencia.py

Clase para gestionar horas de vinculacion.

```
ControlAsistencia
├── __init__()           -> Inicializa diccionario vacio
├── registrar(codigo, nombre, correo) -> Agrega estudiante
├── agregar_horas(codigo, horas) -> Suma horas al estudiante
└── ver_progreso(codigo) -> Muestra barra de progreso
```


### utilidades.py

Funciones de automatizacion con libreria os.

| Funcion | Parametro | Accion |
|---------|-----------|--------|
| crear_carpetas(periodo) | str | Crea estructura de carpetas |

Estructura generada:
```
reportes/
└── {periodo}/
    ├── beneficiarios/
    ├── asistencia/
    └── evidencias/
```


## Expresiones Regulares Utilizadas

| Patron | Significado | Uso |
|--------|-------------|-----|
| `@live\.uleam\.edu\.ec$` | Termina en @live.uleam.edu.ec | Validar correo |
| `^\d{10}$` | Exactamente 10 digitos | Validar cedula |

Explicacion de simbolos:
- `^` = inicio del texto
- `$` = fin del texto
- `\d` = un digito (0-9)
- `{10}` = exactamente 10 veces
- `\.` = punto literal (el punto solo significa "cualquier caracter")


## Manejo de Errores

El sistema usa bloques try-except para capturar errores:

```python
try:
    validar_correo(correo)
except CorreoInvalidoError as e:
    print(f"Error: {e}")
```

Flujo de errores:
1. Funcion de validacion detecta dato invalido
2. Lanza excepcion personalizada
3. Codigo llamador captura con try-except
4. Muestra mensaje amigable al usuario


## Uso de Libreria OS

Funciones utilizadas:

| Funcion | Descripcion |
|---------|-------------|
| os.path.join(a, b, c) | Une partes de una ruta |
| os.makedirs(ruta, exist_ok=True) | Crea carpetas recursivamente |

El parametro `exist_ok=True` evita errores si la carpeta ya existe.


## Ejecucion

Comandos disponibles:

```bash
python main.py demo                              # Demostracion completa
python main.py validar-correo <correo>           # Validar correo
python main.py validar-cedula <cedula>           # Validar cedula
python main.py crear-carpetas <periodo>          # Crear carpetas
python main.py --help                            # Ver ayuda
```

El archivo main.py usa argparse para gestionar los comandos.
Cada comando llama a su archivo correspondiente en src/comandos/.


## Uso de Argparse

Funciones utilizadas:

| Funcion | Descripcion |
|---------|-------------|
| ArgumentParser() | Crea el parser principal |
| add_subparsers() | Permite crear subcomandos |
| add_argument() | Define argumentos para un comando |
| parse_args() | Lee los argumentos de la terminal |

Ejemplo:

```python
parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers(dest="comando")
p_correo = subparsers.add_parser("validar-correo")
p_correo.add_argument("correo")
args = parser.parse_args()
```


## Pruebas Manuales

Desde terminal:

```bash
python main.py validar-correo test@live.uleam.edu.ec   # Valido
python main.py validar-correo test@gmail.com           # Invalido
python main.py validar-cedula 1312345678               # Valido
python main.py validar-cedula 123                      # Invalido
```

Desde codigo Python:

Validar correo:
```python
from src.validaciones import validar_correo
validar_correo("test@live.uleam.edu.ec")  # OK
validar_correo("test@gmail.com")          # Error
```

Validar cedula:
```python
from src.validaciones import validar_cedula
validar_cedula("1312345678")  # OK
validar_cedula("123")         # Error
```

Validar horas:
```python
from src.validaciones import validar_horas
validar_horas(20)   # OK
validar_horas(-5)   # Error
validar_horas(100)  # Error
```


## Extensibilidad

Para agregar nuevas validaciones:

1. Crear excepcion en src/excepciones/
2. Agregar funcion en src/validaciones.py
3. Usar en los modulos que lo requieran

Ejemplo para telefono:
```python
# src/excepciones/telefono_invalido.py
class TelefonoInvalidoError(Exception):
    def __init__(self, telefono):
        super().__init__(f"Telefono invalido: {telefono}")

# src/validaciones.py
def validar_telefono(telefono):
    if not re.match(r"^\d{10}$", telefono):
        raise TelefonoInvalidoError(telefono)
    return True
```

Para agregar nuevos comandos:

1. Crear archivo en src/comandos/ con funcion ejecutar()
2. Importar en main.py
3. Agregar subparser en main()

Ejemplo:
```python
# src/comandos/listar.py
def ejecutar():
    print("Lista de beneficiarios...")

# main.py
from src.comandos import listar
subparsers.add_parser("listar")
if args.comando == "listar":
    listar.ejecutar()
```
