---
name: spec-implement
description: Implementa una spec numerada APROBADA (specs/spec-NN.md): solo ese paso, con código simple y comentado, verifica sus criterios y sugiere el commit. Si la spec no está APROBADO, no hace nada. Usar como "@spec-implement 01".
---

# Implementar una spec aprobada

1. Leé `specs/spec-NN.md`, `SPEC.md`, `PLAN.md` y `AGENTS.md` completos. Si la spec no existe, pará y pedí `@spec-paso NN`.
2. **Mirá el `Estado` de la spec:**
   - Si **no** dice `APROBADO`, pará y respondé solo: *"La spec-NN está en estado <estado>. Revisala y cambiá el Estado a APROBADO para que la implemente."* No toques ningún archivo.
   - Si dice `APROBADO`, seguí.
3. Antes de escribir, contá en 2 líneas qué vas a hacer y en qué archivos.
4. Escribí el código **más simple** que cumpla la spec. Es para alumnos que están aprendiendo:
   - Usá **exactamente** los nombres de la tabla "Nombres que hay que usar" de `PLAN.md`.
   - Hacé **solo** lo de esta spec: nada de "Fuera de este paso".
   - Sin clases, patrones ni dependencias que la spec no pida. Funciones cortas, nombres claros en español.
   - Comentarios según la sección "Cómo comentar" de `AGENTS.md`: docstring arriba del archivo, uno de una línea en cada función y un comentario corto arriba de cada bloque.
   - Las keys siempre desde `config.py` / `.env`.
5. Releé el archivo: ¿se entiende leyendo solo los comentarios? Si no, completalos.
6. Comprobá **cada criterio de aceptación** (corré la verificación y mostrá lo que salió) y marcalo `[x]` en la spec. Si uno falla, explicá en una oración qué pasó, arreglalo y volvé a comprobar.
7. Cuando todos están `[x]`: cambiá la spec a `Estado: IMPLEMENTADO` y marcá el paso con `[x]` en `PLAN.md`.
8. **Commit sugerido. No hagas `git commit` ni `git push`**: el commit lo hace el profesor. Completá la sección "Commit sugerido" de la spec y mostrala así:

   ```bash
   git add <los archivos que cambiaste, incluida la spec y PLAN.md>
   git commit -m "<tipo>: <qué se hizo, corto y en español> (spec-NN)"
   ```

   - `<tipo>`: `feat` (algo nuevo), `chore` (preparar o configurar), `test` (tests) o `docs` (README).
   - Debajo, una **descripción** de 2 o 3 líneas: qué cambió y por qué (sirve para el cuerpo del commit o la PR).
9. Terminá con un resumen de 3 líneas y **pará**. El siguiente paso es `@spec-paso siguiente`.
