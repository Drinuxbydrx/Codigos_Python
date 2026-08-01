from Class.Peticiones import Peticiones
from Class.VerificarCantidadProductos import VerificarCantidadProductos

if __name__ == "__main__":
        
        peticion = Peticiones()
        productosnormales=peticion.realizarPeticion(peticion.url)
        productosvolcados = peticion.realizarPeticion(peticion.url_completa)
        verificar = VerificarCantidadProductos()

        verificar.verificardiferenciaproductos(productosnormales,productosvolcados)

    

    

    

    

    
    