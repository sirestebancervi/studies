# Terquedad en la niñez y trabajo por cuenta propia en la adultez: un estudio preregistrado con el NLSY79 Child and Young Adult

**Autor:** Esteban Leonardo Cervi, investigador independiente (https://www.estebancervi.com)
**Fecha de esta versión:** 15 de diciembre de 2026
**Plan fechado y código:** https://github.com/sirestebancervi/childhood-temperament-entrepreneurship-prereg (commit del plan v2: `5421dd0`; enmienda v3: `d65f641`)

## Resumen

**Objetivo.** Probar si la terquedad infantil, valorada por la madre entre los 4 y los 14 años, predice el trabajo por cuenta propia a partir de los 25 años, y explorar de forma automática si algún otro rasgo de la infancia lo predice mejor.

**Método.** Estudio longitudinal con 6.697 hijos de mujeres del NLSY79 (895 con trabajo por cuenta propia). Predictor: subescala *headstrong* del Behavior Problems Index, promediada entre rondas y estandarizada. Análisis confirmatorio preregistrado (regresión logística con errores agrupados por madre, corrección de Holm para dos hipótesis). Búsqueda exploratoria de 614 predictores infantiles con descubrimiento y confirmación en mitades de familias separadas.

**Resultados.** La terquedad no se asoció de forma confirmada con la cuenta propia (OR por desviación típica = 1,07; IC 95 % 0,99–1,16; p = 0,077; umbral de Holm 0,025). La asociación no difirió entre sexos (interacción OR = 1,00; p = 0,98) ni se observó con empresa constituida (OR = 0,98). Entre hermanos, una desviación típica más de terquedad se asoció con +2,4 puntos porcentuales de cuenta propia (IC 95 % +0,7 a +4,1; análisis de sensibilidad, sin corrección múltiple). De 614 predictores, uno replicó, y el examen posterior mostró que lo producían 10 respuestas atípicas de un ítem administrativo; no se considera un hallazgo.

**Conclusión.** La terquedad infantil percibida por la madre no es un predictor fuerte del trabajo por cuenta propia. Un efecto pequeño no puede descartarse y la señal entre hermanos justifica replicarla en otra muestra.

**Palabras clave:** terquedad infantil, trabajo por cuenta propia, emprendimiento, estudio longitudinal, preregistro, NLSY79.

## 1. Introducción

Una línea de investigación sostiene que las conductas de ruptura de reglas en la adolescencia anticipan el emprendimiento adulto. En una muestra sueca seguida durante unos 37 años, la ruptura de reglas en la escuela, en casa y en el tiempo libre se asoció con fundar una empresa, sobre todo en varones (Obschonka et al., 2013). En el NLSY79, las conductas ilícitas medidas en 1980 y la aptitud cognitiva predicen, sobre todo en combinación, el trabajo por cuenta propia con empresa constituida (Levine y Rubinstein, 2017). El mismo cohorte se ha usado para estudiar el temperamento infantil y resultados vitales (Wright y Jackson, 2022) y el TDAH y el emprendimiento (Tran et al., 2026). Ninguno de estos trabajos examina la terquedad infantil observada por la madre, que es una manifestación temprana y moderada de oposición a las normas.

Este estudio pregunta si los niños descritos como más tercos trabajan más por cuenta propia de adultos y si la relación difiere entre varones y mujeres. Se añadió una búsqueda automática de otros predictores infantiles, con reglas fijadas de antemano, para evaluar si algún rasgo que no se nos hubiera ocurrido tiene más poder predictivo.

## 2. Método

### 2.1 Preregistro y desviaciones

El plan se fijó antes de cruzar ningún predictor con el resultado real. Con el resultado real solo se vieron los totales de la muestra (número de personas con empleo adulto y de personas por cuenta propia). El código se probó con un resultado inventado al azar. No se pudo registrar en OSF ni en Zenodo (la verificación de la cuenta falló), de modo que el plan se fechó con un repositorio público de GitHub y con huellas SHA-256 enviadas por correo. La versión 3 del plan, anterior al análisis real, cerró dos puntos que la versión 2 dejaba abiertos: no se usan pesos muestrales y se completó la lectura de los antecedentes. El análisis se ejecutó una sola vez el 15 de diciembre de 2026. Las desviaciones y los fallos conocidos se detallan en la sección 5.

### 2.2 Datos y muestra

NLSY79 Child and Young Adult, archivo público 1979–2020, unido con el archivo principal del NLSY79 1979–2022 para los datos de la madre. La muestra son las personas con puntaje de terquedad y empleo informado a los 25 años o más: **6.697** (3.339 varones y 3.358 mujeres).

### 2.3 Medidas

**Predictor.** Subescala *headstrong* del Behavior Problems Index, en su puntaje estándar ajustado por edad para todos los niños, informado por la madre entre los 4 y los 14 años, promediado entre todas las rondas disponibles (mediana de 5) y estandarizado. La estabilidad entre rondas separadas por dos años es r = 0,57.

**Resultado principal.** Trabajo por cuenta propia (clase de trabajador = 4) en al menos una ronda a los 25 años o más. El trabajo en un negocio familiar cuenta como 0. **Secundario:** cuenta propia con empresa constituida en el mismo empleo (250 casos).

**Covariables.** Sexo, grupo racial o étnico, año de nacimiento, orden de nacimiento, semanas de gestación, peso al nacer, educación y puntaje AFQT de la madre, cuenta propia de la madre entre el nacimiento del hijo y sus 14 años, y número de rondas adultas. A los datos faltantes se les asignó la media con un indicador de dato faltante.

### 2.4 Análisis confirmatorio

Regresión logística con errores estándar robustos agrupados por madre. Dos hipótesis confirmatorias, con la corrección de Holm (alfa global 0,05, bilateral):

- **H1:** a más terquedad, más cuenta propia (OR > 1).
- **H2:** la asociación es más débil en mujeres (interacción terquedad × mujer < 1).

La hipótesis secundaria H3 es la asociación con empresa constituida. Los análisis de sensibilidad fueron: por sexo, cuenta propia en 2 o más rondas, ponderación por probabilidad de seguimiento y comparación entre hermanos (modelo lineal de probabilidad con efectos fijos de madre). El miedo a extraños en la primera infancia se evaluó como predictor secundario. Se fijó un criterio de equivalencia (IC 90 % dentro de OR 0,83–1,20).

**Potencia.** Con una fiabilidad supuesta de 0,6 y sin covariables, la simulación (200 repeticiones) indica una potencia del 62 % para OR = 1,15 y del 84 % para OR = 1,20. No se calculó la potencia de H2, que es menor.

### 2.5 Búsqueda exploratoria

Preguntas del archivo infantil respondidas entre los 0 y los 14 años de las familias de temperamento, desarrollo motor y social, problemas de conducta, hogar, observación del hogar, autoinforme del niño, escuela, salud, antecedentes del niño y autoconcepto, más los puntajes de las pruebas cognitivas. Se excluyeron las variables sobre negocios o cuenta propia, fechas, identificadores, variables de control de la encuesta, percentiles y puntajes por sexo. Cada respuesta se estandarizó por pregunta y edad y se promedió por niño. Se exigieron al menos 3.000 personas con empleo a los 25 años o más y menos del 95 % de valores iguales. Quedaron **614 predictores**.

La muestra se dividió por familias con un hash de la madre y una semilla fija (hermanos en la misma mitad). En la primera mitad se ajustó una regresión logística por predictor con las mismas covariables y se eligieron los 10 de menor p (descartando correlaciones de 0,7 o más entre ellos). En la segunda mitad se probaron esos 10 con la corrección de Holm. La búsqueda se ejecutó una sola vez. Antes de usar datos reales se probó con resultados inventados: con un resultado al azar, 37 de 613 predictores tuvieron p < 0,05 en la primera mitad y ninguno de los 10 mejores replicó; con un efecto grande escondido en la terquedad (OR cercano a 1,65), la terquedad quedó primera y replicaron 7 de 10.

## 3. Resultados

### 3.1 Análisis confirmatorio

**Tabla 1.** Terquedad infantil (por desviación típica) y trabajo por cuenta propia a los 25 años o más.

| Análisis | n | Casos | OR | IC 95 % | p |
|---|---|---|---|---|---|
| **H1** terquedad → cuenta propia | 6.697 | 895 | 1,07 | 0,99–1,16 | 0,077 |
| **H2** terquedad × mujer | 6.697 | 895 | 1,00 | 0,86–1,17 | 0,978 |
| H3 terquedad → empresa constituida | 6.697 | 250 | 0,98 | 0,85–1,13 | 0,773 |
| Solo varones | 3.339 | 494 | 1,07 | 0,96–1,19 | 0,251 |
| Solo mujeres | 3.358 | 401 | 1,08 | 0,96–1,22 | 0,187 |
| Cuenta propia en 2 o más rondas | 6.697 | 259 | 1,03 | 0,90–1,19 | 0,642 |
| Ponderado por seguimiento | 6.697 | 895 | 1,06 | 0,97–1,15 | 0,183 |
| Miedo a extraños (secundaria) | 3.335 | 340 | 0,93 | 0,82–1,05 | 0,226 |
| Miedo, 4 ítems (secundaria) | 3.335 | 340 | 0,96 | 0,84–1,10 | 0,598 |

Con la corrección de Holm, H1 exigía p < 0,025 y H2 p < 0,05: **ninguna se confirma**. La estimación de H1 va en la dirección prevista y su límite inferior queda justo en el nulo. La asociación es parecida en varones y en mujeres.

En la comparación entre hermanos (n = 5.621), una desviación típica más de terquedad se asoció con +0,0241 de probabilidad de cuenta propia (IC 95 % +0,0074 a +0,0409). Este análisis era de sensibilidad y queda fuera de la corrección de Holm.

Los intervalos de las filas anteriores caben dentro del criterio de equivalencia (OR 0,83–1,20). Dado que la medida de la madre tiene una fiabilidad limitada, esta equivalencia no debe leerse como ausencia de efecto: descarta efectos medianos o grandes, no efectos pequeños.

### 3.2 Búsqueda exploratoria

De 614 predictores probados en la primera mitad, 38 tuvieron p < 0,05 (lo esperable por azar es unos 31) y 1 tuvo q < 0,10. En la segunda mitad **replicó 1 de 10** predictores (Tabla 2). La lista completa está en `resultados/todos_real.csv`.

**Tabla 2.** Los 10 mejores predictores de la primera mitad y su prueba en la segunda mitad.

| Predictor | OR (primera mitad) | OR (segunda mitad) | p (segunda mitad) | ¿Replica? |
|---|---|---|---|---|
| Antecedentes: verificar con la madre si la edad es correcta | 1,25 | 1,22 | 0,0011 | Sí |
| Desarrollo (22–47 meses): dibuja figuras con 2 o más partes del cuerpo | 1,21 | 1,13 | 0,073 | No |
| Autoinforme: en un día de verano lee libros o revistas por gusto | 0,79 | 0,95 | 0,525 | No |
| Desarrollo (22–47 meses): ha ido solo al baño | 1,30 | 1,04 | 0,615 | No |
| Antecedentes: asiste actualmente a preescolar | 1,18 | 1,03 | 0,617 | No |
| Autoinforme: dónde aprendió más sobre computadoras | 1,19 | 0,97 | 0,696 | No |
| Autoinforme: se siente demasiado ocupado para hacerlo todo | 0,83 | 0,99 | 0,820 | No |
| Observación del hogar: edificio sin riesgos estructurales o de salud | 1,19 | 1,01 | 0,902 | No |
| Autoinforme: en un día de verano ve televisión | 0,72 | 0,99 | 0,939 | No |
| Hogar (6–9 años): cercanía que siente el niño hacia la madre | 1,22 | 0,99 | 0,949 | No |

El único predictor que replicó es un ítem administrativo de verificación. Casi todos los niños respondieron "sí" y solo 10 respondieron "no"; al estandarizar por edad, esas 10 respuestas toman valores entre −8 y −22 desviaciones típicas, y son ellas las que generan el efecto. **No se interpreta como hallazgo.** Los otros nueve predictores no replicaron y sus estimaciones en la segunda mitad quedan cerca de 1.

## 4. Discusión

La terquedad infantil percibida por la madre no predijo de forma confirmada el trabajo por cuenta propia a partir de los 25 años. La estimación puntual (OR = 1,07 por desviación típica) y su intervalo (0,99–1,16) descartan efectos de tamaño mediano o grande, pero no un efecto pequeño. No hubo diferencia entre sexos, lo que no apoya que el efecto sea propio de los varones, y tampoco se observó asociación con empresa constituida, que es la forma del emprendimiento más cercana a la que describe Levine y Rubinstein (2017).

La única señal que merece seguimiento es la comparación entre hermanos, con una asociación positiva y un intervalo que excluye el cero. Al comparar hermanos se controla lo que comparten (familia, barrio, recursos), por lo que esta señal es menos vulnerable a la confusión familiar que la estimación general. Su interpretación es prudente por tres razones: es un análisis de sensibilidad sin corrección múltiple, usa un modelo lineal de probabilidad, y los hermanos pueden diferir en cómo los percibe la madre. Debe tratarse como hipótesis para una nueva muestra.

La búsqueda automática con datos reales no produjo hallazgos utilizables. Su comportamiento fue el esperado ante un resultado de ruido: unos 38 predictores con p < 0,05 de 614, un solo "replicador" y ese replicador un artefacto. Esto sugiere que, en este cohorte y con medias muestras, ningún rasgo infantil de los 614 medidos tiene un efecto mediano o grande sobre la cuenta propia que sea detectable con este método.

### Limitaciones

- La terquedad la informa solo la madre. Su valoración puede reflejar su propio carácter o su estilo de crianza, y la madre también puede influir en que el hijo emprenda.
- El trabajo por cuenta propia no equivale a emprendimiento. Incluye oficios independientes que difieren del emprendimiento de alto crecimiento, y el número de casos con empresa constituida es pequeño.
- Se controlaron el nivel educativo y el AFQT de la madre y su trabajo por cuenta propia, pero no el ingreso familiar ni la presencia de dos padres, que sí controlan Levine y Rubinstein (2017).
- La fiabilidad de la medida limita la potencia y atenúa cualquier efecto real.
- Con media muestra en cada paso, la búsqueda solo detecta efectos medianos o grandes.
- Las respuestas categóricas se trataron como ordenadas.
- Muestra de Estados Unidos, sin pesos muestrales.
- No se pudo leer el texto completo de Obschonka et al. (2013); lo citado se basa en su resumen y en descripciones de prensa.

## 5. Desviaciones y fallos del procedimiento

1. El plan no se registró en OSF ni en Zenodo. Se fechó con GitHub y huellas SHA-256 (sección 2.1).
2. La versión 3 del plan se redactó antes del análisis real. Los cambios fueron cerrar el uso de pesos y completar los antecedentes.
3. **El filtro de predictores casi constantes de la búsqueda se aplicó después de estandarizar.** No detectó un ítem con 10 respuestas atípicas, que acabó siendo el único predictor que replicó. Se decidió no corregir el filtro ni repetir la búsqueda, porque habría permitido cambiar el resultado después de verlo. Se informan los resultados tal como salieron.
4. El criterio de equivalencia del plan resultó insuficiente para concluir ausencia de efecto con una medida poco fiable (sección 3.1).
5. Después del análisis real no se hizo ningún análisis de resultados que no estuviera en el plan. Solo se inspeccionó la distribución del ítem administrativo que replicó, sin cruzarla con el resultado, para entender por qué salió.

## 6. Declaraciones

**Uso de inteligencia artificial.** El diseño del análisis, el código, la ejecución y la redacción de este manuscrito se realizaron con un asistente de inteligencia artificial (Claude, de Anthropic). El autor dirigió al asistente de inteligencia artificial y el desarrollo de la investigación: fijó el objetivo, eligió entre las alternativas que el asistente propuso en cada etapa (incluidos el tema del estudio y la búsqueda exploratoria) y aprobó el plan antes de que se analizara ningún dato del resultado real. El autor firma como responsable de todo el contenido. Los datos, el código y el historial de cambios son públicos para que cualquier lector pueda reproducirlos.

**Datos y código.** Los datos son públicos (NLS, Bureau of Labor Statistics) y no se redistribuyen. El código, los planes y los resultados están en el repositorio indicado arriba.

**Conflictos de interés.** El autor declara no tener conflictos de interés.

**Financiación.** El autor no recibió financiación específica para este trabajo.

## Referencias

- Levine, R. y Rubinstein, Y. (2017). Smart and illicit: Who becomes an entrepreneur and do they earn more? *Quarterly Journal of Economics*. NBER Working Paper 19276. https://www.nber.org/papers/w19276
- Obschonka, M., Andersson, H., Silbereisen, R. K. y Sverke, M. (2013). Rule-breaking, crime, and entrepreneurship: A replication and extension study with 37-year longitudinal data. *Journal of Vocational Behavior, 83*, 386–396. https://doi.org/10.1016/j.jvb.2013.06.007
- Tran, Yu, Wiklund y Stephan (2026). TDAH y emprendimiento con datos del NLSY79. https://doi.org/10.1111/apps.70113
- Wright, A. J. y Jackson, J. J. (2022). Childhood temperament and adulthood personality differentially predict life outcomes. *Scientific Reports*.
