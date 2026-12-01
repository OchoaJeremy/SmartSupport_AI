# SmartSupport AI

Prototipo académico de gestión inteligente de solicitudes mediante IA, automatización, visualización de datos y contenedores.

## Requisitos
- Python 3.11 o superior, o Docker Desktop.
- (Opcional) API Key de OpenAI para análisis generativo real.

## Ejecutar localmente (Windows)
1. Descomprime el proyecto y abre la carpeta en VS Code.
2. Abre Terminal > New Terminal.
3. Crea un entorno virtual:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
4. Instala dependencias:
   ```powershell
   pip install -r requirements.txt
   ```
5. (Opcional) Copia `.env.example` a `.env` y agrega tu `OPENAI_API_KEY`. Para cargar variables desde `.env`, instala `python-dotenv` (`pip install python-dotenv`) o configura la variable en PowerShell:
   ```powershell
   $env:OPENAI_API_KEY="tu_clave"
   ```
6. Ejecuta:
   ```powershell
   streamlit run app.py
   ```
7. Abre la URL local que muestra Streamlit (normalmente http://localhost:8501).

**Sin API Key:** la aplicación funciona en modo demostración con reglas locales. No requiere pagos ni conexión a OpenAI. En el informe y la sustentación debes diferenciar claramente el modo demo del análisis real con API.

## Ejecutar con Docker
1. Copia `.env.example` como `.env` (puede quedar vacío para modo demo).
2. En la terminal, ejecuta:
   ```powershell
   docker compose up --build
   ```
3. Abre http://localhost:8501.
4. Para detener:
   ```powershell
   docker compose down
   ```

## Pruebas y CI/CD
Instala dependencias y ejecuta `pytest -q`. GitHub Actions ejecuta estas pruebas en cada push o pull request a `main`/`master`.

## Estructura
- `app.py`: interfaz y navegación.
- `ai_engine.py`: análisis IA y modo demostración.
- `database.py`: persistencia SQLite.
- `automation.py`: exportación automatizada CSV.
- `tests/`: pruebas automatizadas.
- `.github/workflows/`: pipeline CI.

## Seguridad y límites
- Nunca publiques `.env` ni tu API Key en GitHub.
- El sistema genera recomendaciones; una persona debe revisarlas antes de enviarlas.
- No introducir datos personales o sensibles reales en la demostración.
- La clasificación por reglas en modo demo no es un modelo de IA; para demostrar IA generativa real configura una API Key válida.
