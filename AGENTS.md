# Reglas del proyecto (para el agente de IA)

Este proyecto es para **alumnos que están aprendiendo**. El profesor tiene que poder explicar cada línea en clase.
Por eso, lo más importante es que el código sea **simple, corto y fácil de leer**.

## Cómo trabajar

1. Antes de programar, leé `SPEC.md` (qué hay que hacer) y `PLAN.md` (en qué orden).
   **Respetá la carpeta y los nombres de archivos, funciones y parámetros que figuran en `PLAN.md`**: no inventes otros ni agregues archivos que no estén ahí.
2. El flujo es siempre el mismo, **un paso por vez**:

   | Paso | Quién | Qué pasa |
   |---|---|---|
   | `@plan` | Agente | Escribe `PLAN.md` (conviene conversarlo antes en modo Plan) |
   | `@spec-paso N` | Agente | Escribe `specs/spec-NN.md` con sus criterios de aceptación. `Estado: PENDIENTE` |
   | Revisar | **Profesor** | Si está bien, cambia a `Estado: APROBADO` |
   | `@spec-implement N` | Agente | Implementa **solo** esa spec, verifica los criterios, la deja en `IMPLEMENTADO` y sugiere el commit |
   | Commit | **Profesor** | Hace el commit con el mensaje sugerido y sigue con el próximo paso |

3. **Nunca implementes una spec que no esté `APROBADO`.**
4. **Nunca hagas `git commit` ni `git push`.** Al terminar un paso, sugerí el comando y un mensaje con su descripción.
5. Si algo de la spec no está claro, **preguntá** en vez de inventar.

## Cómo escribir el código

- Python 3.12+, async (`async def` / `await`), Pydantic para los datos, LangChain con LCEL (`prompt | modelo | parser`).
- **Lo más simple que funcione.** Nada de clases, patrones, decoradores ni dependencias que la spec no pida.
- Funciones cortas (menos de 30 líneas), con nombres claros en español.
- Nada de "trucos": si una línea hace muchas cosas, partila en varias.
- Nunca escribas API keys en el código: se leen del `.env` con `config.py`.

## Cómo comentar (obligatorio)

El alumno tiene que poder leer **solo los comentarios** y entender qué hace cada parte del archivo.

- **Arriba de cada archivo**, un docstring corto: qué tiene el archivo y en qué parte del flujo está (`texto → prompt → modelo → AnalisisTecnico`).
- **Arriba de cada bloque** (el prompt, cada función, cada constante, cada `if` importante, cada `try/except`), un comentario corto que diga **qué hace y para qué**.
- **Cada función** lleva un docstring de una línea: qué recibe y qué devuelve.
- **Si una línea no se entiende sola**, va un comentario al lado (ej.: `min_length=1  # la lista no puede venir vacía`).
- **Si un import no es obvio**, comentá para qué se usa.
- Español simple, sin jerga. Si usás un término técnico (async, schema, retry), explicalo en el mismo comentario con palabras de todos los días.
- Si hay algo parecido en JavaScript/TypeScript, mencionalo (los alumnos vienen de JS): Pydantic ≈ Zod, `async`/`await` funcionan igual que en JS, `{texto}` ≈ `${texto}`.
- Numerá los bloques cuando siguen un orden (`# 1) PROMPT`, `# 2) MODELO`, `# 3) REINTENTOS`...).
- Comentarios **cortos**: una o dos líneas. Explican el *para qué*, no repiten el código.

Ejemplo del estilo que buscamos:

```python
# 1) PROMPT: arma el mensaje que le mandamos al modelo.
#    {texto} es un hueco que se completa al llamar a la cadena (como `${texto}` en JS).
prompt = ChatPromptTemplate.from_messages([...])
```

## Tests

- Usan modelos falsos (`RunnableLambda` o `FakeListChatModel`): **nunca** gastan tokens.
- Se corren con `python -m pytest -v`.
