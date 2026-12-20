# PLAN · Extractor de información técnica

> El **plan de implementación** dice **en qué orden** se construye lo que pide `SPEC.md`.
> Cada paso es chico (un archivo o una función) y tiene una **verificación**: no se pasa al siguiente hasta que la verificación da bien.
> Así, si algo falla, sabemos exactamente en qué paso fue.
>
> Cada paso tiene su **spec** en `specs/spec-NN.md` (con criterios de aceptación). Se trabaja así: `@spec-paso N` → el profesor la aprueba (`Estado: APROBADO`) → `@spec-implement N` → commit → siguiente paso.

## Punto de partida: la pre-entrega 1

No arrancamos de cero: copiamos la carpeta de la **pre-entrega 1** y la transformamos.
LangChain ya trae los clientes, la fábrica y los reintentos que escribimos a mano, así que esos archivos se van.

| Archivo de la pre-entrega 1 | Qué hacemos | Por qué |
|---|---|---|
| `config.py` | ♻️ Se queda **igual** | Sigue leyendo el `.env` (`LLM_PROVIDER` y las keys) |
| `.env` y `.env.example` | ♻️ Se quedan **igual** | Mismas variables |
| `.venv/` | 🗑️ Si vino copiado, se borra y se crea uno nuevo | Un entorno virtual no funciona si se lo copia a otra carpeta. Si ya se creó en esta carpeta, se deja |
| `.gitignore` | ✏️ Se le agrega una línea | `.pytest_cache/` |
| `requirements.txt` | ✏️ Se le agregan librerías | `langchain-openai`, `langchain-anthropic`, `pytest` |
| `schemas.py` | ✏️ Se **reemplaza** el contenido | Ahora tiene el formulario `AnalisisTecnico` |
| `main.py` | ✏️ Se **reemplaza** el contenido | Ahora analiza un log de error |
| `base.py`, `cliente_openai.py`, `cliente_anthropic.py`, `cliente_mock.py`, `fabrica.py`, `versiones/` | 🗑️ Se **borran** | LangChain ya trae `ChatOpenAI`, `ChatAnthropic` y `.with_retry()` |
| `chain.py`, `tests/`, `pytest.ini` | 🆕 **Nuevos** | La cadena y sus tests |

## Cómo queda la carpeta al final

```
pre-entrega-2/
├── config.py           ♻️ de la pre-entrega 1, sin cambios
├── schemas.py          ✏️ el formulario AnalisisTecnico (Pydantic)
├── chain.py            🆕 prompt | modelo + reintentos + process_text()
├── main.py             ✏️ el ejemplo que se puede correr
├── tests/
│   ├── __init__.py     🆕 vacío (le dice a Python que es una carpeta de código)
│   └── test_chain.py   🆕 los tests, con modelos falsos
├── pytest.ini          🆕 le dice a pytest dónde buscar el código
├── requirements.txt    ✏️ + langchain-openai, langchain-anthropic, pytest
├── .env.example        ♻️ sin cambios
├── .env                ♻️ sin cambios (¡nunca se sube!)
├── .gitignore          ✏️ + .pytest_cache/
├── specs/              🆕 spec-01.md … spec-08.md: una spec por paso, con sus criterios
├── SPEC.md · PLAN.md · AGENTS.md · .opencode/   (para trabajar con IA)
└── README.md           ✏️ cómo correrlo + ejemplo de salida JSON
```

## Nombres que hay que usar (no cambiarlos)

Así todos los alumnos tienen el mismo código, y los tests encuentran lo que buscan.

| Archivo | Nombre | Qué es | Qué recibe → qué devuelve |
|---|---|---|---|
| `schemas.py` | `AnalisisTecnico` | El formulario (clase Pydantic) | Campos: `tecnologias`, `nivel_de_criticidad`, `resumen_tecnico` |
| `chain.py` | `prompt` | La plantilla del mensaje | `{"texto": "..."}` → mensajes para el modelo |
| `chain.py` | `crear_extractor()` | Elige el modelo según `LLM_PROVIDER` | nada → modelo que responde un `AnalisisTecnico` |
| `chain.py` | `extractor_falso(mensajes)` | El modelo falso (para `mock` y los tests) | mensajes → siempre el mismo `AnalisisTecnico` |
| `chain.py` | `crear_cadena(extractor=None)` | Arma `prompt \| extractor.with_retry(...)` | un extractor opcional (los tests pasan uno falso) → la cadena |
| `chain.py` | `async process_text(texto, cadena=None)` | La función principal | un texto → `AnalisisTecnico` o `None` si falla |
| `main.py` | `async main()` | El ejemplo que se corre | analiza un log e imprime el JSON |
| `tests/test_chain.py` | `test_devuelve_un_analisis_valido` | Caso de prueba 1 de la spec | — |
| `tests/test_chain.py` | `test_reintenta_si_el_formulario_viene_mal` | Caso de prueba 2 de la spec | — |
| `tests/test_chain.py` | `test_si_siempre_falla_devuelve_none` | Caso de prueba 3 de la spec | — |

> `crear_cadena` y `process_text` aceptan un parámetro opcional para que los tests les pasen un modelo falso. Es como inyectar un mock en Jest.

## Qué pide la consigna y dónde se cumple

| La consigna pide | Dónde está | Paso |
|---|---|---|
| Esquema Pydantic con validación | `schemas.py` → `AnalisisTecnico` | 2 |
| Cadena LCEL con `with_structured_output` | `chain.py` → `crear_extractor()` + `crear_cadena()` | 4 y 5 |
| Reintentos si falla la validación (`with_retry`) | `chain.py` → `crear_cadena()` | 5 |
| Función async `process_text()` con logs de éxito y error | `chain.py` → `process_text()` | 5 |
| Script de prueba | `main.py` (y los tests) | 6 y 7 |
| README con un ejemplo de salida JSON | `README.md` | 8 |

## Pasos

Para cada paso: `@spec-paso N` → aprobar la spec → `@spec-implement N` → commit.
El agente marca `[x]` cuando el paso pasó todos sus criterios.

- [ ] **Paso 1 · Preparar la carpeta (a partir de la pre-entrega 1)**
  - Spec: `specs/spec-01.md`
  - Borrar `base.py`, los 3 `cliente_*.py`, `fabrica.py` y las versiones intermedias (`versiones/` o `fabrica_v1_*.py`, si existen).
  - Si el `.venv` vino copiado de otra carpeta, borrarlo y crear uno nuevo (`python -m venv .venv`): un entorno virtual no funciona si se lo cambia de carpeta. Si ya existe uno creado en esta carpeta (está activo), **dejarlo**.
  - Agregar a `requirements.txt`: `langchain-openai`, `langchain-anthropic` y `pytest`, e instalarlos con `pip install -r requirements.txt`.
  - Agregar `.pytest_cache/` al `.gitignore`.
  - Verificar: `python -c "from config import settings; print(settings.llm_provider)"` → muestra `mock` (o el proveedor de tu `.env`).

- [ ] **Paso 2 · El formulario (`schemas.py`)**
  - Spec: `specs/spec-02.md`
  - Reemplazar el contenido por `AnalisisTecnico` con `tecnologias` (lista no vacía), `nivel_de_criticidad` (baja, media o alta) y `resumen_tecnico`.
  - Verificar: crear uno con criticidad `"urgente"` tiene que dar `ValidationError`.

- [ ] **Paso 3 · El prompt (`chain.py`, archivo nuevo)**
  - Spec: `specs/spec-03.md`
  - Un `ChatPromptTemplate` con un mensaje *system* (las instrucciones) y uno *human* con el hueco `{texto}`.
  - Verificar: `python -c "from chain import prompt; print(prompt.invoke({'texto': 'Redis no responde'}).to_string())"` → muestra los 2 mensajes.

- [ ] **Paso 4 · El modelo (`chain.py`)**
  - Spec: `specs/spec-04.md`
  - `crear_extractor()`: según `LLM_PROVIDER` devuelve OpenAI o Anthropic con `with_structured_output(AnalisisTecnico)`, o `RunnableLambda(extractor_falso)` para `mock`.
  - `extractor_falso(mensajes)`: devuelve siempre el mismo `AnalisisTecnico` (sin key, sin gastar).
  - Verificar: `python -c "from chain import crear_extractor; print(crear_extractor().invoke('hola'))"` → muestra un `AnalisisTecnico`.

- [ ] **Paso 5 · La cadena y los reintentos (`chain.py`)**
  - Spec: `specs/spec-05.md`
  - `crear_cadena(extractor=None)`: `prompt | extractor.with_retry(...)` (hasta 3 intentos si el formulario viene mal). Si no le pasan extractor, usa `crear_extractor()`.
  - `process_text(texto, cadena=None)`: async, usa `ainvoke`, escribe un log de éxito o de error y devuelve `None` si todo falla (no rompe el programa).
  - Verificar: `python -c "import asyncio; from chain import process_text; print(asyncio.run(process_text('Redis no responde')))"` → muestra un `AnalisisTecnico`.

- [ ] **Paso 6 · El ejemplo (`main.py`)**
  - Spec: `specs/spec-06.md`
  - Reemplazar el contenido: analiza un log de error de ejemplo e imprime el resultado como JSON.
  - Verificar: `python main.py` → muestra el JSON con los 3 campos.

- [ ] **Paso 7 · Los tests (`tests/` y `pytest.ini`, nuevos)**
  - Spec: `specs/spec-07.md`
  - Un test por cada caso de prueba de `SPEC.md`, con los nombres de la tabla de arriba y modelos falsos (le pasan el modelo falso a `crear_cadena`).
  - `tests/__init__.py` vacío y `pytest.ini` con `pythonpath = .`.
  - Verificar: `python -m pytest -v` → `3 passed`.

- [ ] **Paso 8 · El README**
  - Spec: `specs/spec-08.md`
  - Reemplazar el contenido: cómo instalarlo, cómo correrlo y un ejemplo de salida JSON.
  - Verificar: seguir el README en una carpeta nueva y que funcione.
