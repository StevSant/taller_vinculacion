"""
Registro de Beneficiarios - Inscribir personas de la comunidad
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
