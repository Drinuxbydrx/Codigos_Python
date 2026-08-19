from Interfaces.EstrategiaDeEnrutamiento import EstrategiaDeEnrutamiento
from Services.Peticiones import Peticiones
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib.error import HTTPError

class EstrategiaExtractorCategorias(EstrategiaDeEnrutamiento):
    def __init__(self,servicio_peticiones:Peticiones):
        super().__init__()
        self.__peticiones = servicio_peticiones

    def __extrayendo_categorias_web(self):
        print(f"1.-Extrayendo categorias de {self._datos.url}")
        try:
            html_respuesta = self.__peticiones.enviarpeticion(self._datos.url)
            html_respuesta_parseada = BeautifulSoup(html_respuesta.text,"html.parser")

            for tag in html_respuesta_parseada.find_all("a",href=True):
                if "/filter?category=" in tag["href"]:
                    nombre_categoria = tag.text.strip()
                    url_completa = urljoin(self._datos.url,tag["href"])
                    self._datos.agregar_categorias_web(nombre_categoria,url_completa)
            #print(f"Categorias Extraidas de {self._datos.url}")
            #for nombre,url in self._datos.categorias_web.items():
                        #print(f"Nombre-Categoria:{nombre} || Url:{url}")
        except HTTPError as e:
            print(f"Ocurrio un error al extraer las categorias \n Error:{e}")
        
    def correr(self):
        self.__extrayendo_categorias_web()
