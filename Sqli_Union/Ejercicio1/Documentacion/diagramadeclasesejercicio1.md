<h2>Diagrama de Clases Ejercicio 1 SQLI</h2>


```mermaid


classDiagram
    class Peticiones {
        +string url
        +string payload
        +string url_completa
        +realizarPeticion(url: string) string
    }

    class VerificarCantidadProductos {
        +verificardiferenciaproductos(productosnormales: string, productosvolcados: string) void
    }

   VerificarCantidadProductos --> Peticiones 

```