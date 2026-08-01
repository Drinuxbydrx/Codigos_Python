from Clases.Peticiones import Peticiones

from Clases.VerificarRedireccion import VerificarRedireccion 


if __name__ == "__main__":


    peticion = Peticiones("https://0a0b00d503e4590180110d10002500fa.web-security-academy.net/login")
    respuesta = peticion.realizarPeticion()
    verificar = VerificarRedireccion()
    verificarredireccion = verificar.verificarredireccion(peticion.url,respuesta,peticion.secion)




    
