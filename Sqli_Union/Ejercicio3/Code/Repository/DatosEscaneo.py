class DatosEscaneo:

    def __init__(self):
        self.__url=""
        self.__url_a_explotar = ""
        self.__categorias_web = {}
        self.__categoria_web_es_vulnerable = False
        self.__categorias_web_vulnerables={}
        self.__columnas_detectadas = 0
        self.__inicio = 5
        self.__version_de_la_base_de_datos = ""
    @property
    def url(self):
        return self.__url
    def agregar_url(self,url):
        self.__url=url
    @property
    def url_explotar(self):
        return self.__url_a_explotar
    def agregar_url_explotar(self,url_explotar):
        self.__url_a_explotar=url_explotar
    @property
    def categorias_web(self):
        return self.__categorias_web
    def agregar_categorias_web(self,nombre,url):
        self.__categorias_web[nombre] = {
            "Url":url,
        }

    @property
    def categoria_web_es_vulnerable(self):
        return self.__categoria_web_es_vulnerable
    
    def cambiar_a_true_categoria_web(self):
        self.__categoria_web_es_vulnerable=True
    @property
    def categorias_web_vulnerables(self):
        return self.__categorias_web_vulnerables
    def agregar_categoria_web_vulnerables(self, nombre, url,vulnerable):
        self.__categorias_web_vulnerables[nombre] = {
            "Url":url,
            "Vulnerable":vulnerable,
        }
    @property
    def columnasdetectadas(self):
        return self.__columnas_detectadas
    
    def aumentar_columnas_detectadas(self):
        self.__columnas_detectadas += 1
    @property
    def inicio(self):
        return self.__inicio
    def disminuir_inicio(self):
        if self.__inicio > 0:
            self.__inicio -= 1 
    @property
    def version_de_la_base_de_datos(self):
        return self.__version_de_la_base_de_datos
    def poner_nombre_version_de_la_base_de_datos(self,nombre_version_de_la_base_de_datos ):
        self.__version_de_la_base_de_datos = nombre_version_de_la_base_de_datos   
