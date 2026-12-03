# 🖨️ PDF para imprimir

Todos los PDF se generan a partir del Markdown del repo: **no se editan a mano**. Si cambias un capítulo, vuelve a generar su PDF (`./pdf/generar.sh <nombre>`) y súbelos juntos.

## Hojas de campo

| PDF | Para qué | Sale de |
|---|---|---|
| [chuleta.pdf](chuleta.pdf) | Todas las recetas de la a6700 en **una cara** | [manejo 22 · Chuleta](../manejo-a6700/22-chuleta.md) |
| [chuleta-pixel.pdf](chuleta-pixel.pdf) | Las recetas del Pixel 10 Pro en **una cara** | [Pixel 13 · Chuleta](../manejo-pixel-10-pro/13-chuleta.md) |
| [chuleta-time-lapse.pdf](chuleta-time-lapse.pdf) | El time-lapse de una noche entera desde la ventana, en **una cara** | [time-lapse 6 · Chuleta](../time-lapse/06-chuleta.md) |
| [verificacion-in-situ.pdf](verificacion-in-situ.pdf) | Las comprobaciones de cada momento del día, de la cámara recién llegada a la noche de astro | [manejo 23 · Verificación in situ](../manejo-a6700/23-verificacion-in-situ.md) |
| [cuaderno-de-composicion.pdf](cuaderno-de-composicion.pdf) | 20 ejercicios de composición para tachar | [conceptos 8 · Cuaderno de composición](../conceptos/08-cuaderno-de-composicion.md) |

## Cada sección completa, en A4

| PDF | Sale de |
|---|---|
| [guia-conceptos.pdf](guia-conceptos.pdf) | [conceptos/](../conceptos/README.md) |
| [guia-manejo-a6700.pdf](guia-manejo-a6700.pdf) | [manejo-a6700/](../manejo-a6700/README.md) |
| [guia-retoques.pdf](guia-retoques.pdf) | [retoques/](../retoques/README.md) |
| [guia-manejo-pixel-10-pro.pdf](guia-manejo-pixel-10-pro.pdf) | [manejo-pixel-10-pro/](../manejo-pixel-10-pro/README.md) |
| [guia-time-lapse.pdf](guia-time-lapse.pdf) | [time-lapse/](../time-lapse/README.md) |

En estos PDF, los diagramas se sustituyen por una nota («se ve en la versión de GitHub») y los enlaces a otros archivos del repo pasan a texto.

## Cómo se generan

| Archivo | Qué hace |
|---|---|
| [`generar.sh`](generar.sh) | Sin argumentos, todo: la navegación de los capítulos, las cinco `guia-completa.md` y los 10 PDF. Con un nombre, solo ese PDF |
| [`generar-guia.sh`](generar-guia.sh) | Una sección: su navegación, su `guia-completa.md` y, salvo con `--no-pdf`, su PDF |
| [`guia.css`](guia.css) | El estilo de las secciones completas |
| [`estilo.css`](estilo.css) y [`compacto.css`](compacto.css) | El estilo de las hojas de campo; `compacto.css` hace que las tres chuletas quepan en una cara |

Necesitan `pandoc` y Google Chrome. Después, `python3 tools/comprobar.py` confirma que cada chuleta sigue en una página.

---

[🏠 Inicio](../README.md)
