# Alta privada de Parche

1. Ejecutar `python3 scripts/iniciar_parche.py --init` desde la raíz. Confirmar `git check-ignore -v clientes/parche/perfil.json` y que `git ls-files -- clientes/parche` esté vacío.
2. Completar antecedentes reales con certificados/constancias oficiales: razón social, RUT, tipo societario, fecha inicio de actividades, actividades económicas, régimen, obligaciones y período contable. Confirmar con Sendera/contador. Guardarlos en un almacenamiento privado autorizado fuera del repositorio y fuera del contexto de Claude. El perfil local `perfil.json` queda como ficha operativa de prueba; no introducir datos reales en él durante Fase I. La plantilla es una guía para elaborar la ficha real. No guardar credenciales, certificados con claves privadas ni datos bancarios en el repo.
3. En Fase I `--launch` solo permite el perfil base y los fixtures demo exactos. No usar la CLI directamente para eludir este límite. `--launch-dev` abre raíz para investigación y desarrollo sin datos del cliente; no se permite Bash al agente.
4. Antes de operar con datos reales, aprobar política de tratamiento, acceso, retención, proveedor/modelo y aislamiento robusto, probar end-to-end y diseñar una ficha minimizada autorizada. Cada socio configura su expediente local; Git comparte código, no expedientes. No existe sincronización de datos financieros entre socios todavía.

La ficha pendiente no significa que el cliente esté plenamente validado. No inferir ningún campo faltante.
