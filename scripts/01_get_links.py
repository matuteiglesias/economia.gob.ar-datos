import requests

BASE_URL = "https://apis.datos.gob.ar/series/api/dump/"
SUFIJOS = {
    "Valores y metadatos": ["series-tiempo-csv.zip", "series-tiempo.xlsx", "series-tiempo-sqlite.zip"],
    "Metadatos enriquecidos de las series": ["series-tiempo-metadatos.csv", "series-tiempo-metadatos.xlsx", "series-tiempo-metadatos.dta"],
    "Valores": ["series-tiempo-valores-csv.zip", "series-tiempo-valores.xlsx", "series-tiempo-valores-dta.zip"],
    "Fuentes": ["series-tiempo-fuentes.csv", "series-tiempo-fuentes.xlsx", "series-tiempo-fuentes.dta"]
}

def verificar_url(url):
    try:
        r = requests.head(url, allow_redirects=True, timeout=5)
        return r.status_code == 200
    except Exception as e:
        print(f"⚠️ Error verificando {url}: {e}")
        return False



def main():

    enlaces = {}
    for categoria, archivos in SUFIJOS.items():
        urls = [f"{BASE_URL}{nombre}" for nombre in archivos]
        urls_existentes = [url for url in urls if verificar_url(url)]
        enlaces[categoria] = urls_existentes

    # Guardar como JSON si se desea
    import json
    with open("enlaces_datos_actualizados.json", "w") as f:
        json.dump(enlaces, f, indent=2)

    # Mostrar resultado
    from pprint import pprint
    pprint(enlaces)




if __name__ == "__main__":
    main()
