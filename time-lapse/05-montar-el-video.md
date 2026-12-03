<!-- nav -->
[← Anterior](04-la-noche.md) · [Índice](README.md) · [Siguiente →](06-chuleta.md)
<!-- /nav -->

*Parte III · Después*

# 5. De 2.000 fotos a un vídeo

> 🔵 **Básico** · Da por sabido: la [serie hecha](04-la-noche.md) y copiar fotos al Mac · Te desbloquea: el vídeo de la noche entera, dos vídeos cortos de la misma serie y un par de fotos sueltas.

Es el único paso de vídeo de esta sección, y es corto: el programa gratuito
de Sony monta las fotos en orden. Lo que más mejora el resultado es lo de
antes: revisar las fotos y quitar las que sobran.

## 1 · Copia la serie

1. **Copia la tarjeta entera** a una carpeta nueva del Mac, por ejemplo
   `Time-lapse/` con la fecha.
2. **Separa los JPEG de los RAW** (`.ARW`) en dos subcarpetas: en Finder,
   ordena por tipo y arrastra. El vídeo se hace con los JPEG.
3. **Si la serie quedó repartida en dos carpetas de la tarjeta**, júntala.
   Según Sony, en una carpeta caben 9.999 imágenes y, al pasar de ahí, la
   cámara puede crear otra sola.
4. Guarda la serie en dos sitios (el Mac y el disco) antes de formatear la
   tarjeta.

## 2 · Revisa y quita lo que sobra

Pasa las fotos deprisa (en la vista de miniaturas de Viewer, abajo, o en
Vista Previa con las flechas) y busca:

- **Fogonazos:** una foto mucho más clara que sus vecinas (una luz de casa,
  el móvil, unos faros contra la fachada). **Bórrala.**
- **Una persona o una mano** delante del objetivo, o el paño caído.
- **Fotos movidas** de noche.

Una foto que falta casi no se nota en el vídeo; un fogonazo, sí
([manejo 11](../manejo-a6700/11-time-lapse-del-cielo.md#si-sale-mal)).

## 3 · El primer vídeo, sin editar

Con **Imaging Edge Desktop** (*Viewer*), el programa gratuito de Sony. Los
pasos son los de sus instrucciones, que solo están en inglés:

1. Abre **Viewer** y la carpeta de los JPEG.
2. Pasa a la vista de miniaturas (*Thumbnail Display*, arriba a la derecha)
   y **selecciónalas todas** (con **`⌘A`**, el atajo de macOS, si Viewer
   lo acepta). Hacen falta 15 como mínimo.
3. Menú **Tools → Create Time-lapse Movie**. Con varios miles de fotos,
   Sony avisa de que puede tardar unos minutos; si sale el mensaje
   *Processing*, espera y vuelve a intentarlo.
4. Haz los ajustes del cuadro de diálogo y pulsa **Continue**. Tiene dos
   partes: dónde guardar las fotos y cómo recortarlas (*Trimming*), y el
   nombre y la carpeta del vídeo.
5. Cuando salga *All processing completed*, **Close**.

Viewer **ordena las fotos por la fecha y la hora de la toma** (por eso la
hora de la cámara tenía que estar bien), acepta JPEG y RAW (los RAW los
convierte a JPEG él mismo: con los JPEG va más rápido) y el vídeo sale en
**sRGB**.

**Lo que Sony no documenta:** a cuántos fotogramas por segundo monta el
vídeo, a qué tamaño, y qué proporción da a tus fotos 3:2 (solo explica la
opción de recorte para fotos 16:9). Apunta lo que te ofrece el cuadro de
diálogo ([PENDIENTES](../PENDIENTES.md#el-mac)). Sony da Imaging Edge
Desktop como compatible con macOS 14, 15 y 26; en tu Mac está por probar.

## 4 · Tres vídeos de la misma serie

Viewer monta **las fotos que selecciones**, así que de la misma serie salen
varios vídeos:

| Vídeo | Fotos que seleccionas | Duración a 25 fotos por segundo |
|---|---|---|
| **La noche entera** | Todas (unas 2.000) | 80 s |
| **La tarde** | De 17:00 a 19:45 (unas 330) | 13 s |
| **La mañana** | De 7:00 a 9:40 (unas 320) | 13 s |
| **Corto, sin la noche** | La tarde y la mañana juntas | 26 s: Viewer las pone en orden de hora, y pasa de la noche que cae a la que se va |

Si el vídeo entero se te hace largo, el corto es la respuesta para esta
serie; para la próxima, un intervalo de 45 s ([el plan](01-el-plan.md#cada-cuánto-el-intervalo)).

## 5 · Con Luminar, solo si hace falta

**Monta primero el vídeo sin editar.** La cámara ya expuso cada foto, y una
misma edición no sienta igual a una foto de día y a una de noche. Si aun
así quieres retocar (un poco más de contraste o de color en toda la serie):

1. **Edita una foto** con suavidad: una de la hora azul, que es la que más
   pesa.
2. **Copia sus ajustes a todas** con **Sync Adjustments** (**`⇧⌘S`**;
   [retoques, sección 11.1](../retoques/11-trabajar-en-serie.md)). **Nada de
   Crop** (no se sincroniza) **ni de herramientas que deciden según la
   foto** (Sky AI, las máscaras automáticas): cambiarían de una foto a otra
   y el vídeo parpadearía.
3. **Exporta en JPEG** con **Resize → Long Edge** a **3840** (4K) o **1920**
   (Full HD) a una carpeta vacía ([retoques, sección 13](../retoques/13-exportar.md)).
4. Monta esa carpeta en Viewer, como arriba. Viewer ordena por la hora de
   la toma: comprueba que el vídeo sale en orden (que Luminar conserve la
   hora al exportar está por comprobar, [PENDIENTES](../PENDIENTES.md#el-mac)).

## 6 · Si Viewer no funciona: DaVinci Resolve

La alternativa gratuita de [manejo 11](../manejo-a6700/11-time-lapse-del-cielo.md#1--el-vídeo):
importa la carpeta de los JPEG (las fotos numeradas entran como un solo
clip), pon el proyecto a **25 fotogramas por segundo** y exporta. Aquí manda
el **nombre** del archivo, no la hora: si la numeración de la cámara salta a
mitad de la serie, las fotos del salto quedarán fuera de su sitio.
Compruébalo antes de montar. Que Resolve reconozca la serie como un clip
está por comprobar en tu Mac ([PENDIENTES](../PENDIENTES.md#el-mac)).

## 7 · Fotos sueltas de la misma serie

- **La mejor foto de la hora azul.** Busca la de las 18:45 más o menos, con
  el cielo todavía azul y la ciudad encendida, y revélala en Luminar como
  cualquier foto de ciudad ([retoques 8.4](../retoques/08-paisaje.md#84-ciudad-calle-y-arquitectura)).
  Si Luminar abre tus RAW, desde el RAW.
- **Una foto de estelas larguísimas.** Apila de 20 a 40 fotos seguidas de
  la noche en modo **aclarar** (*Lighten*) con StarStaX: las estelas de
  todas se suman en una ([estelas de tráfico](../manejo-a6700/12-estelas-de-trafico.md#varias-fotos-para-una-apilar-las-estelas)).

## Si sale mal…

| Problema | Causa | Solución |
|---|---|---|
| Un fogonazo en el vídeo | Una foto con una luz de más | Bórrala y vuelve a montar |
| El vídeo parpadea un poco | La exposición automática cambia en pasos pequeños de una foto a otra | En la cámara, `Sensib. Seguim. AE` en `Bajo`, el balance fijo y `Opt. gama diná.` desactivado. Luminar no tiene una herramienta para quitar el parpadeo ([manejo 11](../manejo-a6700/11-time-lapse-del-cielo.md#receta-b--del-atardecer-a-la-noche-la-cámara-lleva-la-exposición)) |
| El vídeo parpadea solo después de editar | Una herramienta que decide según cada foto | Quita las herramientas automáticas y vuelve a sincronizar |
| Las fotos salen desordenadas en Viewer | La hora de la cámara estaba mal, o hay fotos de otra sesión en la carpeta | Una carpeta solo con la serie; la hora, bien antes de la próxima |
| Las fotos salen desordenadas en Resolve | La numeración de los archivos saltó | Renómbralas en orden, o monta con Viewer |
| Viewer se queda en *Processing* | Son miles de fotos | Espera unos minutos y vuelve a intentarlo, como dice Sony |
| Un hueco brusco a mitad de la noche | La serie se paró y empezaste otra | Normal: el hueco no se recupera. Si molesta, monta la tarde y la mañana por separado |

## Ejercicio: tres vídeos y una foto

1. Monta el **vídeo entero** sin editar.
2. Monta **la tarde** y **la mañana** por separado.
3. Saca **la mejor foto de la hora azul** y revélala.

**Aprobado cuando** tienes los tres vídeos sin fogonazos y la foto de la
hora azul terminada, y sabes cuál de los vídeos enseñarías.

## Por qué funciona

- **Cada foto dura 1/25 de segundo en el vídeo y representa 30 s de
  reloj:** el tiempo va 750 veces más deprisa, y 16 horas y 40 minutos
  caben en 80 s ([el plan](01-el-plan.md#por-qué-funciona)).
- **Sin editar es más seguro.** Cada foto ya viene expuesta por la cámara y
  con el mismo balance: cualquier herramienta que trate cada foto por su
  cuenta puede añadir el parpadeo que tanto costó evitar.
- **La misma serie da varios resultados** porque el vídeo es solo una manera
  de ver las fotos seguidas: puedes elegir qué tramo ver, y cada foto sigue
  siendo una foto ([manejo 11](../manejo-a6700/11-time-lapse-del-cielo.md#en-casa-tres-cosas-de-la-misma-serie)).

## Referencias

- Sony, Imaging Edge Desktop — Crear un time-lapse en Viewer (en inglés: 15 fotos o más, orden por fecha y hora, RAW convertido a JPEG, sRGB, aviso con miles de fotos): <https://support.d-imaging.sony.co.jp/app/imagingedge/en/instruction/2_3_timelapse.php>
- Imaging Edge Desktop (gratis): <https://imagingedge.sony.net/> · Sistemas compatibles: <https://support.d-imaging.sony.co.jp/www/disoft/int/pcenv/index.html?j-short=pcenv>
- Sony, Guía de ayuda a6700 — Carpeta nueva (hasta 9.999 imágenes por carpeta): <https://helpguide.sony.net/ilc/2320/v1/es/contents/0601_new_folder.html>
- DaVinci Resolve (gratis, para Mac): <https://www.blackmagicdesign.com/products/davinciresolve>
- StarStaX: <https://starstax.net/>
- Sincronizar y exportar en Luminar: [retoques 11](../retoques/11-trabajar-en-serie.md) y [retoques 13](../retoques/13-exportar.md), con sus fuentes en [retoques 20](../retoques/20-fuentes.md)

<!-- nav -->
[← Anterior](04-la-noche.md) · [Índice](README.md) · [Siguiente →](06-chuleta.md)
<!-- /nav -->
