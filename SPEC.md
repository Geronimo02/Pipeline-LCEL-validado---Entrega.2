# SPEC · Extractor de información técnica

> Una **spec** (especificación) describe **qué** tiene que hacer el programa, en palabras simples, **antes** de escribir código.
> Sirve para pensar bien el problema y para que una IA (o un compañero) pueda construirlo sin adivinar.

## 1. Objetivo

Recibir un texto técnico suelto (un log de error, una descripción de arquitectura, un mensaje de un compañero) y devolver la información importante **ordenada y validada**.

## 2. Entrada

Un texto libre (`str`). Ejemplo:

```text
ERROR 503 en /api/pedidos: la API en FastAPI no responde en horario pico.
Redis devuelve timeouts y PostgreSQL llegó al máximo de conexiones.
```

## 3. Salida

Un objeto `AnalisisTecnico` con estos 3 campos:

| Campo | Tipo | Regla |
|---|---|---|
| `tecnologias` | lista de textos | No puede estar vacía |
| `nivel_de_criticidad` | texto | Solo `baja`, `media` o `alta` |
| `resumen_tecnico` | texto | Una o dos oraciones |

Ejemplo:

```json
{
  "tecnologias": ["FastAPI", "Redis", "PostgreSQL"],
  "nivel_de_criticidad": "alta",
  "resumen_tecnico": "API con caché en Redis y base PostgreSQL; se cae con muchas conexiones."
}
```

## 4. Cómo funciona

```
texto → prompt → modelo (con el formulario) → AnalisisTecnico
```

- Se usa una cadena de LangChain: `prompt | modelo.with_structured_output(AnalisisTecnico)`.
- El proveedor se elige en el `.env` con `LLM_PROVIDER`: `openai`, `anthropic` o `mock` (falso, gratis).
- La función principal es `async def process_text(texto) -> AnalisisTecnico | None`.

## 5. Qué pasa si algo falla

| Situación | Qué hace el programa |
|---|---|
| El modelo completa mal el formulario | Reintenta hasta **3 veces** (`.with_retry()`) |
| Sigue fallando después de 3 intentos | Muestra un error en el log y devuelve `None` |
| API key inválida, sin crédito o sin internet | Muestra un error en el log y devuelve `None` (no se cae) |

## 6. Archivos

| Archivo | Qué tiene |
|---|---|
| `schemas.py` | El formulario `AnalisisTecnico` (Pydantic) |
| `chain.py` | El prompt, el modelo, la cadena y `process_text()` |
| `main.py` | Un ejemplo que se puede correr |
| `tests/test_chain.py` | Los tests (con modelos falsos) |

Se parte de la carpeta de la pre-entrega 1. Qué archivos se quedan, cuáles cambian y en qué orden se construye está en [`PLAN.md`](./PLAN.md).

## 7. Casos de prueba

1. Con el modelo falso, devuelve un `AnalisisTecnico` con al menos una tecnología.
2. Si el modelo responde mal la primera vez y bien la segunda, reintenta y devuelve el resultado.
3. Si el modelo responde siempre mal, devuelve `None` sin romper el programa.

## 8. Fuera de alcance

- No guarda nada en una base de datos.
- No tiene interfaz web ni API.
- No analiza archivos: solo un texto por vez.
