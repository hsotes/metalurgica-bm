---
title: "E-House en una planta siderúrgica: la envolvente frente al polvo que conduce"
description: "En una acería, el polvo que entra a la sala eléctrica conduce la corriente. El grado IP no alcanza para evitarlo: lo que protege los tableros es la presión que la envolvente es capaz de sostener."
date: "2026-12-09"
author: "Ing. Hernán Soto Escalante"
image: "/blog/e-house-en-planta-siderurgica-polvo-conductivo/portada.jpg"
category: "TBex"
tags: ["E-House", "shelters", "siderurgia", "presurización", "polvo conductivo", "infraestructura crítica"]
---

Una sala eléctrica prefabricada para una acería se especifica, casi siempre, como cualquier otro shelter: dimensiones, grado IP, climatización y carga de los equipos. Todo eso hace falta. Pero en una planta siderúrgica hay una condición que no aparece en las otras: el polvo que flota en el aire conduce la electricidad.

En una sala eléctrica común, el polvo es un problema de limpieza. En una acería es un problema de aislación.

## El polvo de una acería

El horno eléctrico de arco genera un polvo compuesto por varios metales. Según un artículo de 2020 de la revista de la AIST, la asociación siderúrgica de los Estados Unidos, el componente más común es el hierro, seguido por carbono, cal, zinc, manganeso, calcio y silicio. Las partículas pueden ser de apenas 0,3 micrones.

El mismo artículo lo dice sin rodeos: en recintos como las bóvedas de transformadores y las salas de centros de control de motores, el polvo metálico conductivo puede provocar un arco eléctrico. Y agrega que la cantidad de polvo que producen los hornos supera con creces lo que un filtro de aire acondicionado común está hecho para retener.

## El ambiente para el que se diseñó el tablero

La norma IEC 60664-1, que fija las distancias de aislación en los equipos de baja tensión, clasifica el ambiente que rodea a las partes con tensión en cuatro grados de contaminación:

| Grado | Ambiente |
|---|---|
| 1 | Sin contaminación, o solo contaminación seca no conductora |
| 2 | Contaminación no conductora; conductividad ocasional y temporaria por condensación |
| 3 | Contaminación conductora, o seca no conductora que se vuelve conductora por condensación |
| 4 | Conductividad persistente, causada por polvo conductor, lluvia o nieve |

Las distancias entre conductores que tiene un tablero se dimensionan para un grado determinado, y los de uso industrial suelen fabricarse para el grado 3. Al lado de un horno eléctrico, el ambiente exterior es grado 4.

Esa diferencia es la que tiene que cubrir la envolvente. Su función en una acería no es solo resguardar los equipos de la intemperie: es bajar el ambiente que los rodea hasta el grado para el que fueron diseñados. Si no lo consigue, el polvo se deposita sobre aisladores y soportes de barras, forma caminos de fuga superficiales y la aislación se degrada hasta que se produce la descarga. No hace falta que nada se rompa.

La condensación entra en la misma cuenta. La tabla muestra que un polvo seco y poco conductor pasa al grado 3 cuando se humedece, y una sala que condensa en invierno empeora el ambiente que debía mejorar.

## Por qué el grado IP no alcanza

La primera respuesta suele ser pedir un grado IP alto. El código IP de la norma IEC 60529 tiene dos niveles para el polvo: el 5, protegido contra el polvo, que admite su entrada en cantidad que no perjudique el funcionamiento, y el 6, estanco al polvo.

Hay dos razones por las que el número no resuelve el problema. La primera es el ensayo: la norma verifica la protección con talco, un polvo que no conduce. Una cantidad de polvo inofensiva cuando es talco no lo es cuando es hierro y carbono.

La segunda es que una sala eléctrica no es un gabinete cerrado. Tiene puertas que se abren, personal que entra, cables que la atraviesan y aire que se renueva. Cada una de esas condiciones es un camino para el polvo, y ninguna figura en el ensayo.

## La presión positiva y su límite

La solución que se usa en salas eléctricas, salas de control y cabinas de equipos en ambientes polvorientos es la presurización: inyectar aire exterior filtrado para que la sala quede a una presión levemente mayor que la de afuera. Así, por cualquier rendija el aire sale en lugar de entrar.

El NIOSH, el instituto de salud ocupacional de los Estados Unidos, estudió durante años este tipo de sistemas en cabinas y salas de control de la minería. Sus trabajos concluyen que un sistema eficaz depende de dos componentes:

| Componente | Qué exige |
|---|---|
| Sistema de filtrado | Una toma de aire exterior presurizada y un circuito de recirculación que vuelva a filtrar el aire interior |
| Envolvente | Integridad suficiente para sostener la presión: burletes de puerta nuevos y fisuras y agujeros sellados aumentan mucho la presión que se alcanza |

En un caso publicado en 2016, una sala de control de una planta de procesamiento de minerales, el sistema con filtros MERV 16 logró una presión positiva de entre 0,01 y 0,02 pulgadas de columna de agua, unos 2,5 a 5 pascales. Los autores aclaran que una presión mayor habría sido preferible. También registraron que, al año, la carga de los filtros había bajado el caudal de aire exterior de 118 a 80 pies cúbicos por minuto, y la presión había caído con él.

El NIOSH agrega una condición: para que no entre aire con polvo, la presión estática interior tiene que superar la presión dinámica del viento. Esa relación permite poner los números en escala. La presión dinámica del viento vale 0,613 por la velocidad al cuadrado, en pascales y metros por segundo:

| Presión interior | Viento que equilibra |
|---|---|
| 5 Pa | unos 10 km/h |
| 25 Pa | unos 23 km/h |
| 50 Pa | unos 33 km/h |

Una sala que sostiene 5 pascales está protegida en una tarde calma y deja de estarlo con una brisa. Por eso la presión que se puede sostener es la variable de diseño, y esa presión no la fija el equipo de ventilación: la fija la envolvente. Con la misma toma de aire, una sala bien sellada llega a una presión varias veces mayor que una con juntas abiertas.

## Los gases, aparte

El polvo no es lo único que flota en una planta siderúrgica. Cerca de coquerías y de procesos con azufre aparecen gases que corroen el cobre y la plata de los circuitos electrónicos. La norma ANSI/ISA-71.04 clasifica la agresividad del ambiente por el espesor de corrosión que forma sobre una lámina de cobre en 30 días:

| Nivel | Corrosión del cobre en 30 días |
|---|---|
| G1, leve | menos de 300 Å |
| G2, moderado | menos de 1.000 Å |
| G3, severo | menos de 2.000 Å |
| GX, muy severo | 2.000 Å o más |

Un filtro de partículas no retiene gases. Si la medición da G2 o más, la toma de aire necesita además filtración química, y la presurización vuelve a ser la condición para que todo el aire que entra pase por ella.

## Lo que deja la experiencia

Un E-House para una planta siderúrgica no se define por el grado IP de la ficha. Se define por la presión diferencial que es capaz de sostener, y esa presión se decide en la fabricación, no en el catálogo del equipo de aire: en las juntas entre paneles, en el sellado de cada pasamuros de cables, en las puertas y en la integridad de la envolvente después del transporte y el montaje.

El resto es operación: un manómetro diferencial a la vista, que muestre la presión real de la sala, vale más que un calendario de cambio de filtros. La sala no falla el día en que entra el polvo. Falla meses después, cuando el polvo que entró de a poco cierra el camino entre dos barras.

---

*Este apunte forma parte de la serie técnica TBex sobre shelters para infraestructura crítica. Se complementa con [grado de protección IP de un shelter: dónde aplica y dónde deja de aplicar](/blog/grado-de-proteccion-ip-de-un-shelter/) y con [condensación dentro de un shelter climatizado: el punto de rocío en la envolvente](/blog/condensacion-en-un-shelter-punto-de-rocio-y-puentes-termicos/).*
