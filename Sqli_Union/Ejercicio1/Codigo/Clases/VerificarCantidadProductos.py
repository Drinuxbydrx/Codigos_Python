

class VerificarCantidadProductos:

    def verificardiferenciaproductos(self,productosnormales,productosvolcados):

        if productosnormales is None and productosvolcados is None:
            print("Error al recivir la peticion ")


        cantidadproductosnormales = len(productosnormales)
        cantidadproductosvolcados = len(productosvolcados)

        if cantidadproductosvolcados > cantidadproductosnormales:
            print("Se realizo con exito el volcado d productos")
            print(f"La cantidad de productos normales es : {cantidadproductosnormales}")
            print(f"La cantidad de productos volcados es : {cantidadproductosvolcados}")
        else:

            print("NO se realizo con exito el volcado de productos")
            print(f"La cantidad de productos normales es : {cantidadproductosnormales}")
            print(f"La cantidad de productos volcados es : {cantidadproductosvolcados}")

            
