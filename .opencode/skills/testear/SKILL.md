---
name: testear
description: Escribe y corre tests con pytest a partir de la sección "Casos de prueba" de SPEC.md, usando modelos falsos. Usar después de implementar.
---

# Testear a partir de la spec

1. Leé la sección **Casos de prueba** de `SPEC.md` y las reglas de `AGENTS.md`. Si existe la spec del paso de tests (`specs/spec-NN.md`) y está `APROBADO`, usá también sus criterios de aceptación.
2. Escribí **un test por caso** en `tests/`, con `pytest`. Es para alumnos, así que:
   - El nombre del test dice qué verifica (ej.: `test_reintenta_si_el_formulario_viene_mal`).
   - Un docstring de una línea explicando el caso en español simple.
   - Comentarios cortos para las partes que no se entienden solas (ej.: qué simula el modelo falso).
   - **Nunca llames a un modelo real**: usá un modelo falso (`RunnableLambda` o `FakeListChatModel`). Los tests no gastan tokens.
   - Para código async, usá `asyncio.run(...)` dentro del test.
3. Corré `python -m pytest -v`.
4. Si un test falla, explicá en una oración si el error está en el **test** o en el **código**, y arreglalo.
5. Al terminar, mostrá una tabla: caso de la spec → test → ✅ / ❌. Si existe el paso de tests en `PLAN.md`, marcalo con `[x]`.
6. Sugerí el commit, sin hacerlo: `git add tests/ pytest.ini` y `git commit -m "test: casos de prueba de la cadena"`, con 2 líneas de descripción.
