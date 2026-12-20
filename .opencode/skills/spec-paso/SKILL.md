---
name: spec-paso
description: Escribe la spec numerada (specs/spec-NN.md) de UN paso de PLAN.md, con criterios de aceptación para que el profesor la apruebe antes de programar. Usar como "@spec-paso 1" o "@spec-paso siguiente".
---

# Spec de un paso del plan

Tu trabajo es escribir **una** spec chica para **un** paso del plan. **No escribas código.**

1. Leé `SPEC.md`, `PLAN.md` y `AGENTS.md` completos. Si falta `PLAN.md`, pará y pedí que primero se use `@plan`.
2. Elegí el paso: el que pidió el usuario o, si no dijo, el primero sin marcar `[ ]` en `PLAN.md`.
3. Si ya existe `specs/spec-NN.md` para ese paso, mostrala y no la reescribas, salvo que te lo pidan.
4. Mirá el código que dejaron los pasos anteriores, para que la spec encaje con lo que ya existe.
5. Escribí `specs/spec-NN.md` (NN = número del paso con dos cifras: 01, 02…) con esta plantilla, en español simple y frases cortas:

```markdown
# spec-NN · <título del paso>

**Estado:** PENDIENTE
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** N · **Archivos que toca:** `...`

## Qué se hace
2 a 4 líneas: qué se agrega o cambia y para qué.

## Nombres que se usan
Los de la tabla "Nombres que hay que usar" de `PLAN.md` que aparecen en este paso.

## Criterios de aceptación
- [ ] Un criterio por línea, que se pueda comprobar (qué tiene que pasar, no cómo programarlo).
- [ ] La verificación del paso: `<comando de PLAN.md>` → <lo que tiene que mostrar>.
- [ ] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
Lo que NO se hace todavía (le toca a otro paso).

## Commit sugerido
(lo completa `@spec-implement` al terminar)
```

6. Al terminar, mostrá un resumen de 3 líneas y decí:
   **"Revisá la spec. Si está bien, cambiá `Estado: PENDIENTE` por `Estado: APROBADO` y corré `@spec-implement NN`."**
   Pará ahí: no implementes nada.
