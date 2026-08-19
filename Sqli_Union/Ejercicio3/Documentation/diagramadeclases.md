## Diagrama de clases

```mermaid

classDiagram

namespace Ejercicio_3_Portswigger {

class DatosEscaneo{
    - url : str
    - url_a_explotar :str
    - categorias_web : list
    - categoria_web_es_vulnerable : bool
    - categorias_web_vulnerables : list
    - columnas_detectadas : int
    - inicio : int
    - version_de_la_base_de_datos : str
    + __init__()
    + url(): url
    + agregar_url(url):void
    + url_explotar():url_a_explotar
    + agregar_url_explotar(url_explotar):void
    + categorias_web():categorias_web
    + agregar_categorias_web(nombre,url):void
    + categoria_web_es_vulnerable():categoria_web_es_vulnerable
    + cambiar_a_true_categoria_web():void
    + categorias_web_vulnerables():categorias_web_vulnerables
    + agregar_categoria_web_vulnerables(nombre, url,vulnerable):void
    + columnasdetectadas():columnas_detectadas
    + aumentar_columnas_detectadas():void
    + inicio():inicio
    + disminuir_inicio():void
    + version_de_la_base_de_datos():version_de_la_base_de_datos
    + poner_nombre_version_de_la_base_de_datos(nombre_version_de_la_base_de_datos ):void
}

class Peticiones{
    - peticion_get : requests.Response()
    + __init__()
    + enviarpeticion(url) : requests.Response()
}

class EstrategiaDeEnrutamiento{
    <<abstractmethod>>
    + __init__()
    + agregardatos(datos:DatosEscaneo):void
    + correr() : void
}

class ContextoMenu{
    + __init__(self, url: str)
    + setestrategia(estrategia:EstrategiaDeEnrutamiento):void
    + correr_estrategia():void
}

class EstrategiaExtractordeCategorias{
    + __init__(servicio_peticiones:Peticiones)
    - extrayendo_categorias_web():void
    + correr(self):void  
}

class EstrategiaAuditandolasCategorias{
    + __init__(servicio_peticiones:Peticiones)
    - auditandolascatgorias(self):void
    + correr():void
}

class EstrategiaEnumeracionColumnas{
    + __init__(servicio_peticiones:Peticiones)
    - __enumerarcolumnas():void
    - confirmarnumerodecolumnasencontrado():void
    + correr():void  
}

class EstrategiaExplotacionVulnerabilidad{
    + __init__(peticiones:Peticiones)
    - explotacionvulnerabilidad():void
    + correr():void
}

class ABC{}

}

ContextoMenu o-- EstrategiaDeEnrutamiento : Agregacion
EstrategiaDeEnrutamiento --|> ABC : Hereda
EstrategiaExtractordeCategorias --|> EstrategiaDeEnrutamiento : Hereda
EstrategiaAuditandolasCategorias --|> EstrategiaDeEnrutamiento : Hereda
EstrategiaEnumeracionColumnas --|> EstrategiaDeEnrutamiento : Hereda
EstrategiaExplotacionVulnerabilidad --|> EstrategiaDeEnrutamiento : Hereda


EstrategiaExtractordeCategorias ..> Peticiones : usa
EstrategiaAuditandolasCategorias ..> Peticiones : usa
EstrategiaEnumeracionColumnas ..> Peticiones : usa
EstrategiaExplotacionVulnerabilidad ..> Peticiones : usa

EstrategiaDeEnrutamiento ..> DatosEscaneo : usa
```