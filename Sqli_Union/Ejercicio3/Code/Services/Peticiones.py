import requests

class Peticiones:
    def __init__(self):
        self.__peticion_get = requests.Response()
    def enviarpeticion(self,url):
        try:
            self.__peticion_get=requests.get(url)
            return self.__peticion_get
        except requests.exceptions.RequestException as e:
            print(f"Ocurrio un error al realizar la peticion get \n Error:{e}")