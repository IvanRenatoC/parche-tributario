# Registro de proveedores y condiciones de procesamiento

Versión 0.1 | BORRADOR. Ningún proveedor queda aprobado para datos reales por este documento. La evaluación se hace por producto, plan, cuenta, modelo, región y flujo concreto, no por marca.

| Candidato | Uso previsto | Estado para datos reales |
|---|---|---|
| Anthropic / Claude Code o API | Agentes y análisis | Pendiente |
| OpenAI / API | Extracción o análisis opcional | Pendiente |
| Google Cloud / Document AI o Vertex AI | Infraestructura, OCR o modelos | Pendiente |
| Sendera | Contraste contable humano/tecnológico | Canal y alcance por confirmar |

## Evaluación obligatoria antes de aprobar

Registrar producto exacto, finalidad, campos enviados, base jurídica, responsable y encargado según corresponda, contrato y acuerdo de tratamiento, subencargados, país/región de procesamiento, transferencias internacionales y mecanismo aplicable, retención de entradas/salidas/logs, uso para entrenamiento y configuración efectiva, acceso de personal del proveedor, medidas de seguridad, eliminación/exportación, incidentes, auditoría, fecha de revisión y aprobador.

Fuentes iniciales para revisión, sin afirmar condiciones contractuales concretas: https://privacy.anthropic.com/ ; https://openai.com/policies/ ; https://cloud.google.com/terms ; https://sendera.cl/ . Verificar términos del producto y cuenta reales; un plan de chat y una API pueden diferir.

## Controles

- Preferir parser XML/CSV y cálculo determinista local; OCR solo cuando sea necesario. Enviar al modelo únicamente campos mínimos; excluir identificadores y números de cuenta cuando no sean necesarios.
- Prohibido adjuntar cartolas completas o perfiles privados a un chat/modelo no aprobado; prohibido entrenamiento o uso secundario no autorizado. No confiar en una opción de interfaz sin verificar su alcance contractual y técnico.
- Credenciales por servicio en gestor de secretos; lista de destinos autorizados, registro de metadatos, límites de costo y retención. Sin integraciones bancarias con capacidad de pago.
- Revisión ante cambio de plan, modelo, contrato, región, subencargado o finalidad; suspender flujo si deja de cumplir. No automatizar la aprobación.

## Registro de aprobación (plantilla por proveedor/flujo)

Producto / cuenta: pendiente. Flujo y campos: pendiente. Condiciones y evidencia contractual: pendiente. Transferencias: pendiente. Retención y entrenamiento: pendiente. Controles verificados: pendiente. Responsable y fecha: pendiente. Decisión: DENEGADO PARA DATOS REALES hasta aprobación expresa.
