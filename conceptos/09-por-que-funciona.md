<!-- nav -->
[← Anterior](08-cuaderno-de-composicion.md) · [Índice](README.md) · [Siguiente →](10-la-mirada.md)
<!-- /nav -->

*Parte III · A fondo*

# 9. Por qué funciona — el modelo que hay detrás de las recetas

> 🔴 **Avanzado** · Da por sabido: los capítulos 1 a 9 de [manejo](../manejo-a6700/README.md) y haber disparado unas cuantas tardes · Te desbloquea: inventar **tu** receta cuando la escena no está en ninguna tabla.

<!-- indice -->
**En este capítulo:** [El paso: la única moneda del sistema](#1--el-paso-la-única-moneda-del-sistema) · [Exponer a la derecha, y por qué el histograma manda](#2--exponer-a-la-derecha-y-por-qué-el-histograma-manda) · [Profundidad de campo: tres palancas, y una pesa más](#3--profundidad-de-campo-tres-palancas-y-una-pesa-más) · [Difracción: por qué f/16 no es «más nítido»](#4--difracción-por-qué-f16-no-es-más-nítido) · [La compresión no la hace el tele: la hace la distancia](#5--la-compresión-no-la-hace-el-tele-la-hace-la-distancia) · [Ruido, ISO y el punto en que deja de importar](#6--ruido-iso-y-el-punto-en-que-deja-de-importar) · [El autofoco por dentro](#7--el-autofoco-por-dentro-y-por-qué-muere-en-la-charca) · [Los objetivos, sin marketing](#8--los-objetivos-sin-marketing) · [El tiempo: qué congela y qué dibuja la velocidad](#9--el-tiempo-qué-congela-y-qué-dibuja-la-velocidad) · [Todo el modelo, en una tabla de decisiones](#todo-el-modelo-en-una-tabla-de-decisiones) · [Ejercicios](#ejercicios-tres-tardes) · [Referencias](#referencias)
<!-- /indice -->

Todo el repo hasta aquí te da recetas: números que funcionan, comprobados,
para las situaciones que vas a encontrar. Funcionan porque debajo hay un
modelo — y el día que la escena no encaje en ninguna tabla (y pasará), lo que
te salva es entender el modelo, no memorizar más tablas.

**La regla de esta guía**: ningún concepto se queda en teoría. Cada uno
termina en **la decisión** que te deja tomar, con los números de **tu**
equipo: una a6700 de 26 Mpx (sensor APS-C de 23,3 × 15,5 mm), un 11 mm f/1.8,
un Viltrox 25 mm f/1.7 y un 70-350 f/4.5-6.3.

---

## 1 · El paso: la única moneda del sistema

Un **paso** (o *stop*) es **el doble o la mitad de luz**. Es la única unidad
que necesitas, y los tres controles la manejan con escalas distintas:

| Control | Un paso más de luz es… | La escala |
|---|---|---|
| **Obturación** | El doble de tiempo | 1/1000 → 1/500 → 1/250 → 1/125… |
| **Apertura** | Un número f **dividido entre √2** | f/2 → 2.8 → 4 → 5.6 → 8 → 11 (cada salto ahí es un paso; el f/1.8 del 11 mm es un tercio más que f/2) |
| **ISO** | El doble de amplificación | 100 → 200 → 400 → 800 → 1600… |

De ahí sale lo único que hay que interiorizar: **tres ajustes que dan la misma
claridad** con cantidades de luz distintas, y por eso tres fotos completamente distintas.

| Ajustes | Misma claridad, pero… |
|---|---|
| 1/2000 · f/6.3 · ISO 6400 | El animal congelado, ruido alto |
| 1/500 · f/6.3 · ISO 1600 | Dos pasos menos de ISO (cuatro veces más luz): bastante menos ruido, riesgo de movida |
| 1/500 · f/3.2 · ISO 400 | Aún más limpia — pero tu tele no abre a f/3.2 |

**La decisión**: cuando falte luz, decides **qué pagas**. Movimiento
(obturación), profundidad (apertura) o ruido (ISO). El orden que usa este
repo no es capricho: con trípode y animal quieto se paga con **tiempo**
primero, porque es lo único gratis; a pulso se paga con **ISO**, porque una
foto ruidosa se arregla y una movida no.

> **Ejercicio (20 minutos, en casa).** Un objeto quieto, luz constante. Haz
> la misma foto con cuatro combinaciones equivalentes, de 1/60 · f/8 · ISO 400
> a 1/500 · f/2.8 · ISO 400 compensando. Ábrelas juntas: la exposición es la
> misma y las cuatro fotos son distintas. Eso es el sistema entero.

---

## 2 · Exponer a la derecha, y por qué el histograma manda

Un RAW **no reparte la información a partes iguales**. La mitad de todos los
niveles de tu archivo viven en el paso más luminoso; el siguiente paso tiene
la mitad, el siguiente la mitad de eso… Traducción: **las sombras son pobres
en datos y las altas luces son ricas**. Por eso una foto subexpuesta que
levantas en revelado saca ruido y bandas, y una foto expuesta «hacia la
derecha» (ETTR) tiene margen de sobra. El beneficio real es que entra más
luz (menos ruido): si la compensación solo sube el ISO, no ganas calidad.

Pero hay un límite duro: **lo quemado no vuelve**. No hay dato que
recuperar donde el sensor saturó.

**La decisión**: empuja el histograma a la derecha **sin que toque el
borde**. En la práctica, con este equipo:

- Fondo de suelo claro, agua brillante o cielo → **+0.7 / +1** y vigila el **Zebra 100+**:
  si parpadea sobre algo que debe tener detalle, baja.
- Un animal oscuro sobre fondo claro no es un problema de exposición: es un
  problema de **medición** (medición puntual vinculada al punto de enfoque,
  [AF y exposición a fondo](../manejo-a6700/17-af-y-exposicion-a-fondo.md)).
- **Dónde no se aplica**: en astro no hay derecha a la que exponer — el cielo
  es oscuro de verdad. Ahí la montaña del histograma va en el **primer
  tercio**, separada del borde izquierdo, y punto.

---

## 3 · Profundidad de campo: tres palancas, y una pesa más

Lo que sale nítido delante y detrás del punto de enfoque depende de tres
cosas, y conviene saber **cuál manda**:

1. **La distancia al sujeto** — la palanca fuerte. Va al cuadrado: al doble
   de distancia, cuatro veces más profundidad.
2. **La focal** — también al cuadrado, en sentido contrario: más milímetros,
   menos profundidad.
3. **La apertura** — la palanca suave, lineal.

Con **tu 11 mm** esto se traduce en una tabla que puedes usar tal cual. La
**hiperfocal** es la distancia a la que enfocar para que todo salga nítido
desde su mitad hasta el infinito:

| Apertura | Enfoca a… | Y sale nítido desde… |
|---|---|---|
| f/2.8 | 2,2 m | ~1,1 m hasta ∞ |
| f/4 | 1,5 m | ~0,75 m hasta ∞ |
| f/5.6 | 1,1 m | ~0,55 m hasta ∞ |
| **f/8** | **0,8 m** | **~0,40 m hasta ∞** |
| f/11 | 0,6 m | ~0,30 m hasta ∞ |

Por eso la receta de paisaje del repo dice «f/8, enfoca a ~1 m y pasa a MF»:
no es magia, es esa fila. Y por eso puedes poner una piedra a medio metro de
la lente sin perder las dunas del fondo.

> Qué es exactamente «nítido» (el círculo de confusión de 0,020 mm, unos 5
> píxeles), cómo se pone la hiperfocal sin escala de distancias y sus tres
> trampas: [óptica §5](05-optica.md#5--la-hiperfocal-todo-nítido-de-cerca-al-infinito).

Con **el 70-350** la misma cuenta da un susto sano, a 30 m del animal:

| Focal y apertura | Profundidad nítida total |
|---|---|
| 70 mm · f/4.5 | ~48 metros |
| 200 mm · f/6.3 | ~5,7 metros |
| 350 mm · f/6.3 | **~1,9 metros** |
| 350 mm · f/6.3, pero a 15 m | **~0,5 metros** |

**La decisión**: a 350 mm y con el animal cerca **no tienes profundidad para
fallar**: medio metro es la diferencia entre el ojo y la oreja. De ahí que
todo el repo insista en el ojo y en verificar al 100 %. Y al revés: a 70 mm
tienes cuarenta y ocho metros de margen — encuadrar más ancho no solo da luz,
también perdona.

---

## 4 · Difracción: por qué f/16 no es «más nítido»

Al cerrar el diafragma, la luz que pasa por un agujero pequeño se **difracta**
y cada punto de la imagen se emborrona un poco. Es física, no calidad del
objetivo: le pasa a todos por igual.

Cuándo empieza a notarse depende del tamaño del píxel. El tuyo mide unas
**3,8 micras** (26 Mpx en 23,3 mm de ancho), así que:

- **f/5.6 – f/8**: el punto dulce. Máxima nitidez real de los objetivos del kit.
- **f/11**: ya se nota si amplías al 100 %. Aceptable cuando de verdad
  necesitas la profundidad.
- **f/16 y más allá**: pérdida clara. Ganas profundidad y pierdes detalle en
  **toda** la foto.

**La decisión**: el «f/16 de paisaje» que has leído mil veces es herencia del
formato completo y de cámaras de menos megapíxeles. En tu equipo, paisaje es
**f/8 con la hiperfocal puesta**, no f/16. Y si aun así no llega la
profundidad, la solución no es cerrar más: es **alejar el primer plano** —
que es la palanca fuerte del punto 3.

---

## 5 · La compresión no la hace el tele: la hace la distancia

«El teleobjetivo comprime los planos» es una verdad a medias que se repite en
todas partes. Lo que comprime es **estar lejos**: si haces la foto desde el
mismo sitio con 70 mm y recortas hasta el encuadre de 350 mm, la relación
entre el sujeto y el fondo es **exactamente la misma**. El tele no comprime:
te permite estar lejos y aun así llenar el encuadre.

**Las decisiones que salen de esto**:

- **El órix diminuto en la duna enorme**: eso no es «poner el tele», es
  **alejarte** todo lo que puedas y luego encuadrar con el zoom. Desde cerca,
  esa foto no existe con ninguna focal.
- **El retrato de fauna que no deforma**: no te acerques más — **aléjate y
  zoomea**. Cerca y con angular, la nariz del animal se hincha.
- **Las capas azuladas de una sierra**: la compresión que hace bonito un
  mirador es distancia pura; el 70-350 solo la recorta.

---

## 6 · Ruido, ISO y el punto en que deja de importar

El ISO **no añade ruido**: amplifica. El ruido ya estaba, y es sobre todo
falta de fotones — poca luz. Por eso la frase correcta no es «no subas el
ISO», sino **«recoge toda la luz que puedas, y luego amplifica lo que haga
falta»**.

Tu cámara tiene ISO base **100** (máxima calidad y rango dinámico) y, como
casi todos los sensores modernos, un **segundo escalón de ganancia** en la
parte baja-media del rango. Y algo más útil todavía: **a partir de ISO ~320–400
(su segundo escalón de ganancia, según las mediciones de [Photons to Photos](https://www.photonstophotos.net/Charts/RN_e.htm))
la a6700 es prácticamente ISO-invariante** — subir el ISO en cámara o
levantar la exposición después en el revelado dan casi el mismo resultado.

> ⚠️ **Esto vale para RAW, no para JPEG.** La invarianza habla de los datos del sensor, que solo guarda el RAW. Un JPEG ya está procesado por la cámara y guarda 8 bits por color: si lo disparas oscuro y lo aclaras después dos pasos, aparecen **ruido, bandas y colores sucios** ([retoques 1.1](../retoques/01-conceptos-basicos.md#11-qué-tiene-de-especial-un-jpeg)). **Con JPEG, expón bien en la cámara:** sube el ISO lo que haga falta en vez de aclarar después, y solo deja la foto algo oscura cuando sea para no quemar las luces.

**Las decisiones**:

- **Por debajo de ISO 400, expón bien en cámara.** Ahí la cámara **no** es
  invariante y subexponer «para levantarlo luego» te cuesta calidad real.
- **Por encima de 400, protege las altas luces.** En la charca, si dudas
  entre quemar la orilla iluminada o dejar la foto un poco oscura: **déjala
  oscura y levántala en revelado**. Lo quemado no vuelve; el ruido que añades
  al levantar es pequeño y la reducción por IA se lo come.
- Y antes de cruzar ningún techo de ISO, el orden del [capítulo 7](../manejo-a6700/07-fauna-de-noche.md)
  sigue mandando: con trípode y animal quieto, **baja la obturación primero**.
  Eso es luz gratis; el ISO nunca lo es.

---

## 7 · El autofoco por dentro (y por qué muere en la charca)

La a6700 combina **detección de fase** (rápida, predictiva, la que persigue
al animal) y **detección de contraste** (fina, la que remata). Ambas
necesitan lo mismo: **un borde con contraste**. Sobre una panza lisa o un
cielo uniforme no hay nada que medir, y el objetivo «caza» recorriendo todo
el rango.

Y hay un número que lo explica casi todo: la ficha de Sony da sensibilidad de
AF **de −3 EV a +20 EV**, medida **a f/2.0**. El 70-350 abre a **f/6.3**: son
algo más de **tres pasos** (3,3) menos de luz llegando al sensor. El AF que
en el papel ve a −3 EV, con el tele puesto se queda alrededor de **+0,3 EV** — que
es, exactamente, la penumbra de una charca con focos.

**Las decisiones**:

- En la charca, no es que el AF «falle»: es que está fuera de su rango.
  **Punto único sobre una zona iluminada y con borde**, o enfoque manual
  prefijado a la orilla. Las dos cosas que dice el capítulo 7, ahora con el
  porqué.
- Con el 11 mm (f/1.8) el AF ve muchísimo mejor, pero en astro tampoco hay
  contraste: por eso ahí siempre es **manual con lupa y peaking**.
- La **sensibilidad de seguimiento** no cambia la potencia del AF: solo
  decide **cuánto tarda en soltar** el sujeto cuando algo se cruza. Por eso 1
  con hierba delante y 4–5 en una persecución.

---

## 8 · Los objetivos, sin marketing

**Sony E 11mm F1.8** — angular luminoso, sin estabilizador propio (lo pone el
IBIS), rosca de 55 mm.

- A f/1.8 entra toda la luz del mundo, pero **las esquinas son lo primero que
  sufre** en astro: las estrellas del borde pueden salir con «alitas» (coma).
  Si te pasa, cierra a **f/2.2–f/2.8** y sube el ISO un paso: pierdes menos
  que ganas. Compruébalo en casa con la prueba de punto de luz de la
  [hoja de verificación](../manejo-a6700/23-verificacion-in-situ.md), no de viaje.
- Para paisaje, f/8 con la hiperfocal de la tabla del punto 3.

**Sony E 70-350mm F4.5-6.3 G OSS** — 105–525 mm equivalentes, y el objetivo
que más vas a usar.

- **Su apertura escalona**: f/4.5 (70–81 mm) · f/5 (82–113) · f/5.6 (114–199)
  · f/6.3 (200–350). Recoger el zoom por debajo de 200 mm **es luz gratis**, y
  por debajo de 114 mm, más todavía.
- A **350 mm y f/6.3** rinde un poco por debajo del centro del rango, pero
  sigue siendo excelente según el análisis de Dustin Abbott: no hace falta
  evitarlo.
- **0,23x de ampliación máxima** a 350 mm desde 1,5 m: da para texturas y
  flores grandes. No es macro, y no lo va a ser.

**Viltrox AF 25 mm F1.7 Air** — 37,5 mm equivalentes, 170 g, rosca de 52 mm,
sin estabilizador propio y **sin interruptor AF/MF**.

- Es el más luminoso de los tres: a f/1.7 entra más luz que la de la
  medición de la ficha del AF (f/2.0), justo al revés que con el 70-350.
- A f/1.7 y a 2 m del retratado, la zona nítida mide **unos 40 cm** (la
  misma cuenta del punto 3): el fondo se va, pero un paso en falso también.
- La hiperfocal pide cerrar mucho más que con el 11 mm: a f/8 se enfoca a
  ~3,9 m y queda nítido desde ~2 m. Tabla completa y receta en
  [su guía](../manejo-a6700/16-viltrox-25mm.md).

---

## 9 · El tiempo: qué congela y qué dibuja la velocidad

La velocidad de obturación no es solo «cuánta luz»: es **cuánto tiempo mira
la cámara**. Todo lo que se mueve en ese tiempo deja rastro. La cuenta es
siempre la misma: **cuánto se mueve el sujeto en el sensor durante la
exposición, medido en píxeles**. Por debajo de unos 5 píxeles (el círculo de
confusión, [óptica §5](05-optica.md#5--la-hiperfocal-todo-nítido-de-cerca-al-infinito))
se ve congelado; por encima, movido. Con los números de tu equipo:

| Escena | Lo que se mueve | Rastro en el sensor | La decisión |
|---|---|---|---|
| León caminando (1,5 m/s) a 30 m, 350 mm | 1,5 mm en 1/1000 s | **~5 px** a 1/1000 · ~18 px a 1/250 | 1/1000 al caminar: es la fila de la [receta de safari](../manejo-a6700/06-safari-diurno.md#receta-por-escena-solo-tocas-la-rueda-delantera) |
| Persona que cruza la calle (1,4 m/s) a 3 m, 25 mm | 5,6 mm en 1/250 s | ~12 px a 1/250 · **~6 px a 1/500** | **1/500** si cruza; 1/250 basta si viene hacia ti |
| Ciclista (5 m/s) a 4 m, 25 mm | 5 mm en 1/1000 s | **~8 px** a 1/1000 · ~16 px a 1/500 | 1/1000, o el barrido de la [calle](../manejo-a6700/13-calle-y-arquitectura.md) |
| Coche por la ciudad (14 m/s, 50 km/h) | 280 m en 20 s | Cruza el encuadre entero | La estela es el coche: [estelas de tráfico](../manejo-a6700/12-estelas-de-trafico.md) |
| Estrellas (la Tierra gira 15° por hora) | 1/4 de grado por minuto | Con el 11 mm a f/1.8, ~16 s antes de que se note al 100 % | 15–20 s con el 11 mm; ~7 s al 100 % con el 25 mm (10–13 s si la ves a tamaño pantalla) |
| El cielo entero en una serie | 15° por hora, durante horas | Cada foto, un punto; todas juntas, un arco | 30 min = un arco de 7,5°: [star trails](../manejo-a6700/09-estrellas-con-tierra.md) |
| Nubes en un time-lapse | Mucho en minutos | Entre foto y foto, no en cada foto | El **intervalo** decide la velocidad del vídeo: 2–5 s para nubes, 17 s para estrellas ([time-lapse](../manejo-a6700/11-time-lapse-del-cielo.md#la-cuenta-antes-de-salir)) |

**De dónde sale el tiempo de las estrellas.** La famosa **regla del 500**
(500 ÷ focal equivalente) da 30 s con el 11 mm: es de la época del carrete y
deja rayitas al 100 %. La **regla NPF**, pensada para sensores digitales
(*tiempo ≈ (35 × número f + 30 × tamaño del píxel en micras) ÷ focal*), da
**~16 s** con el 11 mm a f/1.8 y **~7 s** con el 25 mm a f/1.7. Por eso la
receta del repo es 20 s, y **15 s si al ampliar ves rayitas**: entre la
pantalla y el 100 %. Aplicaciones como [PhotoPills](https://www.photopills.com/)
la calculan por ti.

**Las decisiones:**

- **Congelar** cuesta luz: cada paso más rápido es la mitad de luz y, con el
  ISO Auto, el doble de ISO ([§1](#1--el-paso-la-única-moneda-del-sistema)).
  Págalo: un poco de ruido se arregla y una foto movida, no.
- **Dibujar el movimiento** es la otra mitad de la fotografía: la estela, el
  barrido, el agua sedosa y el giro del cielo son **decisiones**, no
  accidentes. Si quieres que algo se mueva en la foto, elige **cuánto**:
  1/30 s es un ciclista con el fondo barrido y 20 s es un coche convertido en
  una raya.
- **La distancia y la dirección cuentan tanto como la velocidad.** Lo que
  viene hacia ti apenas se desplaza en el encuadre; lo que cruza, mucho. Lo
  lejano se mueve poco; lo cercano, mucho. Con el 11 mm a 1,5 m, una persona
  que cruza deja ~11 px a 1/250: el gran angular **no** perdona el
  movimiento cercano.

---

## Todo el modelo, en una tabla de decisiones

| Cuando… | El modelo dice… | Y tú haces… |
|---|---|---|
| Falta luz | Solo hay tres monedas y todas cuestan algo | Con apoyo, paga con tiempo; a pulso, con ISO |
| Fondo blanco o cielo | El medidor busca el gris medio | +0.7/+1 y vigila el Zebra 100+ |
| Dudas si quemar o subexponer (ISO alto) | Por encima de ~400 la cámara es casi invariante | Salva las altas luces, levanta después |
| A 350 mm y el animal cerca | Menos de un metro de profundidad | El ojo, y verificación al 100 % |
| Quieres todo nítido en paisaje | La difracción castiga a partir de f/11 | f/8 e hiperfocal; si no llega, aleja el primer plano |
| Quieres el sujeto pequeño en un fondo enorme | La compresión es distancia, no focal | Aléjate y zoomea |
| El AF caza y no fija de noche | Con f/6.3 pierdes algo más de 3 pasos de sensibilidad | Punto único a un borde iluminado, o MF prefijado |
| La gente de la calle sale movida | Una persona que cruza a 3 m deja ~12 px a 1/250 | 1/500 si cruza; o barrido a 1/30 si quieres el movimiento |
| No sabes dónde aparecerá el sujeto | Con 25 mm a f/8 la hiperfocal está a 3,9 m | Enfoque por zonas: enfoca a 3 m y todo va nítido de 1,7 a 12,7 m |
| Las estrellas salen con rayitas al 100 % | La regla NPF da ~16 s con el 11 mm, no los 30 s de la regla del 500 | Baja de 20 a 15 s, o acepta las rayitas si la foto es para pantalla |

## Ejercicios (tres tardes)

1. **La tarde del paso** (ejercicio del punto 1): cuatro exposiciones
   equivalentes de la misma escena. Aprendes a pensar en pasos, no en números
   sueltos.
2. **La tarde de la profundidad**: pon tres objetos a 2, 4 y 10 metros
   (a 350 mm el tele no enfoca a menos de 1,5 m). Fotografía la fila a 70 mm
   y a 350 mm, y luego a f/6.3 (lo más abierto a 350 mm) y a f/11. Cuatro
   fotos que enseñan la tabla del punto 3 mejor que la tabla.
3. **La tarde de la difracción**: un cartel con texto pequeño, trípode, misma
   escena a f/4, f/8, f/11 y f/16. Amplía al 100 %. Verás con tus ojos dónde
   deja de mejorar y empieza a empeorar — y no volverás a cerrar por inercia.

## Referencias

- Especificaciones oficiales de la a6700 (sensor, rango de AF): <https://helpguide.sony.net/ilc/2320/v1/es/contents/221h_specifications_ilc2320.html>
- Guía de ayuda completa de la a6700: <https://helpguide.sony.net/ilc/2320/v1/es/>
- Difracción y límite del sensor, con calculadora: <https://www.cambridgeincolour.com/tutorials/diffraction-photography.htm>
- Profundidad de campo e hiperfocal, con calculadora: <https://www.dofmaster.com/dofjs.html>
- Curvas de ruido de lectura y rango dinámico medidos, cámara a cámara (Photons to Photos): <https://www.photonstophotos.net/>
- Prueba de invarianza ISO de la a6700 hecha por usuarios (foro DPReview): <https://www.dpreview.com/forums/threads/a6700-iso-invariance-test.4740029/>
- Análisis del Sony E 70-350mm G OSS (Dustin Abbott): <https://dustinabbott.net/2022/05/sony-e-70-350mm-f4-5-6-3-g-oss-review/>
- Ficha oficial del Sony E 11mm F1.8: <https://www.sony.es/lenses/products/sel11f18>

<!-- nav -->
[← Anterior](08-cuaderno-de-composicion.md) · [Índice](README.md) · [Siguiente →](10-la-mirada.md)
<!-- /nav -->
