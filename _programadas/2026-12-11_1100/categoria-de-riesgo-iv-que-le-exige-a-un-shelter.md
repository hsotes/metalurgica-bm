---
title: "Categoría de riesgo IV: qué le exige a la estructura de un shelter"
description: "Para el viento, el reglamento argentino trata igual a la categoría III que a la IV. La diferencia aparece en otro lado: en el sismo, en el anclaje de los equipos y en una palabra que cambia el objetivo del diseño, funcionamiento."
date: "2026-12-11"
author: "Ing. Hernán Soto Escalante"
image: "/blog/categoria-de-riesgo-iv-que-le-exige-a-un-shelter/portada.jpg"
category: "TBex"
tags: ["shelters", "categoría de riesgo", "CIRSOC 102", "CIRSOC 103", "instalaciones esenciales", "infraestructura crítica"]
---

Un shelter de telecomunicaciones o de energía a veces llega con una línea en la especificación: estructura categoría de riesgo IV. Es la categoría más alta, la de las instalaciones esenciales, y suele leerse como un viento más fuerte en el cálculo.

En el reglamento argentino de viento, la categoría IV no tiene un viento más fuerte que la III. Lo que la distingue está en otra parte, y no es solamente estructural.

## Qué entra en la categoría IV

El reglamento CIRSOC 102 clasifica las construcciones en cuatro categorías según la consecuencia de su falla. La IV agrupa, en su Tabla A-1, los edificios y estructuras diseñados como instalaciones esenciales. Entre sus ejemplos figuran tres que alcanzan directamente a un shelter:

| Ejemplo de la Tabla A-1 | Caso típico de shelter |
|---|---|
| Centros de comunicaciones y otras instalaciones necesarias para respuestas a emergencias | Sala de equipos de una red de emergencias o de seguridad |
| Estaciones generadoras de energía y otras instalaciones de utilidad pública necesarias en una emergencia | Sala de control de una central de respaldo |
| Estructuras auxiliares necesarias para la operación de las de categoría IV durante una emergencia, incluidas torres de comunicación y estructuras de subestaciones eléctricas | Shelter de la subestación o del enlace que alimenta a un hospital |

La misma tabla ubica en la categoría III a las estaciones de generación y otras instalaciones de utilidad pública no incluidas en la IV. El criterio no es el tipo de equipo que aloja el shelter, sino si su función es necesaria durante una emergencia. Y el reglamento agrega una regla: cada construcción se asigna a la categoría aplicable más alta.

## El viento: III y IV pesan lo mismo

La Tabla 1 del CIRSOC 102 asigna el factor de importancia que multiplica la presión de viento:

| Categoría | Factor de importancia |
|---|---|
| I | 0,87 |
| II | 1,00 |
| III | 1,15 |
| IV | 1,15 |

Los comentarios del reglamento explican el número: 1,15 corresponde a un viento con un intervalo de recurrencia de 100 años, contra 50 años de la categoría II. Para el viento, un shelter en categoría IV se calcula igual que uno en categoría III.

La norma estadounidense ASCE 7 sí las separa. Desde su edición de 2016 usa mapas de viento distintos por categoría, con períodos de retorno de 300, 700, 1.700 y 3.000 años para las categorías I a IV. El proyecto del nuevo CIRSOC 102, en discusión pública desde 2024, adopta ese formato de mapas por categoría, pero usa el mismo mapa de 1.700 años para la III y la IV.

Si la especificación pide categoría IV pensando en el viento, en Argentina cambia poco respecto de la III. Lo que cambia es todo lo demás.

## El sismo: el grupo Ao

El reglamento sísmico INPRES-CIRSOC 103 no habla de categorías sino de grupos. El equivalente de la categoría IV es el grupo Ao, y su definición es la clave de todo el tema:

> Son construcciones cuyas estructuras, instalaciones, equipamientos y accesibilidad deben mantenerse en funcionamiento luego de ocurrido un terremoto destructivo.

Entre sus ejemplos figuran las centrales de comunicación y radioemisoras de alcance regional y las centrales de energía de emergencia. Las centrales telefónicas y de energía que no cumplen una función de emergencia quedan en el grupo A.

Las diferencias con una construcción común, del grupo B, son concretas:

| Exigencia | Grupo Ao | Grupo B |
|---|---|---|
| Factor de riesgo | 1,5 | 1,0 |
| Distorsión de piso admisible, con elementos no estructurales que pueden dañarse | 0,010 | 0,015 |
| Factor de importancia de componentes y equipos | 1,5 | 1,0 |
| Distorsión máxima de componentes | 1,0 % | 2,0 % |
| Zona sísmica 0 | Se aplica el reglamento completo | Exenciones del reglamento |

La última fila importa en el área metropolitana de Buenos Aires, que está en zona 0: para un shelter del grupo Ao no rigen las simplificaciones de esa zona.

## La palabra que cambia el objetivo

La definición del grupo Ao no dice que la estructura no colapse. Dice que la estructura, las instalaciones, el equipamiento y el acceso sigan funcionando. La agencia federal de emergencias de los Estados Unidos, FEMA, describe del mismo modo las instalaciones esenciales de la ASCE 7: construcciones destinadas a seguir operativas ante cargas ambientales extremas.

Para un shelter, eso traslada buena parte de la exigencia de la estructura a su contenido. El factor de importancia 1,5 de los componentes alcanza a los racks, los tableros, los equipos de climatización y los bancos de baterías. Un shelter que queda en pie con los racks volcados o el equipo de aire caído del techo cumple la categoría de su estructura y falla la de su función.

En la práctica, eso se traduce en el anclaje de cada equipo al piso o a la estructura, en la capacidad del piso y del bastidor para tomar esas reacciones y en la verificación de las distorsiones para que las puertas sigan abriendo después del evento.

## En telecomunicaciones, la categoría IV no es la regla

La norma ANSI/TIA-222-H, que rige las estructuras de antenas en buena parte de América, también usa categorías de riesgo. Ubica en la categoría III las estructuras de redes no redundantes y reforzadas para defensa civil, rescate o emergencias. Reserva la IV para las que, si fallan, comprometen la funcionalidad de instalaciones de categoría IV. Un documento técnico de la asociación de infraestructura inalámbrica WIA señala que la categoría II es la que rige por defecto, salvo que la especificación de compra indique otra.

El sector que más shelters usa no los trata, por regla general, como instalaciones esenciales. Cuando la categoría IV aparece, es porque la función del sitio lo justifica.

## Lo que deja la experiencia

La categoría de riesgo IV no se resuelve con un coeficiente más alto en el cálculo de viento. En Argentina, para el viento, no hay diferencia con la categoría III. La diferencia está en el sismo y, sobre todo, en el objetivo: la instalación tiene que seguir funcionando.

Eso convierte al shelter en un sistema que se verifica entero: estructura, anclaje a la fundación, anclaje de cada equipo y deformaciones compatibles con lo que aloja. El shelter de categoría IV que falla después de un sismo rara vez lo hace en la estructura. Lo hace adentro, en lo que nadie ancló.

---

*Este apunte forma parte de la serie técnica TBex sobre shelters para infraestructura crítica. Se complementa con [acciones de viento sobre un shelter: por qué importa la localidad exacta](/blog/acciones-de-viento-sobre-un-shelter-localidad-exacta/) y con [anclaje de un shelter: reacciones de diseño y frontera con la fundación](/blog/anclaje-shelter-reacciones-frontera-fundacion/).*
