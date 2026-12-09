<div align="center">

# 🗓️ Novedades

### Qué ha cambiado en el repo y cuándo, para revisarlo sin leerlo entero

</div>

---

Lo más reciente, arriba. Cada entrada dice **qué** cambió y **dónde mirarlo**. El detalle está en el historial de git; lo que queda por comprobar, en [PENDIENTES](PENDIENTES.md).

## 9 de diciembre de 2026

Segunda pasada de huecos ([informe](informes/huecos-de-diciembre.md#segunda-pasada-9-de-diciembre)):

- El [índice](INDICE.md) enlaza ahora la exposición, Luminar desde cero, la ficha de cada herramienta, las recetas, las preguntas frecuentes, los atajos, el cuaderno de composición, la chuleta del Pixel y la noche del time-lapse, y suma dos problemas del time-lapse (saltos y serie cortada).
- El [glosario](conceptos/13-glosario.md) gana **gris medio**, **HDR** y ***bokeh***; «Buffer» pasa a «Búfer» y sobraba una de las dos entradas de *hide*.
- [Safari de día](manejo-a6700/06-safari-diurno.md#y-el-pixel-mientras-tanto): fuera los clips de vídeo del Pixel (el repo no trata el vídeo).
- [Las fuentes de retoques](retoques/20-fuentes.md) citan también los requisitos de Starry Landscape Stacker, la página de Sequator y las normas de los NLPA, que ya usaba el capítulo 9.

## 8 de diciembre de 2026

**Huecos del repo** ([informe](informes/huecos-de-diciembre.md))
- El [índice](INDICE.md) enlaza ahora el Pixel tema por tema («con el móvil»), tiene una fila de **personas y retrato** y dos problemas nuevos del móvil.
- [Disparar mejores JPEG](retoques/15-disparar-mejores-jpeg.md) entra en la etapa 2 de la [ruta](RUTA.md).
- [El Viltrox](manejo-a6700/16-viltrox-25mm.md#astro-con-el-25-mm-cuándo-sí-y-cuándo-no) da también los ~7 s de la regla NPF para las estrellas al 100 %.
- Tres decisiones nuevas en [PENDIENTES § 5](PENDIENTES.md#5--datos-y-decisiones): una receta de paisaje de día, la lluvia y la humedad de los próximos destinos y el time-lapse en otras épocas. La receta de retrato queda descartada de momento.

## 7 de diciembre de 2026

**a6700-namibia, fusionado en [`sources/a6700-namibia/`](sources/a6700-namibia/README.md)**
- El repo de la guía del viaje a Namibia ya no está en GitHub. Entra aquí entero y tal cual: sus 61 archivos y su historia (87 commits, hasta `a5252c3`, que aquí es `197a951`: mismo contenido, con el dueño como autor de todos). Qué es cada cosa, en [`sources/`](sources/README.md).
- Los 46 enlaces de [conceptos](conceptos/README.md) y [manejo de la a6700](manejo-a6700/README.md) que llevaban a ese repo apuntan ahora a la copia de `sources/`. En los PDF de las secciones pasan a texto, como los demás enlaces del repo.
- Es material de origen: conserva sus números de capítulo antiguos y sus guías de vídeo y de móvil, y no se edita. Las guías de este repo siguen sin vídeo.

## 3 de diciembre de 2026

**Sección nueva: [time-lapse de una noche entera](time-lapse/README.md)**
- Un proyecto con la a6700: unas 2.000 fotos, una cada 30 s, de las 17:00 a la mañana siguiente, desde una ventana de casa. Seis capítulos y una [chuleta](pdf/chuleta-time-lapse.pdf) de una cara.
- [El plan](time-lapse/01-el-plan.md): las horas de luz de A Coruña en diciembre (cálculo de la guía). **A las 8:00 todavía es de noche**: para acabar de día, hasta las 9:40. El intervalo, la tarjeta (unas 2.400 fotos en RAW & JPEG en 128 GB) y la corriente por USB, con los datos de la Guía de ayuda de Sony.
- [La ventana](time-lapse/02-la-ventana.md): el polvo del sensor (se ve en la foto de referencia), los reflejos de la habitación y el cristal. [Los ajustes](time-lapse/03-los-ajustes.md), con una tarde de prueba antes de la noche larga; [la noche hora a hora](time-lapse/04-la-noche.md); y [el montaje](time-lapse/05-montar-el-video.md) con Imaging Edge Desktop, con tres vídeos de la misma serie.
- Lo que solo se sabe disparando va a [PENDIENTES](PENDIENTES.md) § 2 y § 3.

## 30 de noviembre de 2026

**Más profesional y más fácil de seguir** ([informe](informes/auditoria-de-estilo.md))
- Los capítulos largos abren con **«En este capítulo»**: sus apartados, con enlace.
- Las guías valen para cualquier salida: fuera las frases escritas para el viaje a Namibia, que queda solo para sus fotos medidas y la lección del JPEG.
- Nada presentado como dato sin fuente: los Kelvin de los preajustes de Sony van como aproximados, y [el AF a fondo](manejo-a6700/17-af-y-exposicion-a-fondo.md) dice con qué se comprobó.
- Tipografía y nombres coherentes: comillas «angulares», coma decimal, «Guía de ayuda», «análisis», extranjerismos en cursiva.
- Las [fuentes de retoques](retoques/20-fuentes.md) por apartados, el nivel de cada capítulo en el [índice de retoques](retoques/README.md) y un [índice de los PDF](pdf/README.md).
- Corregidos dos enlaces rotos en [`sources/`](sources/README.md).

## 29 de noviembre de 2026

**Más fácil de usar** ([informe](informes/auditoria-de-facilidad.md))
- El [README](README.md) es una portada corta: TL;DR, una fila por sección y las hojas para imprimir. La lista de capítulos está en el índice de cada sección.
- El [índice](INDICE.md) recoge el antiguo «Por dónde empiezo»: por tema, por problema y por pregunta.
- [PENDIENTES](PENDIENTES.md), por lo que necesitas en la mano: la cámara, Luminar y el Mac, el móvil, y tus datos y decisiones; lo hecho, al final.
- El mismo orden de secciones en todas partes: conceptos → manejo de la a6700 → retoques → Pixel.
- La misma plantilla en todos los capítulos: «Si sale mal…», ejercicio, «Por qué funciona» y referencias. Los PDF ya no saltan de página a mitad del atlas ni de calle y arquitectura.
- `tools/comprobar.py` vigila la plantilla y el resumen de PENDIENTES.

## 28 de noviembre de 2026

**Auditoría para consultar y revisar, tus próximos viajes y fotos al alcance** ([informe](informes/auditoria-de-consulta.md))
- El README abre con un **TL;DR**, y hay un [índice](INDICE.md) por tema, por problema y por pregunta.
- **Destinos nuevos:** la fauna se escribe para Sri Lanka, Botswana y el Pantanal, más aves en España. [Safari de día](manejo-a6700/06-safari-diurno.md) por tipo de vehículo (coche, todoterreno abierto, barca) y de destino (sabana, delta, bosque); [fauna de noche](manejo-a6700/07-fauna-de-noche.md) con charcas, salidas nocturnas y barca; los nombres de sitio que no aportaban (Etosha, Okaukuejo…) se han quitado.
- Capítulo nuevo [manejo 8 · Aves](manejo-a6700/08-aves.md): el alcance, los *hides*, el vuelo, la ética y la ley.
- Capítulo nuevo [manejo 18 · Mejoras de equipo](manejo-a6700/18-mejoras-de-equipo.md): el GorillaPod 5K y el trípode, qué falta en cada campo, el tele cuando devuelvas el 70-350 (con el límite de 20 kg de las avionetas), la montura de seguimiento y el orden de compra.
- [Los maestros](conceptos/11-los-maestros.md): primero **fotos recientes con cámaras digitales corrientes** (varias de chavales de Cádiz, un jaguar del Pantanal, círculos de estrellas en Botswana) con sus ajustes, y cada foto con su marca ✅/🟡/🔴 de si la puedes hacer tú; fuera las fotos de 30 horas.
- [Qué mirar nada más disparar](conceptos/03-histograma.md#acabas-de-disparar-qué-mirar-en-10-segundos): la revisión de 10 segundos.
- Astro escrito para cualquier latitud: Botswana, el Pantanal, Sri Lanka y España.
- Retoques lleva la línea de nivel; ejercicios nuevos en [safari](manejo-a6700/06-safari-diurno.md#ejercicio-una-tarde-sin-safari), [Viltrox](manejo-a6700/16-viltrox-25mm.md#ejercicio-una-tarde) y [aves](manejo-a6700/08-aves.md#ejercicio-cuatro-mañanas).
- [PENDIENTES](PENDIENTES.md) abre con un resumen; hay índices de [informes](informes/README.md) y de [notas](notas-de-investigacion/README.md).
- `tools/comprobar.py` vigila también los recuentos, los números de los enlaces, las marcas 🆕, la línea de nivel y los índices, y cuenta las PENDIENTES y las preguntas.
- Autoevaluación y test: 67 preguntas (V1–V3 de fauna y aves, R1 de revisar la foto).
- Manejo pasa a 23 capítulos: entran 8 (aves) y 18 (mejoras de equipo); el resto se desplaza (tabla en la [introducción de manejo](manejo-a6700/00-introduccion.md#numeración-antigua)).

**Reordenación, calle y arquitectura, los maestros y cómo mejorar** ([informe](informes/huecos-y-reordenacion.md))
- Las recetas de manejo se agrupan por tema: fauna (6–7), cielo de noche (8–10), ciudad y casa (11–13).
- Nuevo [manejo 13 · Calle y arquitectura](manejo-a6700/13-calle-y-arquitectura.md), con el enfoque por zonas y las verticales.
- [La hiperfocal, explicada a fondo](conceptos/05-optica.md#5--la-hiperfocal-todo-nítido-de-cerca-al-infinito) y [§ 9 · El tiempo](conceptos/09-por-que-funciona.md#9--el-tiempo-qué-congela-y-qué-dibuja-la-velocidad).
- **«Por qué funciona»** al final de cada receta.
- Nuevos [conceptos 11 · Los maestros](conceptos/11-los-maestros.md) y [conceptos 12 · Cómo mejorar](conceptos/12-como-mejorar.md); el glosario pasa a ser el 13.
- Retoques 8 pasa a «Paisaje y ciudad», con [8.4](retoques/08-paisaje.md#84-ciudad-calle-y-arquitectura).
- Autoevaluación y [test](https://claude.ai/artifact/1yTeKxkdNnTppF4gxWEkky): 63 preguntas.

**Time-lapse, estelas y fotos en casa**
- Nuevos [time-lapse del cielo](manejo-a6700/11-time-lapse-del-cielo.md), [estelas de tráfico](manejo-a6700/12-estelas-de-trafico.md) y [fotos en casa](manejo-a6700/14-fotos-en-casa.md), con sus preguntas T1–T3, A3 y E3.

## 22 de noviembre de 2026

- **Todo el repo en castellano**, y verificación de datos contra Skylum, Sony y las fuentes citadas ([informe](informes/verificacion-de-datos.md)).
- Investigación sobre la edición de JPEG de safari, paisaje y noche ([informe](informes/edicion-jpeg-safari-paisaje-noche.md)), con lo medido en las 2.731 fotos del viaje.
- La prueba «¿Me he pasado?» ([retoques 16.3](retoques/16-errores-y-lista.md#163-me-he-pasado-la-prueba-de-dos-minutos)).
- Documentación solo para macOS.
- Nueva sección [manejo del Pixel 10 Pro](manejo-pixel-10-pro/README.md).

## 18 y 19 de noviembre de 2026

- Nace el repo: conceptos, manejo de la a6700 y retoques con Luminar, con la misma estructura en las tres secciones.
- [Enfocar el 11 mm](manejo-a6700/05-enfocar-el-11mm.md), [estrellas con la tierra dentro](manejo-a6700/09-estrellas-con-tierra.md) y [el Viltrox 25 mm](manejo-a6700/16-viltrox-25mm.md).
- La [ruta de aprendizaje](RUTA.md) y la [autoevaluación](AUTOEVALUACION.md), con el [test interactivo](https://claude.ai/artifact/1yTeKxkdNnTppF4gxWEkky).
- Retoques: [las herramientas, una a una](retoques/03-herramientas-una-a-una.md), [ajustes locales](retoques/05-ajustes-locales.md) y rescatar un JPEG difícil.

---

[🏠 Inicio](README.md) · [🔎 Índice](INDICE.md) · [✅ Pendientes](PENDIENTES.md)
