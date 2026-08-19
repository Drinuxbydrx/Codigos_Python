from Interfaces.EstrategiaDeEnrutamiento import EstrategiaDeEnrutamiento
from Services.Peticiones import Peticiones
from urllib.error import HTTPError

class EstrategiaAuditandolasCategorias(EstrategiaDeEnrutamiento):
    def __init__(self,servicio_peticiones:Peticiones):
        super().__init__()
        self.__peticiones=servicio_peticiones
    def __auditandolascatgorias(self):
        try:
            print(f"2.-Auditando todas las categorias encontradas de la pagina {self._datos.url}")
            for nombre_categoria_encontrada, url in self._datos.categorias_web.items():
                url_web = url['Url']
                
                url_maliciosa = url_web+"'"
                nombre_categoria = nombre_categoria_encontrada
                respuesta=self.__peticiones.enviarpeticion(url_maliciosa)
                if respuesta.status_code == 500 :
                    self._datos.cambiar_a_true_categoria_web()
                    es_vulnerable = self._datos.categoria_web_es_vulnerable
                    self._datos.agregar_categoria_web_vulnerables(nombre_categoria,url_maliciosa,es_vulnerable)
            #print(f"\n\t\t\tCategorias Vulnerables {self._datos.url}")
            #for nombre,url in self._datos.categorias_web_vulnerables.items():
                        #print(f"Nombre-Categoria:{nombre} || Url:{url}")            
        except HTTPError as e:
            print(f"Ocurrio un problema al auditar las categorias \n Error:{e}")
    def correr(self):
         self.__auditandolascatgorias()
