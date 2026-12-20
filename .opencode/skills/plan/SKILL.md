---
name: plan
description: Escribe PLAN.md, el plan de implementación paso a paso a partir de SPEC.md. Usar después de @spec y antes de @spec-paso.
---

# Escribir el plan de implementación

Tu trabajo es escribir `PLAN.md`. **No escribas código.**

> Si el agente tiene **modo Plan** (OpenCode: tecla Tab → *Plan*; Claude Code: Shift+Tab → *plan mode*), primero se conversa el plan ahí, sin tocar archivos. Cuando está acordado, se pasa a **modo Build** y se corre `@plan` para escribirlo.

1. Leé `SPEC.md` y `AGENTS.md` completos. Si `SPEC.md` no existe, pará y pedí que primero se use `@spec`.
2. Arriba del plan, escribí dos secciones:
   - **Punto de partida**: si el proyecto sale de otro anterior, una tabla con cada archivo existente y qué se hace con él (♻️ se queda igual, ✏️ se modifica, 🗑️ se borra, 🆕 nuevo) y por qué, en una línea.
   - **Cómo queda la carpeta al final**: el árbol de carpetas con cada archivo marcado igual (♻️ ✏️ 🆕) y un comentario corto de qué tiene.
   - **Nombres que hay que usar**: una tabla con cada archivo, sus funciones/clases principales, sus parámetros y qué devuelven (también los nombres de los tests). Así el código sale igual para todos.
   - **Qué pide la consigna y dónde se cumple**: una tabla que une cada punto de la consigna con el archivo y el paso donde se resuelve.
3. Partí el trabajo en **pasos chicos**: cada paso toca **un archivo o una función**. Entre 5 y 10 pasos en total.
4. Ordená los pasos para que cada uno se pueda probar solo (primero la configuración, después los datos, después la lógica, al final los tests y el README).
5. Para cada paso escribí:
   - un checkbox y un título: `- [ ] **Paso N · Título (archivo)**`
   - la spec que le corresponde: `specs/spec-NN.md` (se escribe después, con `@spec-paso N`);
   - **qué hacer**, en 1 o 2 líneas simples;
   - **cómo verificarlo**: un comando que se pueda copiar y pegar y lo que tiene que mostrar.
6. Arriba del todo, explicá en 2 líneas para qué sirve el plan: hacer un paso por vez y no avanzar hasta que su verificación dé bien.
7. Al terminar, mostrá la lista de pasos y preguntá si está bien. El siguiente paso es `@spec-paso 1`.
8. Sugerí el commit (no lo hagas vos): `git add SPEC.md PLAN.md` y `git commit -m "docs: spec y plan de la pre-entrega"`.
