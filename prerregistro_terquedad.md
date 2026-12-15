# Terquedad en la niñez y trabajo por cuenta propia en la adultez

Borrador de prerregistro, versión 2 (13 de diciembre de 2026). Todavía no registrado. Reemplaza como plan principal a `prerregistro_miedo_extranos.md`.

**Estado de los datos:** se revisaron codificación, muestra y estabilidad de los predictores, y los totales del resultado en las submuestras de miedo, caminar y actividad. No se cruzó ningún predictor con el resultado. El código se probó con un resultado inventado al azar.

## 1. Pregunta

¿Los niños descritos por sus madres como más tercos (4 a 14 años) trabajan más por cuenta propia a los 25 años o más? ¿Difiere entre varones y mujeres?

## 2. Antecedentes

- Romper reglas de forma moderada en la adolescencia predijo emprender, solo en varones, en una muestra sueca seguida 37 años (Obschonka et al., 2013). https://www.sciencedirect.com/science/article/abs/pii/S0001879113001346
- En el NLSY79, la combinación de conductas ilícitas y aptitud en la adolescencia predice el empleo por cuenta propia con empresa constituida (Levine y Rubinstein, 2017; falta verificar en el texto qué cohorte usaron). https://www.nber.org/papers/w19276
- Tran, Yu, Wiklund y Stephan (2026) usaron estos mismos datos para TDAH (diagnóstico o consulta). No hallaron efecto directo; sí interacciones con inteligencia y sexo. En las secciones de medidas y controles que se leyeron no usan la escala de terquedad. https://doi.org/10.1111/apps.70113

En dos búsquedas no apareció un estudio de la terquedad infantil y la cuenta propia. Falta una revisión sistemática.

## 3. Datos y muestra

NLSY79 Child and Young Adult, archivo público 1979–2020. Con puntaje de terquedad y empleo informado a los 25+: **6.697 personas**.

## 4. Medidas

**Predictor.** Subescala *headstrong* del Behavior Problems Index, puntaje estándar ajustado por edad (todos los niños), promediado entre todas las rondas disponibles (mediana: 5) y estandarizado. La estabilidad del puntaje directo entre rondas separadas por 2 años es r = 0,57.

**Resultado principal.** Cuenta propia (clase de trabajador = 4) en al menos una ronda a los 25+. Quienes trabajan en un negocio familiar (clase 5) cuentan como 0.

**Resultado secundario.** Cuenta propia con empresa constituida en el mismo empleo.

## 5. Hipótesis

- **H1 (confirmatoria):** a más terquedad, más cuenta propia (OR > 1).
- **H2 (confirmatoria):** la asociación es más débil en mujeres (interacción < 1).
- **H3 (secundaria):** asociación positiva con empresa constituida.
- **Secundario:** miedo a extraños en la primera infancia (a más miedo, menos cuenta propia).

Con dos hipótesis confirmatorias se usa corrección de Holm (alfa global 0,05, bilateral).

## 6. Análisis

Como está en `scripts/analisis.py`: regresión logística con errores agrupados por madre. Covariables: sexo, grupo racial o étnico, año de nacimiento, orden de nacimiento, semanas de gestación, peso al nacer, educación y puntaje AFQT (revisión 2006) de la madre, cuenta propia de la madre entre el nacimiento del hijo y sus 14 años, y número de rondas adultas. Los datos de la madre salen del archivo principal NLSY79 1979–2022 (`scripts/extraer_madre.py`). La cuenta propia se codifica 3 hasta 1993 y 4 desde 1994. En la muestra, 1.646 de 6.697 tuvieron una madre con algún período por cuenta propia; faltan datos de esa variable en 304 y del AFQT en 260.

Sensibilidad: por sexo; cuenta propia en 2+ rondas; ponderación por probabilidad de seguimiento; comparación entre hermanos (lineal).

Equivalencia: intervalo de 90 % entero entre OR 0,83 y 1,20 = sin asociación relevante con la puntuación materna.

## 7. Potencia

200 simulaciones por celda, fiabilidad supuesta 0,6, sin covariables (`scripts/potencia.py`).

| OR verdadera del rasgo | Detecta el efecto |
|---|---|
| 1,15 | 62 % |
| 1,20 | 84 % |

No se calculó la potencia de H2, que será bastante menor.

## 8. Pendiente antes de registrar

- Leer Obschonka et al. y Levine y Rubinstein en texto completo.
- Decidir si se usan los pesos muestrales.

## 9. Limitaciones

Informa solo la madre, que también puede influir en que el hijo emprenda. Cuenta propia no equivale a emprendimiento. Muestra de Estados Unidos.
