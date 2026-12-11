# Pipeline de Consulta de Datos Públicos con BigQuery y Docker

Aplicación web ligera en Python (Flask) conectada a **Google Cloud BigQuery Public Datasets** (`bigquery-public-data.google_trends.top_terms`) para extraer y visualizar en tiempo real los términos de búsqueda con mayor tendencia, empaquetada en un contenedor Docker portable.

## Problema Resuelto
Consultar volúmenes masivos de datos públicos sin descargar archivos pesados ni consumir recursos locales, optimizando el escaneo de datos en BigQuery mediante filtrado por fecha de actualización (`refresh_date`) y selección explícita de columnas.

## Stack Tecnológico
* **Cloud & Datos:** Google Cloud Platform (BigQuery Sandbox, Cloud Shell)
* **Backend:** Python 3.11, Flask, Pandas, `google-cloud-bigquery`
* **Contenedores:** Docker

## Ejecución con Docker
```bash
docker build -t bigquery-trends-app .
docker run -p 8080:8080 bigquery-trends-app
```
## Demostración en Vivo

Resultado ejecutándose desde un contenedor Docker conectado a **BigQuery Sandbox** (`bigquery-public-data.google_trends.top_terms`):

![Pipeline BigQuery en vivo](demo-bigquery-pipeline.png.png)
