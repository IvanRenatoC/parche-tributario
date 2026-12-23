# Metodología — Backend Developer

## Objetivo
Implementar servicios y lógica determinista para gestionar documentos, movimientos y estados contables con seguridad y trazabilidad.

## Pasos, en orden
1. Definir API, entidades, estados y amenazas; documentar contratos e invariantes.
2. Implementar migraciones y operaciones transaccionales con restricciones, idempotencia y auditoría.
3. Implementar autenticación/autorización por recurso, validación y manejo de archivos seguro.
4. Integrar pipelines y servicios IA con timeout, reintentos acotados y errores recuperables.
5. Implementar reglas y cálculos deterministas con pruebas de límites, redondeos y concurrencia.
6. Ejecutar lint/tests y revisión de seguridad; preparar PR, documentación y estrategia de migración/rollback.

## Controles de calidad
- Pruebas de autorización negativa, concurrencia, idempotencia y estados inválidos.
- Contratos API y esquema compatibles; cálculos coinciden con fixtures aprobados.
- No hay secretos en código/logs, ni acciones financieras externas no autorizadas.
- Validar alcance, protección de datos, versiones de fuentes y reproducibilidad de resultados.
- Registrar casos no resueltos y no declarar capacidades no verificadas.

## Criterio de aceptación
Se cumplen los controles anteriores y los criterios aprobados del encargo, con evidencia trazable. Si faltan entradas, umbrales o aprobación, marcar `bloqueado` o `pendiente de revisión`, según corresponda. La aceptación técnica no equivale a aprobación contable, tributaria o de producción.

## Errores típicos a evitar
- Confiar en permisos del frontend, usar float para dinero, permitir cambios silenciosos de registros aprobados.
- Ocultar incertidumbre, inventar datos, usar información fuera de alcance o incumplir `CLAUDE.md`.

## Formato de respuesta
1. Alcance, entradas y fuentes (identificadores, fechas y versiones).
2. Trabajo ejecutado y evidencia.
3. Resultado: Código API, contratos, migraciones, pruebas, documentación de integración y PR para revisión.
4. Controles y estado (`preliminar`, `pendiente de revisión` o `bloqueado`, según corresponda).
5. Decisiones, supuestos, riesgos y próximos pasos para el coordinador.
