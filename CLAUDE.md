# Recetario Mirtinki: instrucciones para Claude

Sitio estático con el cuaderno de recetas de Mirta. Publicado como artifact de Claude:
https://claude.ai/artifact/CfCDSdcG96XjQ5YxoWtkCF (compartido con cualquiera que tenga el link).

## Fuente de verdad
- `recetas.txt`: todas las recetas. `python3 build.py` genera `index.html` a partir de `template.html`.
- `img/NNN.jpg`: fotos del cuaderno. `img/ig/`: capturas de recetas de Instagram.

## Agregar una receta de Instagram (la manda Lusiné o su mamá)
1. Instagram no se puede abrir desde la sesión (pide login). Pedir capturas de pantalla del Reel
   y/o el texto de la descripción. Si la receta solo se dice en el video, pedir que la dicten o escriban.
2. Guardar las capturas como `img/ig/<slug>-1.jpg`, `-2.jpg`… (girar si hace falta, máx. 1400 px, JPEG ~72).
3. Agregar al final de `recetas.txt`:
   ```
   === Nombre de la receta
   @ salado | dulce
   fotos: <slug>-1.jpg,<slug>-2.jpg
   tags: instagram,<tipo>,<otras etiquetas que correspondan>
   link: https://www.instagram.com/reel/...
   - ingrediente
   Preparación…
   ```
   La etiqueta `instagram` es obligatoria. Mismo criterio que el cuaderno: corregir ortografía,
   no inventar ni estimar cantidades que no estén.
4. `python3 build.py`, commit y push a `main`.
5. Republicar el artifact (mismo URL): armar la página para el artifact a partir de `index.html`
   (el `<title>`, el meta `claude:viewport-fit-sides` y el contenido de head + body sin el esqueleto)
   y publicarla con `url` del artifact, incluyendo en `files` las capturas nuevas `img/ig/...`.

Etiquetas válidas: armenia, internacional, instagram, navidad, pascua, te, principal, picar,
ensaladas, panes, budines, tortas, masitas, postres, bebidas, veg, sintrigo.
