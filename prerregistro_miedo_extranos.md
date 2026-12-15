# Miedo a los extraños en la primera infancia y trabajo por cuenta propia en la adultez

Borrador de prerregistro, versión 1 (13 de diciembre de 2026). Todavía no registrado.

**Estado de los datos:** se revisaron la codificación, la distribución del predictor y el tamaño de muestra. No se cruzó el predictor con ningún resultado laboral.

## 1. Pregunta

¿Los bebés que muestran menos miedo ante lo desconocido trabajan más por cuenta propia a los 25 años o más?

## 2. Antecedentes

- La inhibición conductual a los 14 meses predijo adultos más reservados a los 26 años, pero no educación ni logro profesional (Tang et al., 2020, PNAS, n = 165). https://www.pnas.org/doi/10.1073/pnas.1917376117
- En adultos, la tolerancia al riesgo se asocia con trabajar por cuenta propia (Caliendo, Fossen y Kritikos). https://docs.iza.org/dp5566.pdf
- Las medidas infantiles de preferencia por el riesgo no predijeron el empleo por cuenta propia en Blanchflower y Oswald (1998). Cita tomada de una fuente secundaria: falta verificar en el original qué midieron. https://www.edegan.com/pdfs/Blanchflower%20Oswald%20(1998)%20-%20What%20Makes%20An%20Entrepreneur.pdf
- Wright y Jackson (2022) usaron el temperamento del NLSY79 para predecir muchos resultados de vida, sin incluir cuenta propia ni emprendimiento. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9206675/fullTextXML

En las búsquedas hechas hasta ahora no apareció ningún estudio de esta relación. No es una revisión sistemática.

## 3. Datos

NLSY79 Child and Young Adult, archivo público 1979–2020.

| | n |
|---|---|
| Con medida de miedo a extraños | 5.371 |
| Con además empleo informado a los 25+ (muestra analítica) | 3.335 |
| De ellos, cuenta propia alguna vez | 340 |
| De ellos, con empresa constituida | 108 |
| Familias con 2 o más hijos en la muestra | 875 |
| Familias con hermanos discordantes en el resultado | 173 |

Año de nacimiento (percentiles 10, 50 y 90): 1984, 1988, 1993.

## 4. Medidas

**Predictor principal.** Respuesta de la madre a "¿con qué frecuencia llora o se aparta ante extraños?" (1 = casi nunca, 5 = casi siempre; 6 = no aplica, se excluye). Se estandariza dentro de cada banda de edad (0–11 y 12–23 meses) y año de encuesta. Si hay dos mediciones, se promedian.

**Predictor secundario.** Promedio de cuatro ítems: extraños, perros o gatos, médico y separación de la madre.

| | 0–11 meses | 12–23 meses |
|---|---|---|
| "Casi nunca" miedo a extraños | 62,7 % | 40,1 % |
| Alfa de 4 ítems | 0,65 | 0,62 |

**Resultado principal.** Cuenta propia (clase de trabajador = 4) en al menos una ronda a los 25 años o más.

**Resultado secundario.** Cuenta propia con empresa constituida. Antes de registrar hay que comprobar que la marca de constitución corresponda al mismo empleo.

## 5. Hipótesis

- **H1 (confirmatoria):** a mayor miedo a extraños, menor probabilidad de cuenta propia (razón de momios < 1).
- **H2 (secundaria):** la asociación es más fuerte para empresa constituida.
- **Exploratorio:** toma de riesgos en la adolescencia como mediador; diferencias por sexo.

## 6. Análisis

- Regresión logística, errores agrupados por madre.
- Covariables: sexo, grupo racial o étnico, año de nacimiento, orden de nacimiento, peso al nacer, semanas de gestación, educación de la madre y número de rondas adultas observadas. El puntaje AFQT y la cuenta propia de la madre requieren el archivo principal del NLSY79, todavía no descargado; hay que incorporarlos antes de registrar o declararlos fuera del plan.
- Alfa = 0,05 bilateral para H1.
- **Prueba de equivalencia:** si la razón de momios por desviación estándar queda, con su intervalo de 90 %, entre 0,83 y 1,20, se concluirá que no hay una asociación relevante **con la respuesta medida**. No permite concluir lo mismo sobre el rasgo de temperamento (ver sección 7).
- Sensibilidad: ponderación por probabilidad inversa de seguimiento; modelo con efectos fijos de familia; predictor de 4 ítems; cuenta propia en dos o más rondas.

## 7. Potencia (simulación)

500 simulaciones por celda, con el predictor y las familias reales, resultado simulado (cerca de 10 % de casos), agrupación por familia y modelo sin covariables (`scripts/potencia.py`). "Fiabilidad" es la proporción de la respuesta que refleja el rasgo; su valor real se desconoce.

| Fiabilidad | OR verdadera del rasgo | Detecta el efecto | Declara equivalencia |
|---|---|---|---|
| cualquiera | 1,00 | 4 % | 90 % |
| 1,0 | 0,85 | 71 % | 14 % |
| 1,0 | 0,80 | 92 % | 2 % |
| 0,6 | 0,85 | 49 % | 32 % |
| 0,6 | 0,80 | 76 % | 12 % |
| 0,3 | 0,85 | 29 % | 55 % |
| 0,3 | 0,80 | 47 % | 35 % |

Con una medida poco fiable, es frecuente declarar equivalencia aunque el rasgo sí tenga efecto.

## 8. Limitaciones conocidas

- **Estabilidad:** en los 116 niños medidos en ambas bandas de edad, la correlación del ítem de extraños fue −0,07. La submuestra es pequeña y particular, pero sugiere que una sola medición puede captar un estado pasajero más que un rasgo.
- Un solo informante (la madre) y fiabilidad modesta, que atenúa los efectos.
- Seguimiento desigual: quienes tienen datos adultos tenían de bebés algo más de miedo (2,14 frente a 2,03).
- Cuenta propia no equivale a emprendimiento.
- Muestra de Estados Unidos; hijos de mujeres nacidas entre 1957 y 1964.
