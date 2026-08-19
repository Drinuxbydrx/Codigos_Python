from Context.ContextoMenu import ContextoMenu
from Class.EstrategiaExtractordeCategorias import EstrategiaExtractorCategorias
from Class.EstrategiaAuditandolasCategorias import EstrategiaAuditandolasCategorias
from Class.EstrategiaEnumeracionColumnas import EstrategiaEnumeracionColumnas
from Class.EstrategiaExplotacionVulnerabilidad import EstrategiaExplotacionVulnerabilidad
from Services.Peticiones import Peticiones


if __name__ == "__main__":

    url_target = "https://0aa00045043048e380ff1742001c0000.web-security-academy.net/"
    servicio_peticiones = Peticiones()
    menu = ContextoMenu(url=url_target)

    
    estrategia_extractor = EstrategiaExtractorCategorias(servicio_peticiones)
    menu.setestrategia(estrategia_extractor)
    menu.correr_estrategia()

    estrategia_auditor_categorias = EstrategiaAuditandolasCategorias(servicio_peticiones)
    menu.setestrategia(estrategia_auditor_categorias)
    menu.correr_estrategia()

    estrategia_enumeracion_columnas = EstrategiaEnumeracionColumnas(servicio_peticiones)
    menu.setestrategia(estrategia_enumeracion_columnas)
    menu.correr_estrategia()

    estrategia_explotacion_vulnerabilidad = EstrategiaExplotacionVulnerabilidad(servicio_peticiones)
    menu.setestrategia(estrategia_explotacion_vulnerabilidad)
    menu.correr_estrategia()
