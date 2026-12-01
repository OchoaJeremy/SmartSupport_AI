# Propuesta inicial — SmartSupport AI

## 1. Título
Diseño e implementación de SmartSupport AI: solución automatizada para la clasificación y gestión de solicitudes de atención.

## 2. Problema
En equipos de atención, la recepción y clasificación manual de solicitudes puede producir demoras, criterios diferentes para priorizar casos y dificultad para consolidar información de seguimiento. Esto afecta la eficiencia operativa y la visibilidad del volumen de trabajo.

## 3. Objetivo general
Desarrollar un prototipo web que apoye la gestión de solicitudes mediante análisis asistido por inteligencia artificial, almacenamiento estructurado, generación de reportes y prácticas de integración continua con contenedores.

## 4. Objetivos específicos
- Implementar un formulario para registrar solicitudes de soporte.
- Analizar el contenido de cada solicitud para proponer categoría, prioridad, resumen y respuesta.
- Almacenar los registros en una base de datos SQLite.
- Visualizar indicadores y distribución de solicitudes.
- Automatizar la exportación de reportes y la ejecución de pruebas.
- Empaquetar la aplicación mediante Docker y configurar un pipeline CI.

## 5. Tecnologías seleccionadas
- Python y Streamlit: lógica de aplicación e interfaz web.
- API de OpenAI: análisis generativo y generación de respuestas sugeridas.
- SQLite: persistencia local de solicitudes.
- Docker: contenedorización y portabilidad de ejecución.
- GitHub Actions y pytest: integración continua y validación automatizada.
- Pandas/CSV: consolidación y exportación de datos.

## 6. Alcance
El prototipo permite registrar, clasificar, consultar, actualizar el estado y exportar solicitudes. La recomendación generada por IA es una ayuda para el operador y no se envía automáticamente al cliente.
