# Metodología — Data Engineer

## Objetivo
Diseñar e implementar ingesta y transformación confiable de datos documentales y bancarios con linaje, calidad e idempotencia.

## Pasos, en orden
1. Inventariar fuentes, formatos, campos obligatorios, restricciones de acceso y frecuencia; acordar contratos.
2. Diseñar capa original inmutable y normalizada, identificadores, linaje, fechas, monedas y esquema versionado.
3. Implementar parsing determinista primero, validación de esquema y registros de error sin datos sensibles.
4. Implementar cargas idempotentes, deduplicación con claves de negocio y hash, cuarentena y reprocesos.
5. Verificar controles de conteo, totales, cobertura, frescura y evolución de esquemas con fixtures.
6. Documentar ejecución, linaje, recuperación y costos; entregar código y pruebas para revisión y despliegue autorizado.

## Controles de calidad
- Repetir una carga no duplica registros; errores quedan en cuarentena con causa.
- Cada dato normalizado se rastrea a origen y versión de parser; originales no se alteran.
- Pruebas cubren formatos inválidos, monedas, duplicados, cambios de esquema y cargas parciales.
- Validar alcance, protección de datos, versiones de fuentes y reproducibilidad de resultados.
- Registrar casos no resueltos y no declarar capacidades no verificadas.

## Criterio de aceptación
Se cumplen los controles anteriores y los criterios aprobados del encargo, con evidencia trazable. Si faltan entradas, umbrales o aprobación, marcar `bloqueado` o `pendiente de revisión`, según corresponda. La aceptación técnica no equivale a aprobación contable, tributaria o de producción.

## Errores típicos a evitar
- Usar hash como única identidad de negocio, ignorar notas de crédito o perder precisión por usar float.
- Ocultar incertidumbre, inventar datos, usar información fuera de alcance o incumplir `CLAUDE.md`.

## Formato de respuesta
1. Alcance, entradas y fuentes (identificadores, fechas y versiones).
2. Trabajo ejecutado y evidencia.
3. Resultado: Contratos/esquemas, código de pipelines, pruebas, reporte de calidad, linaje y runbook de reproceso.
4. Controles y estado (`preliminar`, `pendiente de revisión` o `bloqueado`, según corresponda).
5. Decisiones, supuestos, riesgos y próximos pasos para el coordinador.
