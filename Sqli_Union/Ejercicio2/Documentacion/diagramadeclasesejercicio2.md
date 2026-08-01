
<h2>Diagrama de clases Ejercicio 2 SQLI</h2>

```mermaid

classDiagram
    class Peticiones {
        - str __url
        - dict __data
        - Session __secion
        + url() str
        + secion() Session
        - __extraccionCSRF__() 
        + realizarPeticion() 
    }

    class VerificarRedireccion {
        + verificarredireccion(url: str, peticion: Response, secion: Session) void
    }

    class Main {
        + main() void
    }

    Main --> Peticiones : Crea instancia y usa
    Main --> VerificarRedireccion : Crea instancia y usa
    Peticiones ..> VerificarRedireccion : Pasa datos (url, respuesta, sesion)

```