# Gobernanza de actualización normativa

## Detección diaria

GitHub Actions consulta exclusivamente las URL públicas de `fuentes.json`. Compara SHA-256 del texto visible y enlaces normalizados con `baseline.json`. Es un detector heurístico: cambios visuales, índices dinámicos y enlaces pueden producir falsos positivos; cambios en PDFs enlazados o páginas no vigiladas pueden pasar inadvertidos. No es un servicio exhaustivo de vigilancia jurídica. No hace login, no usa datos de clientes ni llama a modelos. Fallos de red o contenido insuficiente son incidencias, no ausencia de cambios.

Las URL con `{year}` se resuelven al año de Chile y al anterior; verificar su disponibilidad al cambio de año. El catálogo no cubre todos los oficios, leyes, reglamentos ni instrucciones. Revisar Diario Oficial y portales directamente; consultar fuentes específicas cuando el asunto lo requiera.

## Revisión semanal y antes de obligaciones

1. Abogado tributario agéntico: identificar documento, número, fecha de publicación, entrada en vigor, transitorios, períodos y alcance; consultar texto oficial y versiones históricas.
2. Contador auditor agéntico: evaluar impacto en procesos, formularios, cálculos y casos de prueba; identificar incertidumbres.
3. Profesional humano competente: validar interpretación y aplicabilidad; responsables de Parche aprueban cambios.
4. MLE/QA/DevOps: actualizar guías y pruebas afectadas mediante PR cuando corresponda. Conservar criterios históricos; no recalcular cierres aprobados automáticamente.
5. Registrar revisión en `HISTORIAL.md` y aceptar la línea base técnica solo tras revisar las diferencias o registrar que no son materiales. La línea base técnica no certifica vigencia legal.

## Comandos locales (desde raíz)

`python3 scripts/monitor_normativa.py --output /tmp/parche-normativa`

Revisar `/tmp/parche-normativa/report.md` y los sitios oficiales. Para aceptar las huellas recuperadas correctamente después de revisar:

`python3 scripts/monitor_normativa.py --accept-snapshot /tmp/parche-normativa/snapshot.json`

Versionar cambios y registro mediante revisión humana. Si una fuente falló, conserva su huella anterior; investigar el fallo. No cerrar el issue sin dejar constancia de pendientes. GitHub Actions actualiza un issue abierto con el último informe si detecta cambios, fuentes sin baseline o errores. Si todo coincide no crea alerta; cerrar manualmente el issue resuelto. Ejecutar el workflow manualmente desde Actions después de subir a la rama por defecto; comprobar permisos y notificaciones.
