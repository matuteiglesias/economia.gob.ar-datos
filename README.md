# Repositorio de Datos Abiertos de Ministerio de Economia AR

Herramientas para acceso a las series de tiempo ofrecidas por Ministerio de Economia de la Nacion. (Argentina)

Este repositorio tiene como objetivo proporcionar una manera fácil y conveniente de acceder a las series de tiempo economicas de Argentina y utilizarlos para análisis y visualizaciones. El repositorio ofrece funciones y scripts para descargar y procesar datos desde diferentes fuentes, y los ofrece en formato CSV para facilitar su uso por parte de la comunidad.

## Características principales

- Descarga de datos: El repositorio incluye scripts para descargar datos desde diversas fuentes de datos abiertos. Proporcionamos enlaces a diferentes tipos de datos, como valores, metadatos, fuentes y metadatos enriquecidos.

- Descarga de bases de datos SQLite: El repositorio también ofrece la posibilidad de descargar bases de datos SQLite completas desde enlaces específicos. Esto permite a los usuarios acceder a conjuntos de datos más grandes y realizar análisis más complejos.

- Extracción de archivos ZIP: Incluimos funciones para extraer el contenido de archivos ZIP descargados. Esto es útil cuando se descargan archivos comprimidos que contienen varios archivos relacionados.

- Interacción con bases de datos SQLite: El repositorio proporciona código para interactuar con bases de datos SQLite. Los usuarios pueden conectarse a la base de datos, explorar las tablas disponibles y ejecutar consultas personalizadas para extraer los datos que necesiten.

- Conversión a CSV: Ofrecemos funciones para convertir tablas específicas de la base de datos SQLite en archivos CSV. Esto facilita el uso de los datos en herramientas populares como hojas de cálculo y bibliotecas de análisis de datos.

- Lectura de archivos CSV: El repositorio incluye código para leer archivos CSV descargados en pandas DataFrames. Esto permite a los usuarios manipular y analizar los datos de manera sencilla utilizando las funcionalidades de manipulación de datos de pandas.


Este repositorio sirve como base para:

- Auditar y mantener un registro actualizado de las series de tiempo publicadas por el Ministerio de Economía.
- Facilitar el versionado y estandarización de rutas de acceso a los datos.
- Servir como punto de partida para pipelines de análisis y visualización basados en datos oficiales.

## Cómo utilizar este repositorio

1. Clona el repositorio en tu máquina local utilizando el siguiente comando:
   
`git clone https://github.com/matuteiglesias/economia.gob.ar-datos.git`

2. Explora los diferentes scripts y funciones disponibles en el repositorio. Puedes encontrar descripciones detalladas y ejemplos de uso en los comentarios dentro del código fuente.

3. Personaliza el repositorio según tus necesidades. Además, puedes adaptar las funciones existentes o agregar nuevas funcionalidades según tus requisitos específicos.

## Contacto

Si tenes preguntas, sugerencias o problemas relacionados con este repositorio, no dudes en ponerte en contacto con nosotros. Podes enviarnos un correo electrónico a matuteiglesias@gmail.com o abrir un issue en este repositorio.

Esperamos que este repositorio sea útil para tu trabajo con datos economicos de Argentina.
