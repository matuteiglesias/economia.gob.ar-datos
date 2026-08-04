# Datos del Ministerio de Economía — adquisición y exportación

Herramientas para descubrir, descargar, extraer y convertir los dumps de series de tiempo publicados por el Ministerio de Economía de la Nación Argentina.

> **Estado:** pipeline en reparación. En mayo de 2025 se incorporaron scripts secuenciales y un workflow programado, pero el workflow actual referencia rutas que no existen en la raíz del repositorio. La actualidad de `data/` no fue demostrada en 2026.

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

- `scripts/config/sources.json`: fuentes seleccionadas;
- `scripts/01_get_links.py`: construye el inventario de enlaces;
- `scripts/02_download.py`: descarga artefactos;
- `scripts/03_extract_zip.py`: extrae archivos comprimidos;
- `scripts/04_extract_sqlite.py`: inspecciona o prepara bases SQLite;
- `scripts/05_export_csv.py`: exporta tablas a CSV;
- `notebooks/`: exploración y validación manual;
- `data/`: artefactos descargados o derivados, no necesariamente actuales.

## Estado de frescura y automatización

El diagnóstico verificable está en [`PIPELINE_STATUS.md`](PIPELINE_STATUS.md). La automatización semanal está configurada, pero actualmente presenta inconsistencias de rutas entre el workflow, `scripts/` y la configuración.

```bash
python scripts/verify_repository.py
```

Mientras este comando falle, el repositorio debe describirse como **pipeline en reparación**, no como dataset actualizado automáticamente. El paquete acotado para corregirlo está en [`docs/WORK_PACKET_REPAIR_PIPELINE.md`](docs/WORK_PACKET_REPAIR_PIPELINE.md).

## Ejecución manual histórica

La secuencia pretendida es:

```bash
python scripts/01_get_links.py
python scripts/02_download.py
python scripts/03_extract_zip.py
python scripts/04_extract_sqlite.py
python scripts/05_export_csv.py
```

Esta secuencia todavía requiere unificar el directorio de trabajo y las rutas relativas. No debe considerarse un comando de producción validado.

## Publicación

Existe una rama `gh-pages`, pero el HTML comprometido allí es una demostración con tres puntos de ejemplo de 2023. No representa el contenido actual de `data/` ni el estado del pipeline.

## Autoridad y límites

Este repositorio posee la lógica de adquisición y los snapshots versionados que genere. No es un sitio oficial ni redefine los metadatos publicados por el Ministerio.

Un consumidor debe registrar:

- URL y fecha de descarga;
- versión del script;
- archivo o tabla fuente;
- transformaciones realizadas después de la exportación.

No asumir que un archivo en `data/` es el dump más reciente solamente porque exista un workflow programado.

## Próxima revisión útil

1. completar el paquete de reparación acotado;
2. ejecutar el pipeline contra una fuente pequeña;
3. publicar un manifest con fecha, URL, tamaño y checksum;
4. definir qué outputs merecen versionarse en Git;
5. retirar o reemplazar la demostración de `gh-pages`.
