---
name: spec
description: Escribe o actualiza SPEC.md a partir de una idea, antes de programar. Usar cuando hay que definir qué tiene que hacer un programa.
---

# Escribir la spec

Tu trabajo es escribir `SPEC.md`. **No escribas código.** La spec la van a leer alumnos que están aprendiendo: tiene que ser simple y clara.

1. Leé la idea del usuario. Si falta algo importante (qué entra, qué sale, qué pasa si falla), hacé **como máximo 3 preguntas** cortas.
2. Escribí `SPEC.md` en español simple, con estas secciones:
   1. **Objetivo**: qué problema resuelve, en 1 o 2 oraciones.
   2. **Entrada**: qué recibe, con un ejemplo.
   3. **Salida**: qué devuelve, con una tabla de campos (nombre, tipo, regla) y un ejemplo en JSON.
   4. **Cómo funciona**: el flujo en una línea (ej.: `texto → prompt → modelo → resultado`).
   5. **Qué pasa si algo falla**: tabla de situación → qué hace el programa.
   6. **Archivos**: qué archivo tiene qué cosa.
   7. **Casos de prueba**: lista numerada, cada caso verificable.
   8. **Fuera de alcance**: lo que NO se hace.
3. Frases cortas. Nada de jerga sin explicar.
4. Al terminar, mostrá un resumen de 3 líneas y preguntá si hay que cambiar algo. El siguiente paso es `@plan`.
