# Orquestación Fase I

Desde raíz: desarrollo e investigación de fuentes públicas; no abrir clientes. Desde `clientes/parche/`: operación preliminar mediante coordinador y agentes nominales. El instalador del paso 6 copia configuración compartida al cliente local; ejecutar `scripts/iniciar_parche.py --init` después de actualizar archivos (ver conflictos si hay cambios locales). Los agentes subordinados son de solo lectura y devuelven partidas al coordinador. Los candidatos de registry no implican activación de todos.

Bash, MCP y herramientas desconocidas se bloquean; pruebas/cálculos deterministas los ejecuta una persona. Los hooks verifican rutas de herramientas, no son una barrera de seguridad del sistema operativo. No usar `@` para archivos fuera del alcance, comandos inyectados, plugins, permisos omitidos ni datos reales. Las restricciones de rol son lógicas, no aislamiento formal de subagentes. No habilitar información real hasta aprobar política de datos y probar aislamiento de extremo a extremo. El root y cliente son sesiones distintas; cierre sesión antes de cambiar configuración.

Referencias: https://code.claude.com/docs/en/hooks ; https://code.claude.com/docs/en/skills ; https://code.claude.com/docs/en/cli-reference .
