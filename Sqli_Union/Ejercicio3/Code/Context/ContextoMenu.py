from Repository.DatosEscaneo import DatosEscaneo
from Interfaces.EstrategiaDeEnrutamiento import EstrategiaDeEnrutamiento

class ContextoMenu:

    def __init__(self, url: str):
        self.__datos = DatosEscaneo()
        self.__datos.agregar_url(url)

        self.__estrategia: EstrategiaDeEnrutamiento

    def setestrategia(self,estrategia:EstrategiaDeEnrutamiento):
        self.__estrategia = estrategia
        self.__estrategia.agregardatos(self.__datos)

    def correr_estrategia(self):
        if self.__estrategia:
            self.__estrategia.correr()