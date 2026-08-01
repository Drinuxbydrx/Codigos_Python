<h2>Diagrama de secuencias</h2>

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Main (main.py)
    participant Pet as Peticiones
    participant Servidor as Servidor Web
    participant Ver as VerificarRedireccion

    Usuario->>Pet: Peticiones(url) [Inicializacion]
    Usuario->>Pet: realizarPeticion()
    
    activate Pet
    Pet->>Pet: __extraccionCSRF__()
    Pet->>Servidor: GET (Obtener formulario de login)
    Servidor-->>Pet: HTML con Token CSRF
    Pet->>Pet: Extrae token y llena self.__data
    
    Pet->>Servidor: POST (Envia credenciales + SQLi + CSRF)
    Servidor-->>Pet: Respuesta HTTP (Codigo 302 / Redireccion)
    Pet-->>Usuario: Retorna objeto Response
    deactivate Pet

    Usuario->>Ver: verificarredireccion(url, respuesta, secion)
    activate Ver
    
    alt Status Code es 302 o 303
        Ver->>Ver: Obtiene header "Location"
        Ver->>Ver: urljoin(url, siguiente_url)
        Ver->>Servidor: GET (Siguiente URL / Redireccion)
        Servidor-->>Ver: Respuesta final (HTML protegido)
        Ver->>Usuario: Imprime estado, codigo y HTML
    else Status Code diferente
        Ver->>Usuario: Informa que el login fallo o fue rechazado
    end
    deactivate Ver

```