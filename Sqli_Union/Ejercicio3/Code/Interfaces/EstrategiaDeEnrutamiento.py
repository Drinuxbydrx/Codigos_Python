from abc import ABC,abstractmethod
from Repository.DatosEscaneo import DatosEscaneo
class EstrategiaDeEnrutamiento(ABC) :
    @abstractmethod
    def __init__(self):
        self._datos = None
    def agregardatos(self,datos:DatosEscaneo):
        self._datos=datos
    def correr(self) :
        pass