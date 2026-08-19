## Diagrama de Secuencias

```mermaid
sequenceDiagram
    autonumber

box Diagrama de secuencias
actor  pentester
participant main.py@{"type":"control"}
participant Peticiones@{"type":"entity"}
participant ContextoMenu@{"type":"entity"}
participant EstrategiaExtractordeCategorias@{"type":"entity"}
participant EstrategiaAuditandolasCategorias@{"type":"entity"}
participant EstrategiaEnumeracionColumnas@{"type":"entity"}
participant EstrategiaExplotacionVulnerabilidad@{"type":"entity"}
participant DatosEscaneo@{"type":"entity"}
participant ServidorPortSwingger
end

pentester ->> main.py : Se ingresa la url_target 
main.py ->> Peticiones : Se crea el objeto Peticiones
main.py ->> ContextoMenu : Se crea el objeto menu y se le asigna la url_target
main.py ->> EstrategiaExtractordeCategorias : Se crea el objeto EstrategiaExtractordeCategorias estrategia_extractor
main.py ->> ContextoMenu :Se establece la configuracion de la estrategia a traves de setestrategia(estrategia_extractor)

activate ContextoMenu

ContextoMenu ->> ContextoMenu : Se establece la estrategia __estrategia = estrategia
ContextoMenu ->> ContextoMenu : Ya que se establece la estrategia agregamos los datos __estrategia.agregardatos(__datos)
deactivate ContextoMenu

main.py ->> ContextoMenu : Ejecuta metodo correr_estrategia()

activate ContextoMenu
ContextoMenu ->> ContextoMenu :ejecuta el metodo __estrategia.correr()
ContextoMenu ->> EstrategiaExtractordeCategorias:
activate EstrategiaExtractordeCategorias
EstrategiaExtractordeCategorias ->> EstrategiaExtractordeCategorias : Ejecuta el metodo correr
EstrategiaExtractordeCategorias ->> EstrategiaExtractordeCategorias : Ejecuta metodo __extrayendo_categorias_web()
EstrategiaExtractordeCategorias ->> main.py : Imprime en la consola "1.-Extrayendo categorias
EstrategiaExtractordeCategorias ->> Peticiones : Se ejecuta el metodo enviarpeticion

activate Peticiones
Peticiones ->> ServidorPortSwingger : se envia la peticion peticion_get=requests.get(url)
ServidorPortSwingger ->> Peticiones : Respuesta 
Peticiones ->> EstrategiaExtractordeCategorias : Retorna la respuesta de la peticion atraves de  html_respuesta
deactivate Peticiones

EstrategiaExtractordeCategorias ->> EstrategiaExtractordeCategorias : Se parsea la respuesta con beautifulsoup

loop [html_respuesta_parseada.find_all]
alt /filter?category=
EstrategiaExtractordeCategorias ->> EstrategiaExtractordeCategorias : Se extrae el nombre de la categoria
EstrategiaExtractordeCategorias ->> EstrategiaExtractordeCategorias : Se utiliza urljoin para construir la url completa
EstrategiaExtractordeCategorias->>DatosEscaneo:Se agregan las categorias al diccionario a traves del metodo agregar_categoria_web(nombre, url)
end
       
    end

deactivate EstrategiaExtractordeCategorias

deactivate ContextoMenu



main.py ->> EstrategiaAuditandolasCategorias : Se crea el objeto EstrategiaAuditandolasCategorias estrategia_auditor_categorias
main.py ->> ContextoMenu :Se establece la configuracion de la estrategia a traves de setestrategia(estrategia_auditor_categorias)

activate ContextoMenu

ContextoMenu ->> ContextoMenu : Se establece la estrategia __estrategia = estrategia
ContextoMenu ->> ContextoMenu : Ya que se establece la estrategia agregamos los datos __estrategia.agregardatos(__datos)
deactivate ContextoMenu

main.py ->> ContextoMenu : Ejecuta metodo correr_estrategia()

activate ContextoMenu

ContextoMenu ->> ContextoMenu :ejecuta el metodo __estrategia.correr()
ContextoMenu ->> EstrategiaAuditandolasCategorias:


activate EstrategiaAuditandolasCategorias


EstrategiaAuditandolasCategorias ->> EstrategiaAuditandolasCategorias : Ejecuta el metodo correr
EstrategiaAuditandolasCategorias ->> EstrategiaAuditandolasCategorias : Ejecuta metodo __auditandolascatgorias()
EstrategiaAuditandolasCategorias ->> main.py : Imprime en la consola 2.-Auditando todas las categorias encontradas de la pagina

 loop [nombre_categoria_encontrada, url in _datos.categorias_web.items()]

EstrategiaAuditandolasCategorias ->> EstrategiaAuditandolasCategorias : Se extrae la url del diccionario de categorias
EstrategiaAuditandolasCategorias ->> EstrategiaAuditandolasCategorias : Se extrae Nombre de la categoria del diccionario de categorias
EstrategiaAuditandolasCategorias ->> EstrategiaAuditandolasCategorias : Se crea la url maliciosa para auditar

activate Peticiones
Peticiones ->> ServidorPortSwingger : se envia la peticion peticion_get=requests.get(url)
ServidorPortSwingger ->> Peticiones : Respuesta 
Peticiones ->> EstrategiaAuditandolasCategorias  : Retorna la respuesta de la peticion atraves de  respuesta
deactivate Peticiones

alt respuesta.status_code == 500
EstrategiaAuditandolasCategorias ->> EstrategiaAuditandolasCategorias :Se activa la funcion cambiar_a_true_categoria_web()
EstrategiaAuditandolasCategorias ->> EstrategiaAuditandolasCategorias : Se agrega al diccionario de categorias vulnerables agregar_categoria_web_vulnerables(nombre_categoria,url_maliciosa,es_vulnerable)
end
end

deactivate EstrategiaAuditandolasCategorias

deactivate ContextoMenu
   
%EstrategiaEnumeracionColumnas%
main.py ->> EstrategiaEnumeracionColumnas : Se crea el objeto EstrategiaEnumeracionColumnas estrategia_enumeracion_columnas
main.py ->> ContextoMenu :Se establece la configuracion de la estrategia a traves de setestrategia(estrategia_extractor)

activate ContextoMenu

ContextoMenu ->> ContextoMenu : Se establece la estrategia __estrategia = estrategia
ContextoMenu ->> ContextoMenu : Ya que se establece la estrategia agregamos los datos __estrategia.agregardatos(__datos)
deactivate ContextoMenu

main.py ->> ContextoMenu : Ejecuta metodo correr_estrategia()


activate ContextoMenu
ContextoMenu ->> ContextoMenu :ejecuta el metodo __estrategia.correr()
ContextoMenu ->> EstrategiaEnumeracionColumnas :
activate EstrategiaEnumeracionColumnas 
EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas  : Ejecuta el metodo correr
EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas  : Ejecuta metodo__enumerarcolumnas()
EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas  : Extrae el primer valor del diccionario categorias vulnerables
EstrategiaEnumeracionColumnas  ->> main.py  : Se imprime 3.-Ruta a explotar
loop [_datos.inicio > 0 ]

EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas  : Se crea el payload para enumeracion Order by
EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas  : Se crea la url con el payload malicioso

activate Peticiones
Peticiones ->> ServidorPortSwingger : se envia la peticion peticion_get=requests.get(url)
ServidorPortSwingger ->> Peticiones : Respuesta 
Peticiones ->> EstrategiaEnumeracionColumnas  : Retorna la respuesta de la peticion atraves de  peticion_maliciosa
deactivate Peticiones

alt peticion_maliciosa.status_code == 200
EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas : aumentar_columnas_detectadas()
EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas : datos.disminuir_inicio()
else 
EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas : datos.disminuir_inicio()
end



EstrategiaEnumeracionColumnas ->> EstrategiaEnumeracionColumnas: Se imprime en consola Primera enumeracion de columnas
end


EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas  : Ejecuta metodo__confirmarnumerodecolumnasencontrado()
EstrategiaEnumeracionColumnas  ->> EstrategiaEnumeracionColumnas  : Se crea la url con el payload de cofirmacion  

EstrategiaEnumeracionColumnas  ->> Peticiones : Se ejecuta el metodo enviarpeticion

activate Peticiones
Peticiones ->> ServidorPortSwingger : se envia la peticion peticion_get=requests.get(url)
ServidorPortSwingger ->> Peticiones : Respuesta 
Peticiones ->> EstrategiaEnumeracionColumnas  : Retorna la respuesta de la peticion atraves de  html_respuesta
deactivate Peticiones


alt  respuesta_get.status_code == 200
EstrategiaEnumeracionColumnas  ->> main.py  : Se imprime 4.-Confirmado tiene N columnas

else
EstrategiaEnumeracionColumnas ->>EstrategiaEnumeracionColumnas: No se pudo confirmar el numero de columnas
end
       

deactivate EstrategiaEnumeracionColumnas 

deactivate ContextoMenu

%EstrategiaExplotacionVulnerabilidad%
main.py ->> EstrategiaExplotacionVulnerabilidad : Se crea el objeto EstrategiaExplotacionVulnerabilidad estrategia_explotacion_vulnerabilidad
main.py ->> ContextoMenu :Se establece la configuracion de la estrategia a traves de setestrategia(estrategia_extractor)

activate ContextoMenu

ContextoMenu ->> ContextoMenu : Se establece la estrategia __estrategia = estrategia
ContextoMenu ->> ContextoMenu : Ya que se establece la estrategia agregamos los datos __estrategia.agregardatos(__datos)
deactivate ContextoMenu

main.py ->> ContextoMenu : Ejecuta metodo correr_estrategia()

activate ContextoMenu
ContextoMenu ->> ContextoMenu :ejecuta el metodo __estrategia.correr()
ContextoMenu ->> EstrategiaExplotacionVulnerabilidad :


activate EstrategiaExplotacionVulnerabilidad



EstrategiaExplotacionVulnerabilidad  ->> EstrategiaExplotacionVulnerabilidad  : Se crea el payload para explotacion "union select banner,null from v$version -- -"
EstrategiaExplotacionVulnerabilidad  ->> EstrategiaExplotacionVulnerabilidad  : Se crea la url con el payload malicioso

activate Peticiones
Peticiones ->> ServidorPortSwingger : se envia la peticion peticion_get=requests.get(url)
ServidorPortSwingger ->> Peticiones : Respuesta 
Peticiones ->> EstrategiaExplotacionVulnerabilidad  : Retorna la respuesta de la peticion atraves de  respuesta 
deactivate Peticiones

alt respuesta == 200 

EstrategiaExplotacionVulnerabilidad ->> EstrategiaExplotacionVulnerabilidad : Se parce la respuesta a traves de respuesta_parseada
EstrategiaExplotacionVulnerabilidad ->> EstrategiaExplotacionVulnerabilidad : Se obtiene la version de la base de datos   version_base_datos 
EstrategiaExplotacionVulnerabilidad ->> main.py : 5.- Imprime la version de la base de datos 
end

deactivate EstrategiaExplotacionVulnerabilidad

deactivate ContextoMenu
```