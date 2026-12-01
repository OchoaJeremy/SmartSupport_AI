# Guion de video — máximo 5 minutos

**0:00–0:30 | Presentación**
“Presentamos SmartSupport AI, un prototipo para apoyar la gestión de solicitudes de atención mediante análisis inteligente, almacenamiento y automatización.”

**0:30–1:00 | Problema y objetivo**
“Clasificar manualmente cada solicitud puede consumir tiempo y dificultar la priorización. Nuestro objetivo es centralizar el registro y asistir la clasificación inicial.”

**1:00–2:30 | Demostración**
- Mostrar Dashboard.
- Entrar a Nueva solicitud.
- Registrar un ejemplo: “No puedo ingresar a mi cuenta y necesito recuperar mi contraseña”.
- Ejecutar análisis.
- Explicar categoría, prioridad, resumen y respuesta sugerida.
- Mostrar el registro en Solicitudes y cambiar su estado.

**2:30–3:15 | Tecnologías**
“Utilizamos Python y Streamlit para la aplicación, OpenAI API para análisis generativo cuando se configura una clave, SQLite para persistencia, y CSV para reportes.”

**3:15–4:15 | DevOps**
- Mostrar Dockerfile y `docker-compose.yml`.
- Mostrar workflow de GitHub Actions.
- Si se ejecutó, mostrar resultado real de `pytest` y el contenedor activo.

**4:15–5:00 | Cierre**
“SmartSupport AI demuestra cómo integrar IA, automatización, visualización y contenedores en una solución funcional. La recomendación de IA se mantiene bajo revisión humana.”

**Importante:** no afirmar que OpenAI, Docker o GitHub Actions funcionaron si no se han ejecutado y verificado.
