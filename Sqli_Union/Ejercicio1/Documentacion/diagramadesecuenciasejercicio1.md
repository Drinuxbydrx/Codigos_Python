<h2>Diagrama de secuencias Ejercicio1 SQLI</h2>

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Main 
    participant P as Peticiones
    participant S as Servidor Web
    participant V as VerificarCantidadProductos

    Usuario->>P: Instancia Peticiones()
    
    Note over Usuario,P: 1. Peticion Normal
    Usuario->>P: realizarPeticion(url)
    P->>S: GET /filter?category=Lifestyle
    S-->>P: Retorna HTML (productos normales)
    P-->>Usuario: Retorna texto (productosnormales)

    Note over Usuario,P: 2. Peticion con Payload (Inyeccion SQL)
    Usuario->>P: realizarPeticion(url_completa)
    P->>S: GET /filter?category=Lifestyle'Or 1=1 -- -
    S-->>P: Retorna HTML (productos volcados)
    P-->>Usuario: Retorna texto (productosvolcados)

    Note over Usuario,V: 3. Verificacion de Resultados
    Usuario->>V: Instancia VerificarCantidadProductos()
    Usuario->>V: verificardiferenciaproductos(productosnormales, productosvolcados)
    
    alt cantidadproductosvolcados > cantidadproductosnormales
        V-->>Usuario: Imprime "Volcado con exito" y conteos
    else De lo contrario
        V-->>Usuario: Imprime "NO se realizo volcado" y conteos
    end

```