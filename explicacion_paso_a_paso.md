# Qué hicimos, paso a paso (explicado sin jerga)

## La idea
Querías hacer una tesis de doctorado buscando algo que un niño hace y que sirva para adivinar si de adulto va a emprender. Para eso se necesita una encuesta que siga a las mismas personas durante muchos años, y la hay: el NLSY79 de Estados Unidos. Sigue desde 1979 a miles de mujeres y, más tarde, a sus hijos, desde bebés hasta adultos.

## Paso 1. Buscar la idea
Te propuse varias cosas raras de la infancia (miedo a los extraños, la edad a la que empieza a caminar, el nivel de actividad). Revisé qué datos había de cada una y cuánta gente tenía datos de adulta. El miedo a extraños parecía bonito, pero la medida era mala (la mayoría de las madres decía que "casi nunca" tenían miedo) y la tesis habría salido débil.

## Paso 2. Cambiar de idea con honestidad
Busqué algo más sólido y elegí la **terquedad**: las madres contestan una pregunta sobre lo terco que es el niño y lo hacen cada dos años, así que hay una medida buena y repetida (seis de cada diez veces se parece a sí misma dos años después). La idea es que un niño más terco podría ser más independiente y, de adulto, trabajar por su cuenta.

## Paso 3. El plan, escrito antes de mirar nada
Escribí un documento diciendo qué íbamos a probar, con qué datos, qué números usaríamos y qué cuenta haríamos. Hice esto **antes** de mirar si la terquedad se relacionaba con trabajar por cuenta propia. Es como apostar antes de que ruede la pelota: así nadie puede decir luego que cambiamos la pregunta para que saliera bien.

## Paso 4. Probar que la máquina funciona
Antes de usar los datos reales, probé el programa con un resultado inventado:
- Con un resultado puro azar, el programa no encontró nada que repitiera.
- Con un efecto que escondí a propósito en la terquedad, lo encontró.
Así sabemos que el programa no inventa efectos y que sí detecta los grandes.

## Paso 5. La búsqueda automática
Tú preguntaste si la fuerza bruta de la IA podía descubrir cosas. Lo hice de la forma que no engaña: el programa probó **614** cosas de la infancia (juegos, hogar, salud, conducta...) en la mitad de las familias, escogió las 10 que mejor parecían y las volvió a probar en la **otra mitad**, que no había visto. Si algo es verdad, se repite en las dos mitades; si es casualidad, no.

## Paso 6. Fechar el plan
Quise dejar prueba de que el plan existía antes de los resultados. OSF y Zenodo no te dejaron crear cuenta, así que lo subimos a **GitHub** (el repositorio público) y calculé una "huella digital" de cada documento, que cambia si se toca una coma. Tú te la enviaste por email. Antes de correr los datos cerré dos detalles pendientes y volví a subirlo (esa versión también está fechada).

## Paso 7. Correr los datos reales
Se corrió una sola vez, el 15 de diciembre de 2026.

**Resultado de la terquedad.** Los niños más tercos trabajan por su cuenta solo un poco más (7 % más de probabilidad, con mucha incertidumbre). Con las reglas que fijamos, **no es suficiente para decir que está confirmado**. Tampoco cambia entre varones y mujeres. Con empresa registrada no hay relación.

**Una pista.** Comparando hermanos de la misma madre, el más terco tiene algo más de probabilidad de trabajar por su cuenta (unos 2 puntos porcentuales más). Es lo único prometedor, pero no se puede dar por confirmado.

**Resultado de la búsqueda de 614 cosas.** Una sola "se repitió", pero era un error de mi programa: una pregunta administrativa donde casi todos contestaron "sí" y solo diez niños contestaron "no", y esos diez producían el efecto. No cuenta. Es decir, **no se encontró ningún predictor**.

## Paso 8. El borrador final
Escribí el manuscrito completo (`manuscrito.md`) con el resultado tal cual salió, incluyendo mis errores, la lista de cosas que no se pudieron hacer (por ejemplo, leer un artículo completo) y la declaración de que la IA hizo el trabajo.

## Qué significa
- La terquedad del niño no predice con fuerza que de adulto vaya a emprender.
- Eso también es un resultado científico, porque está bien medido y bien contado.
- Lo que hay que hacer ahora: revisar el manuscrito, poner tu nombre y tu afiliación, comprobar las referencias y buscar dónde publicarlo o integrarlo en la tesis.

## Cosas que quedaron pendientes o que no pude hacer
- Leer completo el artículo de Obschonka (la editorial lo bloqueó).
- Enviar emails desde esta sesión (Gmail no está conectado).
- Verificar yo mismo las referencias antes de publicar: conviene que tú las compruebes.
