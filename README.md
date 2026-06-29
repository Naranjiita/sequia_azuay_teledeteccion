# Sequia Azuay por teledeteccion

Proyecto de publicacion de metadatos y datos geoespaciales para el analisis de sequia en Azuay mediante teledeteccion.

## Contenido

- `datos/`: datos vectoriales, raster fuente Landsat y salidas geoespaciales.
- `xml/`: metadatos XML para publicacion.
- `md/`: documentacion de metadatos del proyecto.
- `scripts/`: utilidades de importacion a GeoNetwork.
- `docker-compose.yml`: servicios de apoyo para la publicacion.

## Nota sobre archivos grandes
Los GeoTIFF derivados en `datos/raster/ndvi_*.tif` superan el limite de 100 MB de GitHub para archivos versionados sin Git LFS.
