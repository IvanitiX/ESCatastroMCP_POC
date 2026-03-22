from fastmcp import FastMCP
from ESCatastroLib.models import ParcelaCatastral
from ESCatastroLib.utils import geocodificar_direccion
import json

catastro_mcp = FastMCP("Servidor MCP del Catastro")

@catastro_mcp.tool
def buscar_por_rc(rc: str) -> dict:
    """
        Busca una parcela catastral por su referencia catastral (RC)
        :param rc: Referencia catastral
        :return: Diccionario con los datos de la parcela o un mensaje de error
        :example: buscar_por_rc("1234567AB1234C0001XY")
        :llm_example: Busca la información del catastro de la referencia catastral 1234567AB1234C0001XY
        (En este ejemplo, el LLM debe entender que "1234567AB1234C0001XY" es una referencia catastral)
        (Aparte de Referencia Catastral, el usuario puede usar otros términos como "RC", "código catastral", "identificador catastral", etc.)
    """
    try:
        parcela = ParcelaCatastral(rc=rc)
        return json.loads(parcela.to_json())
    except Exception as e:
        return {
            'error': f"No se ha podido buscar la parcela: {e}"
        }
    
@catastro_mcp.tool
def buscar_por_parcela(poblacion: str, provincia: str, poligono: str, parcela: str) -> dict:
    """
        Busca una parcela catastral por su provincia, población, polígono y parcela
        :param poblacion: Nombre de la población
        :param provincia: Nombre de la provincia
        :param poligono: Número del polígono
        :param parcela: Número de la parcela
        :return: Diccionario con los datos de la parcela o un mensaje de error
        :example: buscar_por_parcela("Madrid", "Madrid", "123", "456")
        :llm_example: Busca la información del catastro en el polígono 123, parcela 456 de Madrid (Madrid)
        (En este ejemplo, el LLM debe entender que el primer "Madrid" es la población y el segundo "Madrid" es la provincia)
    """
    try:
        parcela = ParcelaCatastral(provincia=provincia, municipio=poblacion, poligono=int(poligono), parcela=int(parcela))
        return json.loads(parcela.to_json())
    except Exception as e:
        return {
            'error': f"No se ha podido buscar la parcela: {e}"
        }
        
@catastro_mcp.tool
def buscar_por_direccion(direccion: str, municipio: str) -> dict:
    """
        Busca una parcela catastral por su dirección
        :param direccion: Dirección completa (calle, número, población, provincia)
        :param municipio: Nombre de la población (para mejorar la precisión de la búsqueda)
        :return: Diccionario con los datos de la parcela o un mensaje de error
        :example: buscar_por_direccion("Calle Mayor 1", "Madrid")
        :llm_example: Busca la información del catastro de la dirección Calle Mayor 1 en Madrid
        (En este ejemplo, el LLM debe entender que "Calle Mayor 1" es la dirección y "Madrid" es la población)
    """
    try:
        resultado = geocodificar_direccion(direccion,municipio=municipio)
        if not resultado:
            return {
                'error': "No se ha encontrado ninguna parcela para la dirección proporcionada"
            }
        parcela = ParcelaCatastral(rc=resultado['rc'])
        return json.loads(parcela.to_json())
    except Exception as e:
        return {
            'error': f"No se ha podido buscar la parcela: {e}"
        }

if __name__ == "__main__":
    catastro_mcp.run()
