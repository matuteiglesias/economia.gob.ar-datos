# Datos del Ministerio de Economía — adquisición y exportación

Herramientas para descubrir, descargar, extraer y convertir los dumps de series de tiempo publicados por el Ministerio de Economía de la Nación Argentina.

> **Estado:** pipeline en mantenimiento. En mayo de 2025 se incorporaron scripts secuenciales y un workflow programado; su ejecución completa y la actualidad de `data/` no fueron revalidadas en 2026.

## Qué resuelve

El repositorio transforma publicaciones externas —ZIP, SQLite, CSV y metadatos— en una estructura local que pueda inspeccionarse y reutilizarse en análisis posteriores.

Flujo previsto:

```text
fuentes públicas
  → descubrimiento de enlaces
  → descarga
  → extracción de ZIP
  → lectura de SQLite
  → exportación a CSV
```

## Superficie canónica

- `config/sources.json`: fuentes seleccionadas;
- `scripts/01_get_links.py`: construye el inventario de enlaces;
- `scripts/02_download.py`: descarga artefactos;
- `scripts/03_extract_zip.py`: extrae archivos comprimidos;
- `scripts/04_extract_sqlite.py`: inspecciona o prepara bases SQLite;
- `scripts/05_export_csv.py`: exporta tablas a CSV;
- `notebooks/`: exploración y validación manual;
- `data/`: artefactos descargados o derivados.

## Ejecución manual

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python scripts/01_get_links.py
cp enlaces_datos_actualizados.json config/sources.json
python scripts/02_download.py
python scripts/03_extract_zip.py
python scripts/04_extract_sqlite.py
python scripts/05_export_csv.py
```

Los nombres y rutas anteriores reflejan la estructura incorporada en 2025. Antes de una ejecución de producción, verificar que cada script y fuente continúe disponible.

## Automatización

`.github/workflows/update-dataset.yml` declara una ejecución semanal y un commit automático de `data/`. La existencia del workflow **no demuestra que siga funcionando**: sus comandos, permisos de escritura, límites de tamaño y endpoints deben probarse en una corrida controlada.

## Autoridad y límites

Este repositorio posee la lógica de adquisición y los snapshots versionados que genera. No es un sitio oficial ni redefine los metadatos publicados por el Ministerio.

Un consumidor debe registrar:

- URL y fecha de descarga;
- versión del script;
- archivo o tabla fuente;
- transformaciones realizadas después de la exportación.

No asumir que un archivo en `data/` es el dump más reciente solamente porque el workflow esté configurado.

## Próxima revisión útil

1. ejecutar el pipeline contra una fuente pequeña;
2. corregir cualquier diferencia entre rutas del workflow y rutas reales;
3. publicar un manifest con fecha, URL, tamaño y checksum;
4. definir qué outputs merecen versionarse en Git;
5. declarar una política para archivos grandes.

## Posible cambio de nombre

`economia.gob.ar-datos` puede parecer un repositorio oficial del dominio. `min-economia-arg-datos` o `arg-economic-data-acquisition` comunicarían mejor que se trata de una herramienta independiente.
