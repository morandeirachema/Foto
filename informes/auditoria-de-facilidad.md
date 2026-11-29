# Auditoría para que el repo sea más fácil (29 de noviembre de 2026)

## Lo que pidió el dueño

«Audit, sort and refactor all the repo to be more easy»: auditar, ordenar y refactorizar todo el repo para que sea más fácil.

## Cómo se auditó

Con scripts sobre todo el repo: los títulos de cada capítulo (cuántos `#`, qué `##` y en qué orden), en cuántos sitios se repite la lista de capítulos, el orden de las secciones en cada página, a qué hace falta tener en la mano para cerrar cada casilla de PENDIENTES, los saltos de página de los PDF y los 67 enlaces del test interactivo contra los títulos actuales.

## Lo encontrado y lo hecho

| Hallazgo | Qué se hizo |
|---|---|
| La lista de capítulos estaba en tres sitios (README de la raíz, README de cada sección e introducción), y la de la raíz se desfasaba | El [README](../README.md) es una portada de 112 líneas (antes, 267): TL;DR, una fila por sección, las hojas para imprimir y qué hay en cada carpeta. La lista vive en el índice de cada sección |
| El «Por dónde empiezo» del README (22 entradas) repetía el índice | Lo que faltaba en el [INDICE](../INDICE.md) entra en «Por pregunta», agrupado en empezar, disparar, editar y mejorar |
| El Pixel iba entre la a6700 y retoques, sin número, y los pies de los índices saltaban de la a6700 a retoques | Un solo orden de lectura: conceptos → a6700 → retoques → Pixel, en el README, en los pies de los índices, en los scripts y en `comprobar.py` |
| PENDIENTES mezclaba temas y fechas: las pruebas con la cámara estaban repartidas en cinco secciones | [PENDIENTES](../PENDIENTES.md), por lo que necesitas en la mano: RAW (5), la cámara (15), Luminar y el Mac (25), el Pixel (12), datos y decisiones (12), y lo hecho al final. Un script comprobó que están las 83 casillas, ni una más ni una menos |
| El [atlas](../conceptos/07-atlas-de-encuadres.md) y [calle y arquitectura](../manejo-a6700/13-calle-y-arquitectura.md) marcaban sus partes (Fauna, Cielo, Calle, Arquitectura) como títulos de capítulo: en el PDF, cada una saltaba de página | Las partes van con `##` y sus apartados con `###`; los PDF de conceptos y de manejo tienen una página menos |
| El apartado de arreglos tenía siete nombres («Si la foto sale…», «Si la foto sale mal», «Si la foto no funciona…»…) | Todos se llaman «Si sale mal…»; los de menús y configuración siguen con «Si algo no cuadra…» |
| Aves y calle y arquitectura cerraban en otro orden que las demás recetas | Todas: … · Ejercicio · Por qué funciona · Referencias |
| [El AF a fondo](../manejo-a6700/17-af-y-exposicion-a-fondo.md) metía todo en un solo apartado, «Safari avanzado» | Sus cuatro bloques son apartados propios |
| Retoques tenía tres filas de «Empieza por aquí» para imprimir | Una sola |
| «Deberes antes del viaje», con el viaje ya hecho | «Deberes (7 tardes)» |

## Lo que no se tocó, y por qué

- **La numeración de los capítulos.** Sería la tercera renumeración en dos días: rompería los PDF ya impresos, la tabla de equivalencias y los enlaces del test. Si algún día se renumera, estos son los candidatos a fusionar: los dos glosarios (conceptos 13 y retoques 18), las tres referencias del menú (manejo 19, 20 y 21) y el equipo con las mejoras (manejo 15 y 18).
- **Las carpetas de la raíz** (`informes/`, `notas-de-investigacion/`, `sources/`, `tools/`). Moverlas rompería enlaces y comandos sin ganar nada al leer; el README las separa en «para aprender» y «para revisar el repo».
- **El test interactivo.** Sus 67 enlaces se comprobaron contra los títulos nuevos y ninguno ha cambiado: no hace falta republicarlo.

## Lo que vigila ahora `comprobar.py`

Un solo `#` por capítulo; el apartado de arreglos se llama «Si sale mal…»; el ejercicio va antes de «Por qué funciona»; «Referencias» cierra el capítulo; el resumen de PENDIENTES cuenta bien las abiertas.
