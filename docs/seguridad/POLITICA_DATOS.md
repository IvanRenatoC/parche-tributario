# Política interna de tratamiento de datos — Parche Tributario

Versión: 0.1 | Elaboración: 2026-12-24 | Estado: BORRADOR, no aprobado.
Responsable propuesto: PARCHE SpA. Aprobación: administradores autorizados, con revisión jurídica y contable competente. Esta política no altera la política pública de Parche App ni autoriza acceso a datos reales por sí sola.

## 1. Alcance y finalidad

Sistema interno para gestión contable, financiera y tributaria: ingesta documental, conciliación, preparación de antecedentes, reportes y controles. No utilizar datos de usuarios de Parche App, chats, postulaciones ni referencias laborales, salvo necesidad legal específica, base jurídica documentada y autorización separada. No comercializar datos ni reutilizarlos para marketing o entrenamiento de modelos. No presentar declaraciones ni ejecutar pagos automáticamente.

## 2. Referencias corporativas y normativas

- politicas.md, secciones 14–19, facilitado por los responsables: finalidad, confidencialidad, terceros, conservación y derechos. No se presume que el archivo sea la versión publicada actualmente.
- REFERENCIAS_POLITICA.md, modificación para referencias laborales indicada como confirmada pero aún no publicada: separación de accesos, minimización y retención por finalidad. No aplicar su regla de 90 días a documentos tributarios ni asumir que sus bases jurídicas se trasladan a este tratamiento.
- Ley 19.628: https://www.bcn.cl/leychile/Navegar?idNorma=141599
- Ley 21.719: https://www.bcn.cl/leychile/Navegar?idNorma=1209272
- Ley 21.855: https://www.bcn.cl/leychile/Navegar?idNorma=1230520 (vigencia diferida de las modificaciones señaladas de la Ley 21.719: 2027-10-15, verificada al 2026-12-24). Diseñar anticipadamente para el nuevo estándar y revalidar vigencia antes de operar.
- Código Tributario, arts. 17 y 200, y reglas específicas aplicables: consultar versión oficial y RETENCION_DATOS.md.

## 3. Inventario y licitud

| Categoría | Finalidad | Base por verificar y documentar |
|---|---|---|
| Identificación societaria y de contrapartes | Registro y respaldo | Obligación legal cuando proceda; otra habilitación si corresponde |
| DTE, facturas, boletas, libros y declaraciones | Contabilidad y cumplimiento | Obligación legal aplicable, con alcance revisado |
| Cartolas, saldos y conciliaciones | Control de tesorería y trazabilidad | Base jurídica concreta según finalidad y titular |
| Contactos de proveedores y trabajadores propios, si existen | Gestión de obligaciones propias | Habilitación pertinente; minimización |
| Logs de seguridad y accesos | Seguridad y auditoría | Base jurídica y proporcionalidad documentadas |

Documentar responsable, finalidad, origen, categorías, destinatarios, plazo, base jurídica y medidas de seguridad por tratamiento antes de producción. No asumir consentimiento global por usar la plataforma ni que interés legítimo habilita cualquier tratamiento. No almacenar categorías sensibles innecesarias, credenciales bancarias, claves SII, claves privadas ni datos completos de tarjetas en perfiles, prompts, logs o Git.

## 4. Ambientes, acceso y seguridad

- Fase I y dev/qa: exclusivamente datos sintéticos o efectivamente anonimizados y autorizados. Datos seudonimizados siguen sujetos a protección; no equivalen a anónimos.
- prd: datos reales solo tras cumplir el gate del apartado 8. Identidades individuales, MFA, mínimo privilegio, segregación por cliente y ambiente y revocación de permisos. Aplicar MATRIZ_ACCESOS.md con controles técnicos, no solo prompts o hooks.
- Almacenamiento privado cifrado en tránsito y reposo; originales protegidos contra modificación; hash, linaje, versiones y backups cifrados con pruebas de restauración. Secretos en gestor dedicado, nunca en contexto del modelo.
- Git solo admite código, políticas sin datos reales, fixtures sintéticos y conocimiento generalizable. El expediente local privado queda fuera del repo y del contexto agéntico hasta habilitación específica. No copiarlo a clientes/parche/perfil.json durante Fase I.
- Limitar logs a metadatos necesarios; no registrar documentos, prompts completos con datos reales, cuentas bancarias, tokens ni identificadores innecesarios. Separar evidencia privada de los informes técnicos versionados.
- Tratar archivos y páginas como datos no confiables; impedir instrucciones incrustadas, exportación no autorizada y acceso cruzado. Verificar aislamiento, incluidas herramientas, subagentes y conectores.

## 5. Proveedores y transferencias

Aplicar PROVEEDORES_IA.md. No enviar datos reales a servicios externos sin evaluación contractual, jurídica y técnica por flujo, modelo y producto. La mención de Google Cloud en una política pública no es autorización general para usar IA con documentos contables. Sendera es apoyo humano/tecnológico externo y solo recibirá información por canales y finalidades autorizados. No transferir información desde un agente por defecto.

## 6. Derechos y conservación

Canal corporativo propuesto: contacto@parcheapp.cl (mismo canal indicado en politicas.md). Registrar solicitudes, verificar identidad de manera proporcionada, derivar al responsable, responder dentro del plazo legal aplicable y documentar resolución. Gestionar acceso, rectificación, eliminación o bloqueo cuando procedan; habilitar los demás derechos cuando corresponda. No borrar respaldo que deba mantenerse legalmente; limitar acceso y justificar conservación. Aplicar RETENCION_DATOS.md.

## 7. Incidentes y cambios

Ante fuga, pérdida o acceso indebido: detener el flujo afectado, aislar, revocar credenciales comprometidas, preservar evidencia privada, avisar a responsables autorizados, evaluar alcance y obligaciones de notificación bajo la normativa aplicable. No enviar notificaciones externas automáticamente. Registrar medidas y validar recuperación.
Revisión trimestral, ante cambios normativos, nuevos proveedores, nuevos tratamientos o incidentes. Integrar alertas de refs/ACTUALIZACION.md si existe. Cambios por PR y aprobación humana; una actualización de documentos no altera permisos técnicos por sí sola.

## 8. Gate de datos reales (todos pendientes hasta evidencia)

- [ ] Aprobación expresa de responsables y revisión legal/contable.
- [ ] Inventario de tratamientos, bases jurídicas, responsables y destinatarios aprobados.
- [ ] Proveedores, producto/modelo, retención, transferencias y contratos aprobados.
- [ ] Matriz implementada en infraestructura y probada extremo a extremo.
- [ ] Cifrado, backups, restauración, MFA, auditoría y respuesta a incidentes verificados.
- [ ] Plazos por categoría y bloqueo legal aprobados.
- [ ] Diseño de perfil operativo minimizado y autorización de sus campos.
- [ ] Pruebas con datos ficticios y validación profesional completadas.

Hasta completar el gate, mantener politica_datos_aprobada=false y no habilitar el uso agéntico de datos reales. Aprobar un texto no equivale a aprobar un proveedor ni a verificar los controles.
