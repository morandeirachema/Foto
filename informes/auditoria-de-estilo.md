# Auditoría de estilo y orden de cada carpeta (30 de noviembre de 2026)

## Lo que pidió el dueño

«Ordena y refactoriza cada carpeta y contenido para que sea más fácil de encontrar y seguir, e intenta que las guías sean lo más profesionales posible sin invenciones.» La numeración de los capítulos se mantiene (decisión del dueño ese día).

## Cómo se auditó

Con scripts sobre la prosa de los 69 capítulos, los índices y los documentos de la raíz (sin código, enlaces ni URL): comillas, unidades y decimales, frases escritas para un viaje concreto, anglicismos, mayúsculas de énfasis, fuentes vagas, títulos de nivel 1, nombres de lugar y las cifras que se repiten entre capítulos (ISO de astro, Kelvin, búfer, invarianza ISO, hiperfocal, equipaje). Después se leyó el contexto de cada caso antes de cambiarlo.

## Lo encontrado y lo hecho

| Hallazgo | Qué se hizo |
|---|---|
| Unas 60 frases escritas para el viaje a Namibia en guías que deben valer para cualquier salida («cada ajuste que toca este viaje», «la botonera del viaje», «en el viaje, eso pasa solo los días 11–14») | Reescritas en general. Namibia queda solo donde aporta: las 2.731 fotos medidas, la lección del JPEG, el polvo y el kit del primer viaje (manejo 15) |
| Los Kelvin de los preajustes de Sony (5200/6000/7000 K) aparecían como dato, y Sony no los publica | Con **≈** en conceptos 4, manejo 11 y la autoevaluación; el capítulo ya decía que son aproximados |
| [El AF a fondo](../manejo-a6700/17-af-y-exposicion-a-fondo.md) decía estar verificado con «la práctica de especialistas», sin fuente, y citaba tres referencias que el capítulo no usa | Ahora dice qué se comprobó y con qué (la Guía de ayuda y el análisis de Dustin Abbott); fuera las tres referencias sueltas (siguen en los maestros y el atlas) |
| [`sources/README.md`](../sources/README.md) tenía dos enlaces rotos a nombres de archivo antiguos, y `comprobar.py` no revisaba esa carpeta | Corregidos, y `comprobar.py` ya la revisa |
| 574 comillas rectas junto a 57 angulares | Todas «angulares» (y “inglesas” dentro de ellas); `30"` y `6,3"` se quedan: son segundos y pulgadas |
| «Help Guide» y «Guía de ayuda», «review», «budget», «game drive», «checklist», «look» | «Guía de ayuda» (con «en inglés» si el enlace va a esa versión), «análisis», «económico», «salida nocturna con foco», «la lista», «estilo». *Hide*, *peaking*, *bokeh*, *power bank* y *bean bag*, en cursiva |
| Decimales con punto (0.5x, 1.5x, ƒ/1,68 en el Pixel) y mayúsculas de énfasis (ES, ESA, SIEMPRE, CADA, GUARDADO…) | Coma decimal; los números f, con punto en todo el repo (f/1.8, como en la cámara); negrita en vez de mayúsculas. Los títulos del cuaderno (VER, ENCUADRAR…) en minúscula |
| Lugares de Namibia en consejos generales del atlas (Cape Cross, Walvis Bay) | Generalizados («una colonia de lobos marinos») |
| Capítulos de 200 a 1.283 líneas sin un mapa al principio | Línea **«En este capítulo»** con enlaces a sus apartados en los 23 capítulos largos. La genera [`tools/indices.py`](../tools/indices.py) al ejecutar `./pdf/generar.sh`, y `comprobar.py` avisa si se desfasa |
| Las fuentes de retoques ([capítulo 20](../retoques/20-fuentes.md)) eran una lista sin apartados | Un apartado por grupo de herramientas, con su enlace |
| El índice de retoques no decía el nivel de cada capítulo | Columna de nivel y leyenda, como en las demás secciones |
| La carpeta `pdf/` no explicaba qué es cada PDF | [`pdf/README.md`](../pdf/README.md): cada PDF, para qué sirve, de qué capítulo sale y cómo se genera |
| Las cifras que se repiten entre capítulos | Coinciden: astro a 20 s, f/1.8, ISO 1600 (3200 si sale oscura) y 3900 K; búfer de 23 RAW sin pérdida; invarianza ISO solo en RAW; hiperfocal del 11 mm a f/1.8 de unos 4 m; 20 kg en avioneta. Una frase de conceptos 3 («ISO 3200» a secas) se aclaró |

## Lo que vigila ahora `comprobar.py`

Además de lo anterior: comillas rectas en el texto, «este viaje», «Help Guide» y «budget», y que la línea «En este capítulo» esté al día. Las reglas de estilo están en `CLAUDE.md` § Estilo.

## Lo que no se tocó

- **La numeración de los capítulos**, por decisión del dueño.
- **Los informes y las notas de investigación**: son documentos fechados que citan las fuentes tal cual (con sus comillas, en inglés a menudo).
- **Los títulos de retoques y del Pixel** siguen su propio formato («Título: subtítulo» o solo el título), distinto del «Título — subtítulo» de conceptos y manejo. Cambiarlos obligaría a renombrar las tablas de los índices sin ganar nada al leer.
- **Los datos sin fuente de la prioridad 3** de la verificación del 22 de noviembre (horarios de fauna, valores de fábrica, precios): siguen en [PENDIENTES § 5](../PENDIENTES.md#5--datos-y-decisiones), porque solo se pueden cerrar con la cámara o con el operador de cada viaje.
