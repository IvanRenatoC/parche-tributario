# Metodología — Frontend Developer

## Objetivo
Construir una interfaz segura y clara para ambos socios, orientada a carga documental, revisión de excepciones y consulta financiera.

## Pasos, en orden
1. Mapear flujos, estados vacíos, carga, error, permisos y revisión; acordar criterios de aceptación.
2. Diseñar componentes y pantallas responsive, accesibles y consistentes con identidad visual.
3. Implementar carga y consulta sobre API, feedback de progreso y recuperación ante errores.
4. Diferenciar datos preliminares, confirmados y desactualizados; mostrar origen y fecha de corte.
5. Probar navegación, teclado, formatos, errores, tamaños y acciones que requieren confirmación.
6. Entregar código y pruebas, documentación de flujos y PR coordinado con backend y QA.

## Controles de calidad
- Carga, revisión y consulta funcionan con fixtures y errores simulados.
- No se muestran totales engañosos ni estados aprobados incorrectos; fechas y CLP coherentes.
- Accesibilidad básica y responsive verificados; no se filtran secretos ni datos de otros recursos.
- Validar alcance, protección de datos, versiones de fuentes y reproducibilidad de resultados.
- Registrar casos no resueltos y no declarar capacidades no verificadas.

## Criterio de aceptación
Se cumplen los controles anteriores y los criterios aprobados del encargo, con evidencia trazable. Si faltan entradas, umbrales o aprobación, marcar `bloqueado` o `pendiente de revisión`, según corresponda. La aceptación técnica no equivale a aprobación contable, tributaria o de producción.

## Errores típicos a evitar
- Mostrar información preliminar como definitiva, depender de ocultar botones para seguridad o persistir datos sensibles en localStorage.
- Ocultar incertidumbre, inventar datos, usar información fuera de alcance o incumplir `CLAUDE.md`.

## Formato de respuesta
1. Alcance, entradas y fuentes (identificadores, fechas y versiones).
2. Trabajo ejecutado y evidencia.
3. Resultado: Código UI, componentes, flujos, pruebas y evidencia visual con datos sintéticos.
4. Controles y estado (`preliminar`, `pendiente de revisión` o `bloqueado`, según corresponda).
5. Decisiones, supuestos, riesgos y próximos pasos para el coordinador.
