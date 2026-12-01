# Informe técnico final — SmartSupport AI

## Resumen ejecutivo
SmartSupport AI es un prototipo web orientado a mejorar el registro y clasificación inicial de solicitudes de atención. Integra una interfaz de gestión, análisis de texto asistido por IA, persistencia SQLite, exportación de reportes y herramientas básicas de DevOps.

## 1. Introducción y planteamiento del problema
La clasificación manual de solicitudes requiere que una persona lea cada mensaje, identifique el motivo, estime su urgencia y redacte una respuesta inicial. Cuando el volumen aumenta, este flujo puede generar demoras y criterios poco uniformes. SmartSupport AI propone asistir esta primera etapa con un flujo digital centralizado.

## 2. Objetivos
### General
Desarrollar una solución automatizada que integre tecnologías emergentes para apoyar la clasificación y gestión de solicitudes.

### Específicos
1. Registrar solicitudes mediante una interfaz web.
2. Proponer categoría, prioridad, resumen y respuesta sugerida mediante IA.
3. Guardar los datos y permitir el seguimiento de estado.
4. Mostrar indicadores y exportar reportes.
5. Ejecutar pruebas automáticas y empaquetar el sistema en Docker.

## 3. Tecnologías seleccionadas y justificación
| Tecnología | Uso | Justificación |
|---|---|---|
| Python + Streamlit | Aplicación web | Permite desarrollar rápidamente un prototipo funcional. |
| API de OpenAI | Análisis generativo | Interpreta el texto y genera una respuesta sugerida a partir de instrucciones. |
| SQLite | Base de datos | Almacenamiento ligero, sin servidor adicional. |
| Docker | Contenedor | Reproduce el entorno de ejecución. |
| GitHub Actions + pytest | CI y pruebas | Valida cambios automáticamente. |
| Pandas + CSV | Reportes | Facilita el análisis y la descarga de registros. |

**Nota de implementación:** la aplicación tiene un modo de demostración local para que la interfaz pueda probarse sin credenciales. Este modo utiliza reglas de palabras clave y no debe describirse como IA generativa. La integración real con OpenAI se activa mediante `OPENAI_API_KEY`.

## 4. Arquitectura de solución
Flujo principal:
1. El operador registra una solicitud en Streamlit.
2. `ai_engine.py` procesa el mensaje. Si existe una API Key válida, consulta OpenAI; de lo contrario, activa el modo demo.
3. El resultado se normaliza y se envía a `database.py`.
4. SQLite almacena los datos.
5. El dashboard consulta la base y presenta indicadores.
6. `automation.py` genera un reporte CSV.
7. GitHub Actions ejecuta las pruebas en cada push/pull request; Docker empaqueta la aplicación.

### Componentes
- Presentación: `app.py`.
- Análisis: `ai_engine.py`.
- Persistencia: `database.py`.
- Automatización: `automation.py`.
- Calidad: `tests/test_app.py` y workflow CI.
- Despliegue local: `Dockerfile` y `docker-compose.yml`.

## 5. Desarrollo de componentes
### Registro y análisis
El formulario captura solicitante, asunto y descripción. El motor de análisis devuelve cuatro atributos: categoría, prioridad, resumen y respuesta sugerida. Las categorías disponibles son Acceso a la cuenta, Pagos y facturación, Problema técnico, Información general y Otros. La prioridad se clasifica como Alta, Media o Baja.

### Gestión de solicitudes
Cada registro recibe un identificador y fecha de creación. El operador puede consultar la tabla y cambiar el estado entre En proceso y Resuelta.

### Visualización y reportes
El dashboard presenta total de solicitudes, resueltas, en proceso y prioridad alta. La sección de reportes permite visualizar distribución por prioridad y descargar los registros en CSV.

### Automatización y DevOps
La exportación CSV se realiza desde la aplicación. El workflow de GitHub Actions instala dependencias y ejecuta `pytest`. Docker define la imagen y expone Streamlit en el puerto 8501.

## 6. Resultados esperados y validación
Los resultados que deben comprobarse durante la ejecución son:
- Registro y persistencia de solicitudes.
- Clasificación y respuesta sugerida en modo demo o mediante API real.
- Actualización de indicadores al registrar nuevos casos.
- Cambio de estado y descarga CSV.
- Ejecución satisfactoria de pruebas y construcción del contenedor.

**Completar después de ejecutar:** incluir capturas propias de Dashboard, Nueva solicitud con resultado, tabla de Solicitudes, Reporte CSV, ejecución de `pytest` y contenedor Docker activo. No afirmar que una prueba o despliegue fue exitoso sin haberlo ejecutado.

## 7. Impacto y conclusiones
El prototipo centraliza el registro y seguimiento de solicitudes y reduce tareas repetitivas de clasificación inicial y consolidación de reportes. La IA aporta una recomendación que requiere supervisión humana. La arquitectura modular permite ampliar el proyecto con autenticación, roles, notificaciones y métricas históricas.

## 8. Limitaciones
- SQLite está orientada a una demostración local y no a concurrencia elevada.
- La API requiere clave y conexión a internet.
- El modo demo usa reglas sencillas, no comprensión generativa.
- No se integra con correo, WhatsApp ni sistemas externos.
- Las respuestas sugeridas no se envían automáticamente.
