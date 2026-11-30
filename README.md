# Recetario Mirtinki

Digitalización del cuaderno de recetas de Mirta, página por página: 150 recetas (52 saladas y 98 dulces) con la foto original debajo de cada una.

- `index.html` – el sitio (estático, se abre directo o se publica en Vercel/GitHub Pages).
- `img/` – las 155 fotos del cuaderno, en el orden original.
- `recetas.txt` – la transcripción, fácil de editar. Después de editar, correr `python3 build.py` para regenerar `index.html`.
- `template.html` – diseño del sitio.

Formato de `recetas.txt`:

```
=== Título
@ salado | dulce
fotos: 12,13
tags: armenia,principal,veg
# Subtítulo
- ingrediente
Texto libre (preparación)
```

Criterio de transcripción: se corrigió la ortografía pero se respetaron las cantidades y explicaciones tal como están escritas, sin completar ni estimar lo que falta. Donde el texto es dudoso se marcó con "(sic)".

Etiquetas disponibles (`tags:`): armenia, internacional, navidad, pascua, te, principal, picar, ensaladas, panes, budines, tortas, masitas, postres, veg, sintrigo.
