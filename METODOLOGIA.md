# Medellín Segura — preparación de datos

Fuentes: MEData (https://medata.app.medellin.gov.co/node/16764) y servicio geográfico de la Secretaría de Educación de Medellín (https://www.medellin.gov.co/servidormapas/rest/services/educacion/VC_Sedes_Instituciones/MapServer/1). Archivos descargados por el equipo y entregados al chat. Licencias de ambas fuentes pendientes de confirmación antes de publicación.

## Reproducir
1. Instalar Python 3, pandas y numpy (`python -m pip install pandas numpy`).
2. Colocar los dos archivos originales junto al script.
3. Ejecutar `python preparar_datos.py hurto_a_persona.csv "CODIGO DE TI.txt"`.

## Decisiones
- Periodo: 2017–2022, seis años completos con alta cobertura de coordenadas. 2023 se excluye por ausencia total de coordenadas.
- Caja preliminar de plausibilidad: latitud 6.0–6.5, longitud -76 a -75.3. No sustituye una delimitación municipal.
- Distancia esférica Haversine desde el punto de referencia institucional de la sede, no desde su perímetro. Radios acumulativos de 250, 500 y 1000 metros; un registro puede pertenecer a más de una sede o radio.
- Se conservan filas idénticas al no existir identificador único de hecho. La columna alternativa sin_filas_identicas es un análisis de sensibilidad, no un conteo verificado de casos únicos.
- Se agregan por año, sede y radio. No se publican coordenadas individuales de hurtos ni características personales. Se ocultan conteos de 1 a 4 (no se encontraron en las combinaciones generadas).
- Se utilizan las cinco sedes de la propuesta original. Robledo no figura por separado en el JSON municipal: se añade el punto de referencia (6.2740505, -75.5925706) del mapa enlazado en la [página oficial de la Facultad de Minas](https://minas.medellin.unal.edu.co/), [enlace de localización](https://maps.app.goo.gl/uoNWF5aXhcRDcxSy5). Es un marcador cartográfico, no una coordenada topográfica certificada ni el centro del perímetro.
- No se identifica la condición de estudiante ni se estima riesgo individual, tasas, predicciones o seguridad actual. Los datos de sedes y hurtos corresponden a momentos diferentes. Los conteos se refieren a registros, no necesariamente a hechos únicos.
- El script se elaboró con ayuda de ChatGPT y se ejecutó con ambos archivos originales. Revisar reglas y validar el alcance con el equipo.
