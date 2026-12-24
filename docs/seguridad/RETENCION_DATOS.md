# Conservación y eliminación — Parche Tributario

Versión 0.1 | BORRADOR. Política de conservación por finalidad; no ejecutar borrados automáticos de registros reales hasta aprobación jurídica/contable y pruebas.

## Tabla de conservación propuesta

| Categoría | Regla inicial propuesta | Acción |
|---|---|---|
| Estatutos, registro societario y aportes | Vida societaria y plazo posterior aplicable por determinar | Conservar; revisar al cierre/liquidación |
| DTE, libros, respaldos, declaraciones, cartolas vinculadas | Política conservadora de al menos 6 años desde el vencimiento legal pertinente, o más si procede | Verificar arts. 17/200 y normas especiales antes de liberar |
| Activos, pérdidas, créditos y otros antecedentes con efectos futuros | Mientras puedan respaldar períodos revisables, incluso más de 6 años | Bloquear eliminación hasta validación |
| Extracciones temporales y copias de trabajo | 30 días tras cierre de revisión como objetivo interno, si no son evidencia necesaria | Eliminar únicamente copias prescindibles autorizadas |
| Logs técnicos sin contenido financiero | 90 días como objetivo interno, ampliable por seguridad o auditoría | Rotación controlada |
| Backups | Ventana técnica propuesta de 35 días, separada del archivo legal | Cifrar, probar restauración y aplicar bajas al expirar |
| Datos de prueba sintéticos | Mientras sean útiles para pruebas | Revisar y limpiar periódicamente |

Los plazos técnicos son propuestas de diseño, no mandatos legales. Un backup no sustituye el archivo tributario. La regla de 90 días sobre contactos de referencias laborales de REFERENCIAS_POLITICA.md no aplica aquí.

## Fundamento y excepciones

Código Tributario: https://www.bcn.cl/leychile/Navegar?idNorma=6374 (arts. 17 y 200, revisar versión aplicable). La conservación se relaciona con los períodos sujetos a fiscalización, y puede extenderse por efectos tributarios posteriores u otras circunstancias. Referencias de jurisprudencia disponibles en SII: https://www.sii.cl/normativa_legislacion/jurisprudencia_judicial/tribunales_tributarios/2014/jj4162.htm y https://www.sii.cl/normativa_legislacion/jurisprudencia_judicial/tribunales_tributarios/2016/jj4333.htm. No considerar seis años como plazo universal ni eliminar por antigüedad sin revisar obligaciones especiales, prórrogas, litigios, fiscalizaciones, activos, pérdidas o créditos.

## Procedimiento

1. Inventariar categoría, fecha de origen, período, propósito, ubicación, responsable y regla vigente; registrar fecha de revisión y candidato a eliminación.
2. Ante obligación pendiente, fiscalización, litigio, incidente o efecto tributario futuro, aplicar bloqueo de conservación (legal hold), restringir acceso y suspender borrado en copias afectadas.
3. Solicitar aprobación humana del responsable y validación contable/jurídica pertinente; documentar fundamento y alcance. Una solicitud de derechos no elimina obligaciones legales de conservación.
4. Ejecutar eliminación segura de copias autorizadas, incluyendo derivados e índices; controlar backups por expiración y reaplicar bajas cuando se restaure. Registrar evidencia sin reproducir datos borrados.
5. Revisar trimestralmente y ante cambios de normativa, fiscalización o proveedores. No borrar originales contables mientras estén sujetos a conservación.
