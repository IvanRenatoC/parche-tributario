# Matriz de accesos — Parche Tributario

Versión 0.1 | BORRADOR. Permisos objetivo para prd, no permisos concedidos. En Fase I todos los agentes operan solo sobre datos sintéticos o anonimizados autorizados. Denegación por defecto.

| Rol | Perfil societario mínimo | DTE/contabilidad | Cartolas | Normativa pública | Código / datos de prueba | Aprobar resultados |
|---|---|---|---|---|---|---|
| Administradores humanos autorizados | L/E | L/E | L | L | L | Según competencia |
| Coordinador | L* | L* | L* | L | L* | No |
| Planificador | L* | L* | L* | L | L* | No |
| Contador auditor agéntico | L* | L/P | L/P | L | L* | No |
| Abogado tributario agéntico | L* | L* | — | L | L* | No |
| Analista financiero | L* | L* | L/P* | L | L* | No |
| Data Engineer | — | S* | S* | L | L/E | No |
| Machine Learning Engineer | — | S* | S* | L | L/E | No |
| Backend Developer | — | — | — | L | L/E | No |
| Frontend Developer | — | — | — | L | L/E | No |
| DevOps Engineer | — | — | — | L | L/E* | No |
| QA Engineer | — | S* | S* | L | L/E | No |

L = lectura; E = edición autorizada de metadatos/código, nunca de originales; P = propuesta preliminar; S = datos sintéticos o anonimizados autorizados; * = mínimo necesario, proyección de campos o agregados para el encargo; — = denegado. Los humanos no adquieren competencias profesionales por tener acceso. El abogado recibe antecedentes mínimos y, si una cartola fuese imprescindible, se requiere autorización puntual registrada y proyección mínima. Los agentes no acceden a secretos, claves SII o bancarias ni ejecutan pagos o declaraciones.

## Aplicación técnica

- Identidad individual para cada humano; identidades de servicio por función, sin compartir credenciales. Confirmar titulares y responsables operativos antes de otorgar acceso.
- Controles IAM, API y base de datos con segregación cliente/ambiente; no confiar en un archivo Markdown. No entregar al agente acceso al sistema de archivos completo, secretos ni conectores genéricos. Procesar originales mediante servicios aislados y entregar campos permitidos.
- Propuestas y aprobaciones separadas; estados y auditoría inmutables. Cambios de acceso con solicitante, aprobador, alcance, fecha, vencimiento y revocación. Acceso excepcional temporal por humano autorizado, registrado y revisado.
- Separar desarrollo de operación contable; no usar copias de producción en dev/qa. DevOps administra infraestructura y metadatos técnicos sin leer contenido por defecto. Accesos de emergencia humanos sujetos a controles y auditoría.
- Pruebas negativas: acceso cruzado, lectura de secretos, escalamiento de privilegios, subagentes/conectores, exportación externa, escritura sobre originales y aprobación automática. Verificar con datos sintéticos; revisar permisos trimestralmente y ante cambios.
