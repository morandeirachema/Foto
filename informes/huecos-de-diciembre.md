# Huecos del repo (8 de diciembre de 2026)

## Qué se comprobó

El dueño pidió buscar huecos y auditar el repo, después de añadir la sección time-lapse (3 de diciembre) y de fusionar a6700-namibia en `sources/` (7 de diciembre).

- **`tools/comprobar.py`:** sin errores (75 capítulos, 72 pendientes abiertas antes de este informe, 67 preguntas).
- **Generados:** los cinco `guia-completa.md`, vueltos a generar en una copia aparte, son idénticos a los del repo.
- **Cifras cruzadas:** la hiperfocal (las tablas de óptica § 5 y el 1,7–12,7 m de la calle), la regla NPF, el ISO-invariante desde ~320–400 y los términos que el estilo prohíbe. No ha vuelto ninguna cifra ya corregida.
- **Enlaces externos:** se pidieron las 677 URL de los archivos Markdown (sin `sources/`). Responden 587. Casi todos los 403 y 429 son sitios que bloquean a los programas (Sony, DPReview, PetaPixel, Photography Life, B&H, mpb.com): se abren en un navegador. Los 404 y el 410 están solo en `notas-de-investigacion/`, donde ya figuran como retirados. En las guías, solo Tokyo Foto Awards ([los maestros](../conceptos/11-los-maestros.md#calle)) no respondió desde aquí (una vez dio un 301 a los 40 s): se deja y se comprueba a mano.
- **El test interactivo:** la colección `respuestas` está vacía; no hay fallos que usar para reforzar capítulos.

## Los huecos

| Hueco | Qué se ha hecho |
|---|---|
| **Retoques 15** («Disparar mejores JPEG») no estaba en la [RUTA](../RUTA.md) ni en el [INDICE](../INDICE.md): solo se llegaba desde otros capítulos | En la etapa 2 de la RUTA («Disparar pensando en el retoque») y en el INDICE (problema «En JPEG» y pregunta nueva) |
| **El Pixel** tenía una sola entrada en el INDICE (el capítulo 1 de 13) | Enlaces «con el móvil» en safari, estrellas, estelas y paisaje; la fila del móvil con sus recetas, el zoom, la IA, el RAW y la chuleta; dos problemas nuevos (aspecto de dibujo con mucho zoom, movida de noche) |
| **Personas y retrato** no tenía fila en el INDICE, aunque el contenido existe repartido | Fila nueva: el Viltrox, el retrato con luz de ventana, el Pixel, el histograma de un retrato, el atlas, la ética de retoques 14.4 y el ejercicio del Viltrox |
| **El Viltrox** daba 10–13 s para estrellas (regla del 500) sin decir que la NPF da ~7 s al 100 %, como sí hace `conceptos/09` | [Manejo 16](../manejo-a6700/16-viltrox-25mm.md#astro-con-el-25-mm-cuándo-sí-y-cuándo-no): las dos cifras y cuándo vale cada una |
| **Sin receta de retrato con la a6700**, ni las herramientas de retrato de Luminar en retoques | El dueño decidió el mismo día que **no, de momento** (en [PENDIENTES](../PENDIENTES.md#hechas), «Hechas»). Si se retoma, las herramientas de Luminar hay que confirmarlas antes en la documentación de Skylum |
| **Sin receta de paisaje de día**: la chuleta tiene la columna «Paisaje» (A, f/8) y ningún capítulo de manejo la explica | Decisión del dueño (la guía de paisaje de a6700-namibia no se trajo a propósito): PENDIENTES § 5 |
| **Lluvia y humedad** para los destinos que vienen (monzón de Sri Lanka, Pantanal): solo hay menciones sueltas | Decisión del dueño: PENDIENTES § 5 |
| **El plan del time-lapse** solo da las horas de luz de diciembre | Decisión del dueño: PENDIENTES § 5 |
| **Editar las fotos del Pixel en Luminar** (Ultra HDR, DNG): retoques no lo trata | Depende de que Luminar abra el DNG ([PENDIENTES § 4](../PENDIENTES.md#4--con-el-pixel-en-la-mano)) |

## Segunda pasada (9 de diciembre)

Comprobaciones que `tools/comprobar.py` no hace: cada capítulo en la RUTA y el INDICE, los títulos de los README, la plantilla de las recetas, las fuentes de retoques y del Pixel, el glosario, las cifras cruzadas (las tablas de hiperfocal, el enfoque por zonas de 1,7–12,7 m, la NPF y la receta B, recalculadas: cuadran), los PDF frente a sus orígenes y el test interactivo (67 preguntas, en sincronía con AUTOEVALUACION; la colección `respuestas` sigue vacía).

| Hueco | Qué se ha hecho |
|---|---|
| **El INDICE** no llevaba a la exposición, a Luminar desde cero, a la ficha de herramientas, a las recetas, a las preguntas frecuentes ni a los atajos, ni a la chuleta del Pixel, al cuaderno de composición ni a la noche del time-lapse | Preguntas nuevas en «Para empezar», «Al editar» y «Para entender y mejorar», y dos problemas del time-lapse (saltos de brillo o color, serie cortada) |
| **El glosario** no tenía gris medio, HDR ni *bokeh* (se usan en 16, 14 y 7 sitios); escribía «Buffer» cuando el texto dice «búfer»; *hide* salía dos veces | Las tres entradas, «Búfer» y una sola entrada de *hide* |
| **Vídeo** en el Pixel de [safari de día](../manejo-a6700/06-safari-diurno.md#y-el-pixel-mientras-tanto) («los clips de 4K del recuerdo», el *timelapse* del móvil), contra la decisión de no tratar el vídeo | Quitado |
| **Fuentes de retoques 9** (los requisitos de Starry Landscape Stacker, la página de Sequator, las normas de los NLPA) que no estaban en el [capítulo 20](../retoques/20-fuentes.md) | Añadidas |
| «Review» en una referencia de [mejoras de equipo](../manejo-a6700/18-mejoras-de-equipo.md#referencias) | «Análisis» |

Se dejan como están, por ser menores o de criterio:

- **«Luz de día» y `Luz diurna`:** [conceptos 4](../conceptos/04-balance-de-blancos.md) avisa de que la guía llama «Luz de día» al preajuste `Luz diurna`, pero las tablas de ajustes de [manejo 11](../manejo-a6700/11-time-lapse-del-cielo.md) y la idea 8 de [manejo 14](../manejo-a6700/14-fotos-en-casa.md) usan «Luz de día» donde [time-lapse 3](../time-lapse/03-los-ajustes.md) pone el nombre de la pantalla.
- **«Timelapse» y «time-lapse»** conviven en manejo y en el glosario; la sección y los títulos usan «time-lapse».
- **[Manejo 9](../manejo-a6700/09-estrellas-con-tierra.md)** no tiene apartado «Ejercicio»: las tres noches hacen de ejercicio.
- **El test interactivo** conserva comillas rectas en tres enunciados (c3, e3-3, e3-6); se corrigen la próxima vez que se republique.

## Lo que ya estaba pendiente

Sin cambios, en PENDIENTES § 5: las guías de archivo y copias de a6700-namibia, un capítulo de Luminar con RAW, el Viltrox en la chuleta y las preguntas del Pixel en la autoevaluación (el Pixel y el time-lapse siguen sin preguntas, como dice la RUTA). Y lo de siempre: nada se ha probado en la cámara ni en Luminar.
