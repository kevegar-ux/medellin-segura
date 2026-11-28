# Validación inicial
- `npm test`: 90 combinaciones, radios acumulativos, privacidad y cifra de referencia: aprobado.
- `npm run build`: copia de respaldo regenerada: aprobado.
- Chromium mediante carga del HTML en memoria: 90 combinaciones de filtros coinciden con el JSON; eventos de selección por clic y teclado; sin errores JavaScript; vista móvil de 390 px sin desbordamiento horizontal.
- API del servidor Node local: HTTP 200 y contenido idéntico al archivo JSON (curl).
- Pendiente: prueba integral de navegación HTTP, fallo de API en navegador y apertura directa de archivo en el equipo del usuario. La navegación de Chromium a URLs locales y archivos estuvo bloqueada por la política del entorno de pruebas. La interfaz con el respaldo incrustado sí fue probada.
- Pendiente: licencias, GitHub, despliegue y pruebas en Vercel, revisión del equipo.

## Versión 1.1
- Sustitución de Universidad de Medellín por UNAL Robledo; 90 filtros verificados con Chromium y JSON actualizado, Robledo 2022 a 1 km = 865 registros; sin errores JavaScript ni desbordamiento a 390 px.
