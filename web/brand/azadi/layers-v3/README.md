# azadi.asia map mark, v3, by component

The v3 map mark split into its parts, so each can be recoloured, moved or reused in any tool. Every component sits on the
same 2048 × 2048 canvas, so stacked files line up exactly.

| # | Component | Colour |
|---|---|---|
| 01 | Sea disc | paper `#f2ead9` |
| 02 | Land, Iran to Myanmar, no borders | madder `#9a3b32` |
| 03 | Third Pole contours (mountains) | indigo `#24324a`, edge 90 %, inner rings 60 % |
| 04 | Rivers leaving the Third Pole | paper (cream) `#f2ead9` |
| 05 | Star | marigold `#d39b3a`, indigo outline |
| 06 | Outer ring | indigo `#24324a` |

## Which file for which tool

| Tool | Use |
|---|---|
| Illustrator, Inkscape, Affinity Designer, Figma | `azadi-mark-layered.svg` (one named layer per component, fully vector) or `components/*.svg` |
| Canva | upload `components/*.svg` (vector, recolourable) or `components/*.png`, then stack them in order 01 → 06 |
| Photoshop, GIMP, Photopea, Krita, Affinity Photo | `azadi-mark-layered.psd` (six named pixel layers, transparent) |
| Anything else | `components/*.png` (2048 px, transparent) and `azadi-mark-layered.png` (all together) |
| QGIS | `azadi_mark.qgz` (styled project) on `azadi_mark.gpkg` |

Colours as hex and RGB are in `palette.txt`. Fonts used with the mark: Cormorant Garamond and Source Sans 3 (Google Fonts, SIL OFL).

## GIS data

`azadi_mark.gpkg` holds the geometry in metres, in a Lambert azimuthal equal-area projection centred on 80° E, 24° N,
clipped to a 2,700 km circle. Layers: `disc`, `land` (Natural Earth 50 m), `contours` (ring 0 is the Third Pole edge),
`rivers` (Natural Earth 50 m, named), `star`, `domain` (the shared Third Pole domain, unsimplified).

Rebuild: `python build/build_azadi_layers.py`, then
`"C:/Program Files/QGIS 4.2.3/bin/python-qgis.bat" build/build_azadi_qgis.py`.
