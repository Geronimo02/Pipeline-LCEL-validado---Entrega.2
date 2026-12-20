# Pre-entrega 2 — Pipeline de Procesamiento Validado (LangChain LCEL)

Pipeline asíncrono en Python 3.12+ que recibe un texto técnico (log de error o descripción de arquitectura) y extrae entidades validadas en un esquema Pydantic (`AnalisisTecnico`) usando **LangChain Expression Language (LCEL)** y reintentos automáticos (`.with_retry()`).

## Estructura del proyecto

```text
├── config.py          # Lee las variables del .env (Pydantic Settings)
├── schemas.py         # Modelo Pydantic AnalisisTecnico
├── chain.py           # Prompt, extractor, cadena LCEL, reintentos y process_text()
├── main.py            # Script de ejemplo asíncrono
├── tests/
│   ├── __init__.py
│   └── test_chain.py  # Tests unitarios con modelos falsos (sin gastar tokens)
├── pytest.ini
├── requirements.txt
├── .env.example
└── .gitignore
```

## Instalación y configuración

1. Crear y activar el entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

3. Configurar variables de entorno (copiando `.env.example` a `.env`):

```env
LLM_PROVIDER=mock
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
ANTHROPIC_API_KEY=
ANTHROPIC_MODEL=claude-3-5-haiku-latest
```

* Con `LLM_PROVIDER=mock` podés probar todo el flujo gratis y sin API key.
* Para usar modelos reales, cambiá `LLM_PROVIDER` a `openai` o `anthropic` y cargá la API key correspondiente en `.env`.

## Ejecución

Correr el script de ejemplo:

```powershell
python main.py
```

Ejemplo de salida JSON esperada:

```json
{
  "tecnologias": [
    "FastAPI",
    "Redis",
    "PostgreSQL"
  ],
  "nivel_de_criticidad": "alta",
  "resumen_tecnico": "API con caché en Redis y persistencia en PostgreSQL; cuello de botella en conexiones concurrentes."
}
```

## Tests

Correr la suite de pruebas unitarias (usa `RunnableLambda` como mock):

```powershell
python -m pytest -v
```
