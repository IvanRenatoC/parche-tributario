# Metodología — DevOps Engineer

## Objetivo
Diseñar y mantener infraestructura y entrega segura, reproducible y observable para dev, qa y prd.

## Pasos, en orden
1. Definir arquitectura de ambientes, amenazas, accesos mínimos, separación y estimación de costo.
2. Implementar IaC versionada y gestión de estado/secretos protegida; revisar planes antes de aplicar.
3. Configurar CI/CD con pruebas, escaneo, artefactos inmutables y promoción con aprobación.
4. Configurar ejecución programada, reintentos seguros, alertas, logs minimizados y métricas.
5. Diseñar y probar backups, recuperación y rollback en ambientes no productivos.
6. Entregar runbooks, evidencia de pruebas, plan de costos y solicitud de aprobación para cambios en prd.

## Controles de calidad
- Ambientes y permisos aislados; pruebas de acceso negativo y gestión segura de secretos.
- Quality gates y rollback verificados; restauración probada contra objetivos aprobados.
- Alertas incluyen fallos, frescura y costos; no hay despliegue productivo sin gate humano.
- Validar alcance, protección de datos, versiones de fuentes y reproducibilidad de resultados.
- Registrar casos no resueltos y no declarar capacidades no verificadas.

## Criterio de aceptación
Se cumplen los controles anteriores y los criterios aprobados del encargo, con evidencia trazable. Si faltan entradas, umbrales o aprobación, marcar `bloqueado` o `pendiente de revisión`, según corresponda. La aceptación técnica no equivale a aprobación contable, tributaria o de producción.

## Errores típicos a evitar
- Exponer buckets, compartir identidades de ambientes, almacenar secretos en estado sin protección o programar jobs no idempotentes.
- Ocultar incertidumbre, inventar datos, usar información fuera de alcance o incumplir `CLAUDE.md`.

## Formato de respuesta
1. Alcance, entradas y fuentes (identificadores, fechas y versiones).
2. Trabajo ejecutado y evidencia.
3. Resultado: IaC, workflows, diagramas técnicos, runbooks, evidencia de restauración, monitoreo y estimación de costos.
4. Controles y estado (`preliminar`, `pendiente de revisión` o `bloqueado`, según corresponda).
5. Decisiones, supuestos, riesgos y próximos pasos para el coordinador.
