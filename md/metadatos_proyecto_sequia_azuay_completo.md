# Metadatos del proyecto: Análisis espacial de sequía mediante NDVI y subcuencas hidrográficas en Azuay, Ecuador

**Proyecto:** Análisis Espacial de Sequía mediante NDVI y su Distribución por Subcuencas Hidrográficas en la Provincia del Azuay, Ecuador  
**Autores de las capas derivadas, mapas y resultados:** Santiago Armijos y Emily Romero  
**Software de procesamiento:** QGIS  
**Formato recomendado para publicación:** GeoPackage para capas vectoriales y GeoTIFF para rásteres  
**Propósito del documento:** Registrar metadatos mínimos para publicación en GeoNetwork o repositorio geoespacial institucional.

---

## 1. Resumen de capas documentadas

| Capa | Tipo | Estado | Rol en el proyecto |
|---|---|---|---|
| Límite provincial del Azuay | Vectorial | Fuente | Delimitación del área de estudio y máscara de recorte |
| HydroBASINS nivel 8 | Vectorial | Fuente | Base hidrográfica para definir subcuencas |
| Bandas Landsat SR_B4 y SR_B5 | Ráster | Fuente | Insumos espectrales para cálculo de NDVI |
| NDVI anual 2020-2024 | Ráster | Resultado intermedio | Índice de vegetación calculado por año |
| Subcuencas sequía Azuay 2020-2024 | Vectorial | Resultado final | Capa final con estadísticas zonales y nivel de sequía |
| Mapas exportados | Cartográfico | Resultado final | Representaciones de NDVI promedio y niveles de sequía |

---

## 2. Límite provincial del Azuay

| Elemento | Descripción |
|---|---|
| Nombre de capa en QGIS | `capa_azuay` |
| Título sugerido para GeoNetwork | Límite provincial del Azuay |
| Tipo de dato | Vectorial |
| Geometría | Polígono / MultiPolygon |
| Formato | ESRI Shapefile |
| Codificación | UTF-8 |
| Fuente | GADM, Global Administrative Areas |
| URL de referencia | https://gadm.org/ |
| URL de descarga de país | https://gadm.org/download_country.html |
| Nivel administrativo | Provincia / ADM1 |
| Entidad representada | Azuay, Ecuador |
| Número de objetos | 1 |
| Sistema de referencia | EPSG:4326 - WGS 84 |
| Unidades | Grados geográficos |
| Extensión espacial | `-79.76380000000034, -3.6271000000000000 : -78.42210000000004, -2.5169000000000001` |
| Uso en el proyecto | Se utilizó como límite del área de estudio y como máscara para recortar las capas base al territorio provincial del Azuay. |
| Procesamiento aplicado | Selección o extracción de la provincia del Azuay desde una capa administrativa de Ecuador. |
| Restricciones de uso | Según GADM, los datos pueden utilizarse para fines académicos y no comerciales. Para publicación formal se debe citar la fuente. |
| Autores de procesamiento local | Santiago Armijos y Emily Romero |
| Observación | Se documenta GADM como fuente, de acuerdo con la metodología del proyecto. |

---

## 3. Subcuencas hidrográficas HydroBASINS nivel 8

### 3.1 Capa fuente continental

| Elemento | Descripción |
|---|---|
| Nombre de capa en QGIS | `hybas_sa_lev08_v1c_fix` |
| Título sugerido para GeoNetwork | HydroBASINS Sudamérica nivel 8 |
| Tipo de dato | Vectorial |
| Geometría | Polígono / MultiPolygon |
| Formato trabajado | GeoPackage |
| Codificación | UTF-8 |
| Fuente | HydroBASINS / HydroSHEDS |
| URL de referencia | https://www.hydrosheds.org/products/hydrobasins |
| Documento técnico | https://data.hydrosheds.org/file/technical-documentation/HydroBASINS_TechDoc_v1c.pdf |
| Región | Sudamérica |
| Nivel | 8 |
| Versión | HydroBASINS v1c |
| Número de objetos en la capa fuente | 23,783 |
| Sistema de referencia | EPSG:4326 - WGS 84 |
| Unidades | Grados geográficos |
| Extensión espacial | `-92.0006805419921676, -55.9874999999999829 : -32.3745317247178548, 14.8827270507812770` |
| Tamaño del archivo trabajado | 84.12 MB |
| Uso en el proyecto | Capa hidrográfica fuente para recortar las subcuencas que intersectan con la provincia del Azuay. |
| Procesamiento aplicado | Corrección o preparación geométrica local; recorte posterior usando el límite provincial del Azuay. |
| Restricciones de uso | HydroBASINS permite uso científico, educativo y comercial, manteniendo la citación de HydroSHEDS / HydroBASINS. |

### 3.2 Capa de subcuencas recortadas al Azuay

| Elemento | Descripción |
|---|---|
| Título sugerido para GeoNetwork | Subcuencas HydroBASINS nivel 8 recortadas al Azuay |
| Tipo de dato | Vectorial |
| Geometría | Polígono / MultiPolygon |
| Formato recomendado | GeoPackage |
| Fuente base | HydroBASINS nivel 8 + límite provincial del Azuay |
| Sistema de referencia | EPSG:4326 - WGS 84 |
| Número de objetos resultantes | 24 subcuencas o fragmentos de subcuenca dentro del Azuay |
| Uso en el proyecto | Unidad espacial de análisis para calcular estadísticas zonales de NDVI. |
| Procesamiento aplicado | Recorte vectorial de HydroBASINS nivel 8 mediante el límite provincial del Azuay. |
| Limitación | Al recortar subcuencas por límite administrativo, algunas unidades hidrográficas quedan fragmentadas en los bordes provinciales. |
| Autores de procesamiento local | Santiago Armijos y Emily Romero |

---

## 4. Bandas Landsat SR_B4 y SR_B5

| Elemento | Descripción |
|---|---|
| Título sugerido para GeoNetwork | Bandas Landsat 8 Collection 2 Level-2 usadas para cálculo de NDVI |
| Tipo de dato | Ráster |
| Formato | GeoTIFF |
| Fuente | USGS EarthExplorer / Landsat Collection 2 Level-2 |
| URL de referencia | https://www.usgs.gov/landsat-missions/landsat-collection-2-level-2-science-products |
| URL sobre reflectancia superficial | https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-reflectance |
| URL sobre factor de escala | https://www.usgs.gov/faqs/how-do-i-use-a-scale-factor-landsat-level-2-science-products |
| Satélite | Landsat 8 |
| Sensor | OLI/TIRS |
| Producto | Collection 2 Level-2 Science Product |
| Nivel de procesamiento | L2SP |
| Path / Row | 010 / 062 |
| Bandas usadas | `SR_B4` y `SR_B5` |
| Interpretación espectral | `SR_B4`: banda roja; `SR_B5`: infrarrojo cercano |
| Resolución espacial | 30 m |
| Proyección original de las escenas | UTM, WGS84, zona 17N |
| EPSG de las escenas Landsat | EPSG:32617 - WGS 84 / UTM zone 17N |
| Uso en el proyecto | Cálculo del NDVI anual mediante la relación entre infrarrojo cercano y rojo. |
| Factor de escala USGS | `0.0000275` |
| Offset USGS | `-0.2` |
| Observación metodológica | Para Landsat Collection 2 Level-2, USGS documenta que las bandas de reflectancia superficial deben interpretarse aplicando factor de escala y offset. En este proyecto se documenta la fórmula NDVI aplicada sobre las bandas `SR_B5` y `SR_B4`. |

### 4.1 Escenas Landsat utilizadas

| Año | Producto Landsat | Fecha de adquisición | Satélite | Sensor | Path | Row | Nubosidad total | Nubosidad sobre tierra | Resolución |
|---:|---|---:|---|---|---:|---:|---:|---:|---:|
| 2020 | `LC08_L2SP_010062_20200827_20200906_02_T1` | 2020-08-27 | Landsat 8 | OLI/TIRS | 10 | 62 | 32.59 % | 30.81 % | 30 m |
| 2021 | `LC08_L2SP_010062_20211017_20211026_02_T1` | 2021-10-17 | Landsat 8 | OLI/TIRS | 10 | 62 | 87.21 % | 86.84 % | 30 m |
| 2022 | `LC08_L2SP_010062_20220918_20220928_02_T1` | 2022-09-18 | Landsat 8 | OLI/TIRS | 10 | 62 | 43.06 % | 41.01 % | 30 m |
| 2023 | `LC08_L2SP_010062_20230921_20230926_02_T1` | 2023-09-21 | Landsat 8 | OLI/TIRS | 10 | 62 | 91.98 % | 91.83 % | 30 m |
| 2024 | `LC08_L2SP_010062_20240923_20240928_02_T1` | 2024-09-23 | Landsat 8 | OLI/TIRS | 10 | 62 | 41.89 % | 40.54 % | 30 m |

### 4.2 Limitaciones de las escenas Landsat

Las escenas de 2021 y 2023 presentan nubosidad alta. Por tanto, los resultados deben interpretarse como una aproximación basada en NDVI y no como una medición directa de sequía. La nubosidad, sombras, cobertura del suelo y fecha de adquisición pueden alterar el valor de NDVI.

---

## 5. Rásteres NDVI anuales 2020-2024

| Elemento | Descripción |
|---|---|
| Título sugerido para GeoNetwork | NDVI anual del Azuay, periodo 2020-2024 |
| Tipo de dato | Ráster |
| Formato | GeoTIFF |
| Fuente | Elaboración propia a partir de Landsat 8 Collection 2 Level-2 |
| Autores | Santiago Armijos y Emily Romero |
| Software | QGIS / GDAL |
| Banda del ráster | 1 |
| Tipo de dato | Float32, número de coma flotante de 32 bits |
| Resolución espacial | 30 m |
| Tamaño de píxel | 30, -30 |
| Sistema de referencia | EPSG:32617 - WGS 84 / UTM zone 17N |
| Unidades | Metros |
| Fórmula usada | `NDVI = (SR_B5 - SR_B4) / (SR_B5 + SR_B4)` |
| Uso en el proyecto | Representar el estado relativo de la vegetación por año y servir como insumo para estadísticas zonales por subcuenca. |
| Procesamiento aplicado | Cálculo de NDVI anual desde bandas Landsat; posterior uso en estadísticas zonales. |
| Limitación | El NDVI es un indicador indirecto del estrés hídrico. No reemplaza mediciones de precipitación, humedad de suelo o validación en campo. |

### 5.1 Propiedades de los rásteres NDVI

| Ráster | Archivo | Tamaño | Dimensiones | Extensión | Mínimo | Máximo | Media | Desv. estándar | Porcentaje válido | SRC |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|
| `ndvi_2020` | `ndvi_2020.tif` | 225.13 MB | 7611 x 7751 | `598185, -436515 : 826515, -203985` | -0.19891820847988 | 0.76553910970688 | 0.20621960123165 | 0.14672005162457 | 68.06 % | EPSG:32617 |
| `ndvi_2021` | `ndvi_2021.tif` | 224.83 MB | 7601 x 7751 | `596085, -436515 : 824115, -203985` | -0.075972102582455 | 0.65441858768463 | 0.073651429556784 | 0.10988936766043 | 68.12 % | EPSG:32617 |
| `ndvi_2022` | `ndvi_2022.tif` | 225.13 MB | 7611 x 7751 | `593985, -436515 : 822315, -203985` | -0.15197874605656 | 0.78831434249878 | 0.17901301362525 | 0.15025236960158 | 68.04 % | EPSG:32617 |
| `ndvi_2023` | `ndvi_2023.tif` | 224.83 MB | 7601 x 7751 | `597585, -436515 : 825615, -203985` | -0.038898780941963 | 0.70406895875931 | 0.08057708396282 | 0.099811559872124 | 68.13 % | EPSG:32617 |
| `ndvi_2024` | `ndvi_2024.tif` | 224.83 MB | 7601 x 7751 | `596985, -436515 : 825015, -203985` | -0.22801277041435 | 0.70106506347656 | 0.17981264594867 | 0.14204486747363 | 68.14 % | EPSG:32617 |

---

## 6. Capa final: subcuencas sequía Azuay 2020-2024

| Elemento | Descripción |
|---|---|
| Nombre del archivo | `subcuencas_sequia_azuay_2020_2024.gpkg` |
| Nombre de capa interna | `subcuencas_ndvi_2020_2024` |
| Título sugerido para GeoNetwork | Subcuencas clasificadas por sequía en Azuay, 2020-2024 |
| Tipo de dato | Vectorial |
| Geometría | Polígono / MultiPolygon |
| Formato | GeoPackage |
| Codificación | UTF-8 |
| Tamaño | 184 KB |
| Número de objetos | 24 |
| Sistema de referencia | EPSG:4326 - WGS 84 |
| Unidades | Grados geográficos |
| Extensión espacial | `-79.76380000000034, -3.6271000000000000 : -78.42210000000004, -2.5169000000000001` |
| Fuente base | HydroBASINS nivel 8, límite provincial del Azuay y NDVI anual 2020-2024 |
| Autores | Santiago Armijos y Emily Romero |
| Software | QGIS |
| Uso en el proyecto | Capa principal de resultados. Permite visualizar el NDVI promedio y la clasificación de sequía por subcuenca. |

### 6.1 Campos principales documentados

| Campo | Descripción |
|---|---|
| Campos originales HydroBASINS | Identificadores y atributos hidrográficos conservados desde HydroBASINS. |
| `_n20mean` | Media NDVI 2020 por subcuenca. |
| `_n20stdev` | Desviación estándar NDVI 2020 por subcuenca. |
| `_n20min` | Valor mínimo NDVI 2020 por subcuenca. |
| `_n20max` | Valor máximo NDVI 2020 por subcuenca. |
| `_n21mean` | Media NDVI 2021 por subcuenca. |
| `_n21stdev` | Desviación estándar NDVI 2021 por subcuenca. |
| `_n21min` | Valor mínimo NDVI 2021 por subcuenca. |
| `_n21max` | Valor máximo NDVI 2021 por subcuenca. |
| `_n22mean` | Media NDVI 2022 por subcuenca. |
| `_n22stdev` | Desviación estándar NDVI 2022 por subcuenca. |
| `_n22min` | Valor mínimo NDVI 2022 por subcuenca. |
| `_n22max` | Valor máximo NDVI 2022 por subcuenca. |
| `_n23mean` | Media NDVI 2023 por subcuenca. |
| `_n23stdev` | Desviación estándar NDVI 2023 por subcuenca. |
| `_n23min` | Valor mínimo NDVI 2023 por subcuenca. |
| `_n23max` | Valor máximo NDVI 2023 por subcuenca. |
| `_n24mean` | Media NDVI 2024 por subcuenca. |
| `_n24stdev` | Desviación estándar NDVI 2024 por subcuenca. |
| `_n24min` | Valor mínimo NDVI 2024 por subcuenca. |
| `_n24max` | Valor máximo NDVI 2024 por subcuenca. |
| `ndvi_prom` | Promedio multianual de NDVI 2020-2024. |
| `nivel_seq` | Clasificación final del nivel de sequía por subcuenca. |

### 6.2 Cálculo del NDVI promedio

```text
ndvi_prom = (_n20mean + _n21mean + _n22mean + _n23mean + _n24mean) / 5
```

### 6.3 Clasificación de sequía aplicada

| Rango NDVI promedio | Clase asignada | Interpretación |
|---|---|---|
| `ndvi_prom > 0.30` | Sin sequía | Vegetación con mejor condición relativa. |
| `0.20 <= ndvi_prom <= 0.30` | Sequía leve | Vegetación con estrés bajo. |
| `0.10 <= ndvi_prom < 0.20` | Sequía moderada | Vegetación con estrés más marcado. |
| `ndvi_prom < 0.10` | Sequía severa | Vegetación baja, suelo desnudo o estrés alto. |

### 6.4 Limitaciones de la capa final

- La clasificación se basa en umbrales de NDVI, no en validación de campo.
- El NDVI mide vigor o presencia relativa de vegetación, no sequía meteorológica de forma directa.
- La alta nubosidad de 2021 y 2023 puede afectar la interpretación.
- Las subcuencas fueron recortadas por el límite administrativo provincial; por ello, algunas unidades hidrográficas quedan fragmentadas.
- No se utilizó KNN como método principal porque no se contó con datos de entrenamiento validados.

---

## 7. Mapas exportados

### 7.1 Mapa de NDVI promedio 2020-2024

| Elemento | Descripción |
|---|---|
| Título sugerido | NDVI promedio por subcuenca en Azuay, 2020-2024 |
| Capa usada | `subcuencas_sequia_azuay_2020_2024.gpkg`, capa interna `subcuencas_ndvi_2020_2024` |
| Campo representado | `ndvi_prom` |
| Tipo de simbología | Graduada |
| Tipo de resultado | Mapa cuantitativo |
| Autores | Santiago Armijos y Emily Romero |
| Uso | Mostrar la variación espacial del NDVI promedio multianual por subcuenca. |

### 7.2 Mapa de niveles de sequía por subcuenca

| Elemento | Descripción |
|---|---|
| Título sugerido | Clasificación de sequía por subcuenca en Azuay, 2020-2024 |
| Capa usada | `subcuencas_sequia_azuay_2020_2024.gpkg`, capa interna `subcuencas_ndvi_2020_2024` |
| Campo representado | `nivel_seq` |
| Tipo de simbología | Categorizada |
| Tipo de resultado | Mapa interpretativo |
| Autores | Santiago Armijos y Emily Romero |
| Uso | Mostrar la interpretación final de sequía por subcuenca. |

---

## 8. Algoritmo de geoprocesamiento documentado

### 8.1 Entradas

1. Límite provincial del Azuay.
2. Subcuencas HydroBASINS nivel 8.
3. Bandas Landsat 8 `SR_B4` y `SR_B5` para los años 2020, 2021, 2022, 2023 y 2024.

### 8.2 Proceso

1. Se cargaron las bandas Landsat `SR_B4` y `SR_B5` por año.
2. Se calculó el NDVI anual con la fórmula:

```text
NDVI = (SR_B5 - SR_B4) / (SR_B5 + SR_B4)
```

3. Se usó el límite provincial del Azuay como referencia del área de estudio.
4. Se preparó la capa HydroBASINS nivel 8 y se recortó al territorio provincial.
5. Se aplicaron estadísticas zonales usando las subcuencas como zonas y los rásteres NDVI como capa de valores.
6. Para cada año se calcularon media, mínimo, máximo y desviación estándar de NDVI por subcuenca.
7. Se calculó el promedio multianual `ndvi_prom` para el periodo 2020-2024.
8. Se clasificaron las subcuencas mediante rangos NDVI.
9. Se generó la capa final `subcuencas_sequia_azuay_2020_2024.gpkg`.
10. Se elaboraron dos mapas: NDVI promedio y niveles de sequía.

### 8.3 Salidas

1. Rásteres NDVI anuales: `ndvi_2020.tif`, `ndvi_2021.tif`, `ndvi_2022.tif`, `ndvi_2023.tif`, `ndvi_2024.tif`.
2. Capa final vectorial: `subcuencas_sequia_azuay_2020_2024.gpkg`.
3. Mapa de NDVI promedio 2020-2024.
4. Mapa de niveles de sequía por subcuenca.

---

## 9. Palabras clave sugeridas para GeoNetwork

- Sequía
- Estrés hídrico
- NDVI
- Landsat 8
- HydroBASINS
- HydroSHEDS
- Azuay
- Ecuador
- Subcuencas hidrográficas
- QGIS
- Geoprocesamiento
- Estadísticas zonales
- Teledetección

---

## 10. Información mínima pendiente no obligatoria

Para un registro básico en GeoNetwork, este documento contiene los datos principales. Si se requiere un registro más completo, se puede añadir después:

1. Fecha exacta de descarga de GADM.
2. Fecha exacta de descarga de HydroBASINS.
3. Lista exacta de todos los campos originales de HydroBASINS conservados en la capa final.
4. Conteo exacto de subcuencas por clase `nivel_seq`.
5. URL final de publicación WMS/WFS cuando las capas se publiquen en GeoServer.
6. Nombres finales de los archivos PDF o PNG exportados.

---

## 11. Citas y fuentes de referencia

- GADM. Global Administrative Areas. https://gadm.org/
- GADM. Download GADM data, version 4.1. https://gadm.org/download_country.html
- HydroSHEDS. HydroBASINS product page. https://www.hydrosheds.org/products/hydrobasins
- HydroBASINS Technical Documentation v1c. https://data.hydrosheds.org/file/technical-documentation/HydroBASINS_TechDoc_v1c.pdf
- USGS. Landsat Collection 2 Level-2 Science Products. https://www.usgs.gov/landsat-missions/landsat-collection-2-level-2-science-products
- USGS. Landsat Collection 2 Surface Reflectance. https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-reflectance
- USGS. Scale factor for Landsat Level-2 Science Products. https://www.usgs.gov/faqs/how-do-i-use-a-scale-factor-landsat-level-2-science-products

