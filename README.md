# Medellín Segura

Proyecto académico de Cátedra Industria TI — Universidad Nacional de Colombia, sede Medellín, 2026-2.

**Pregunta:** ¿Cómo se distribuyen y varían los registros históricos de hurto a personas en los alrededores de cinco sedes universitarias de Medellín?

## Integrantes
- GOMEZ GUARIN JORGE FENIX
- MOJICA SANCHEZ NICOLAS ANDRES
- MONGUE TUEROS JULIETH ANDREINA
- RAMÍREZ BAYONA SARAH ISABEL
- VEGA RODRIGUEZ KEYTH MARGARITA

## Funcionalidades
1. Explorador de sedes con filtros de universidad, año y radio (250, 500 y 1.000 metros) y plano geográfico de puntos de referencia.
2. Evolución anual y comparación de los conteos entre cinco sedes (UNAL El Volador y Robledo, UdeA, UPB y EAFIT).
3. Explicación automática de los resultados, con variación anual calculada directamente a partir de las cifras.

## Ejecutar
- Sin instalación: abrir `public/index.html` en el navegador. Contiene una copia agregada de respaldo.
- Con servidor: instalar Node.js 20 o superior, abrir la terminal en la carpeta del proyecto y ejecutar `npm start`. Abrir http://localhost:3000. No se requieren dependencias ni llaves.
- Pruebas: `npm test`. Para regenerar la copia incrustada: `npm run build`.

## Arquitectura
CSV y JSON originales (no se publican) → script Python → JSON agregado → API `/api/datos` con caché HTTP → interfaz HTML, CSS y JavaScript. Si la API falla, la interfaz conserva el JSON incrustado. El plano utiliza las coordenadas de las sedes, sin calles ni puntos individuales de hurtos. No hay actualización en vivo ni consultas directas a la API municipal en esta versión: el servidor entrega una instantánea histórica procesada. No se usan servicios externos ni base de datos adicional.

## Fuentes y licencias
- [MEData — Hurto a personas](https://medata.app.medellin.gov.co/node/16764), Alcaldía de Medellín. Archivo original descargado por el equipo, último hecho 30/11/2023. Las fichas oficiales [actual](https://medata.app.medellin.gov.co/dataset/1-027-23-000011) y [alternativa](https://medata.app.medellin.gov.co/node/16764) indican CC BY 4.0 y CC BY-SA 4.0, respectivamente. Se adopta [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es) para los agregados derivados de hurtos, como criterio conservador.
- [Servicio geográfico de sedes educativas](https://www.medellin.gov.co/servidormapas/rest/services/educacion/VC_Sedes_Instituciones/MapServer/1), Secretaría de Educación de Medellín. Consulta entregada por el equipo el 27/11/2026. La [ficha oficial ItemInfo](https://www.medellin.gov.co/servidormapas/rest/services/educacion/VC_Sedes_Instituciones/MapServer/1/iteminfo) permite compartir y adaptar con créditos a la Alcaldía de Medellín, conservación del mismo licenciamiento e indicación de cambios. No indica nombre ni versión exactos de la licencia; se mantienen expresamente sus condiciones. Se seleccionaron cuatro puntos institucionales de referencia y se añadió Robledo desde la fuente UNAL. Información educativa referida a 2024; fecha de consulta distinta de la actualización.

- [UNAL – Facultad de Minas](https://minas.medellin.unal.edu.co/): dirección carrera 80 # 65-223 y [mapa enlazado por la institución](https://maps.app.goo.gl/uoNWF5aXhcRDcxSy5), cuyo marcador proporciona el punto de referencia de Robledo (6.2740505, -75.5925706), consultado el 27/11/2026. No equivale a una medición topográfica del campus.

Periodo geográfico: 2017–2022. 326.489 filas originales; 210.868 con coordenadas plausibles en el periodo. 2023 se excluyó por ausencia de coordenadas. Las filas idénticas se conservaron por falta de identificador único. El script genera un conteo alternativo excluyéndolas, únicamente como análisis de sensibilidad. Los datos no permiten identificar víctimas estudiantes, estimar riesgo individual ni afirmar que los hurtos ocurrieron dentro del campus. No sumar conteos de sedes o radios superpuestos. No publicar microdatos. Consultar `METODOLOGIA.md`.

## Reproducibilidad
Instalar Python 3, pandas y numpy (`python -m pip install pandas numpy`). Desde la raíz del proyecto ejecutar:

```sh
python scripts/preparar_datos.py /ruta/hurto_a_persona.csv "/ruta/CODIGO DE TI.txt" --salida data/datos_agregados.json
npm run build
npm test
```

## Hallazgo inicial
En el radio de 1.000 metros desde el punto de referencia UNAL El Volador se identificaron 1.244 registros en 2022 frente a 1.038 en 2021. Es un aumento aproximado de 19,8 % en el conteo histórico, no una estimación de riesgo. Verificar y discutir el hallazgo en equipo antes del pitch.

## Uso de IA
ChatGPT asistió en el diseño del producto, la revisión del esquema de datos, la generación del script de limpieza, la construcción del código y las pruebas iniciales. El equipo aportó las fuentes descargadas y aprobó el enfoque y diseño; debe revisar el código y validar las decisiones metodológicas antes de la entrega. Las explicaciones de la interfaz se generan con reglas deterministas, no con un modelo generativo en ejecución.

## Publicar en Vercel
Las condiciones de reutilización se documentan arriba. Validar el alcance con el equipo. El repositorio privado se creó en GitHub y se importó en Vercel; queda ejecutar el despliegue. `vercel.json` configura una salida estática `public` y el endpoint se encuentra en `api/datos.js`. Verificar la URL, el endpoint, los filtros en móvil y la copia de respaldo. El despliegue y sus pruebas en producción están pendientes.
