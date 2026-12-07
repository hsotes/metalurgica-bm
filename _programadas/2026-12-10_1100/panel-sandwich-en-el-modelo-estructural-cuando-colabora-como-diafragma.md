---
title: "Panel sándwich en el modelo estructural: cuándo colabora como diafragma"
description: "El panel sándwich es cerramiento, pero una vez fijado a las correas con autoperforantes toma corte en su plano. Las normas europeas dicen hasta dónde se lo puede contar, y los ensayos muestran qué pasa cuando no se lo cuenta."
date: "2026-12-10"
author: "Ing. Hernán Soto Escalante"
image: "/blog/panel-sandwich-en-el-modelo-estructural-cuando-colabora-como-diafragma/portada.jpg"
category: "Estructuras"
tags: ["panel sándwich", "diafragma", "naves industriales", "arriostramientos", "cubiertas", "estructura metálica"]
---

En el modelo de una nave, el panel sándwich suele aparecer solo como carga: peso propio, nieve y viento repartidos sobre las correas. La estabilidad la dan los pórticos y los arriostramientos, y el panel queda afuera del cálculo.

En la nave construida, el panel no se entera de esa decisión. Se fija desde arriba con autoperforantes que lo atraviesan y se toman del ala de la correa, y los paneles quedan vinculados entre sí por el machihembre. Cuando la estructura se desplaza en el plano del techo, el conjunto la acompaña y los autoperforantes toman corte. La pregunta no es si colabora. Es cuánto, hasta dónde se lo puede contar y qué le pasa cuando nadie lo contó.

## Lo que la norma permite con chapa

El Eurocódigo 3, en su parte 1-3, tiene un apartado dedicado al diseño por diafragma de cerramiento, el llamado stressed skin design. Permite usar la chapa del techo como parte de la estructura para resistir desplazamientos en su propio plano. Pero lo limita desde la primera línea: sus disposiciones se aplican solo a diafragmas de chapa de acero.

Y aun para la chapa, fija condiciones que no son de cálculo sino de proyecto:

| Condición | Qué exige |
|---|---|
| Bordes | El diafragma necesita elementos de borde longitudinales que tomen los esfuerzos de ala |
| Recorrido de cargas | Las fuerzas tienen que llegar a fundación por pórticos arriostrados, otros diafragmas u otro sistema |
| Uniones | Conexiones capaces de transmitir los esfuerzos del diafragma a la estructura principal |
| Permanencia | La chapa se trata como un componente estructural que no se puede retirar sin un análisis |
| Documentación | La memoria y los planos tienen que advertir que el edificio está diseñado contando con el diafragma |
| Aberturas | Hasta el 3 % del área, sin cálculo especial; hasta el 15 %, solo justificado con cálculo detallado |

La norma agrega un criterio de falla: los fijadores no deben aflojarse, arrancarse ni cortarse antes de que se desgarre la chapa. El diafragma tiene que fallar por desgarro alrededor de los fijadores, que es una falla progresiva y visible.

## Lo que dicen las recomendaciones para panel sándwich

Para el panel sándwich existe un documento específico: las recomendaciones europeas para la estabilización de estructuras de acero con panel sándwich, publicadas por la ECCS y el CIB en 2014. Su alcance es más acotado de lo que se suele suponer.

Permiten contar el panel para estabilizar elementos aislados frente al pandeo: correas, vigas, columnas. Pero excluyen de forma expresa la transferencia de cargas horizontales, como el viento o el sismo, y aclaran que no cubren los casos en que el edificio entero se rigidiza con los paneles de techo y fachada.

Hay tres precisiones más que definen el detalle constructivo:

| Tema | Lo que establecen |
|---|---|
| Norma de producto | Usar el panel como elemento estabilizante queda fuera del alcance de la EN 14509, la norma del panel; debe regularse en cada país |
| Fijación oculta | Con fijaciones ocultas, como el clip de los paneles de fachada, el panel no aporta restricción lateral |
| Rigidez | La deformación propia del panel por corte suele ser despreciable: lo que gobierna es la flexibilidad de los fijadores |

También piden lo mismo que el Eurocódigo para la chapa: que el panel se trate como un componente que no se puede retirar ni modificar sin revisar el cálculo, que esa condición figure en la documentación del proyecto y que cualquier abertura posterior se vuelva a verificar.

## Lo que muestran los ensayos

En la Universidad Técnica de Cluj-Napoca, en Rumania, un grupo de investigación ensayó diafragmas de techo de panel sándwich y de chapa trapezoidal fijados a correas Z. Sus resultados, publicados entre 2023 y 2026, ponen números al comportamiento:

| Observación | Resultado |
|---|---|
| Rango lineal del panel sándwich | Hasta unos 5 a 10 kN; la chapa trapezoidal, hasta unos 15 a 20 kN |
| Modo de falla | Desgarro de la cara interior del panel alrededor de los autoperforantes |
| Pérdida de rigidez | Entre 10 y 25 kN, la rigidez cae aproximadamente a la mitad |
| Estanqueidad | Con unos 50 mm de desplazamiento, el cerramiento ya no impide el paso del agua |
| Qué aumenta la rigidez | Más nervios en el panel, más autoperforantes a la correa y, hasta cierto punto, más fijaciones de costura entre paneles |

En un caso numérico de una nave de 6 por 9 metros con panel de lana mineral de 60 mm, el desplazamiento máximo fue de 10,2 mm con el pórtico solo, 2,1 mm con arriostramiento de barras de 20 mm y 4,3 mm con el panel como diafragma. El panel rigidiza la nave; menos que el arriostramiento, pero mucho más que nada.

## El riesgo de no contarlo

Ese último dato tiene una lectura incómoda. Si el panel rigidiza la nave, también atrae carga, se la cuente o no. Los mismos investigadores advierten que suponer que el cerramiento no aporta restricción esconde un riesgo para el propio cerramiento cuando el arriostramiento no es lo bastante rígido, y que en el panel sándwich ese riesgo es mayor porque su rango de deformación es mucho más estrecho que el de la chapa.

En ese caso de estudio, con la capacidad del fijador y el ángulo de corte admisible, el desplazamiento relativo máximo entre el pórtico de testero y uno interior era de 3,5 mm. El modelo dio 4,2 mm. El límite del cerramiento se superaba, y el pórtico no tenía ningún problema.

Un arriostramiento flexible no deja al panel afuera del sistema: le transfiere la parte de la carga que el arriostramiento no toma. El panel la recibe por los autoperforantes, que son su punto débil.

## Lo que deja la experiencia

El panel sándwich es cerramiento, y en una nave la estabilidad tiene que estar resuelta por la estructura: pórticos, arriostramientos de techo y de fachada. Las normas europeas no autorizan a usar el panel como diafragma del edificio frente al viento, y con fijación oculta ni siquiera estabiliza las correas.

Pero eso no lo saca del modelo. No se trata de reforzar el panel para que trabaje como diafragma, sino de lo contrario: dimensionar el arriostramiento de techo, las cruces entre pórticos, con rigidez suficiente para que el desplazamiento en el plano del techo quede dentro de lo que soportan los autoperforantes. Si no la tiene, el panel trabaja igual, sin haber sido calculado para eso.

Cuando aparecen los problemas, suelen aparecer en el cerramiento: autoperforantes que ovalan el agujero, juntas que se abren y filtraciones en la cubierta. La estructura sigue en pie, y el problema se diagnostica como una falla de montaje del panel.

---

*Este apunte forma parte de la serie sobre sistemas compatibles con la estructura metálica. Se complementa con [arriostramientos: el sistema que hace estable a una nave](/blog/arriostramientos-el-sistema-que-hace-estable-a-una-nave/) y con [correas de cubierta: el elemento que gobierna el costo del techo](/blog/correas-de-cubierta-costo-del-techo/).*
