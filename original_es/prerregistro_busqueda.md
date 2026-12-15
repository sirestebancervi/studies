# Búsqueda automatizada de predictores infantiles del trabajo por cuenta propia

Borrador de prerregistro (14 de diciembre de 2026). Todavía no registrado. Estudio **exploratorio**; se registra junto con `prerregistro_terquedad.md`.

## Orden de ejecución

1. Análisis confirmatorio de terquedad, con toda la muestra.
2. Búsqueda, paso de descubrimiento (una sola vez).
3. Búsqueda, paso de confirmación (una sola vez).

La terquedad también forma parte de la búsqueda; su resultado ahí no cuenta como evidencia independiente.

## Reglas (implementadas en `scripts/busqueda.py`)

**Qué entra.** Preguntas del archivo infantil del NLSY79, rondas desde 1986, respondidas entre los 0 y 14 años, de estas familias: temperamento, desarrollo motor y social, problemas de conducta, hogar, observación del hogar, autoinforme del niño, escuela, salud, antecedentes del niño y autoconcepto. De las pruebas cognitivas, solo los puntajes.

**Qué queda fuera.** Todo lo que mencione negocios o trabajo por cuenta propia, fechas, identificadores, variables de control de la encuesta, percentiles y puntajes por sexo. La lista exacta está en la expresión `EXCLUIR` del código.

**Codificación.** Cada respuesta se estandariza por pregunta y edad en años, y se promedia por niño. Las respuestas negativas son datos faltantes; en temperamento solo valen 1 a 5.

**Filtro.** Al menos 3.000 personas con empleo a los 25+, y menos del 95 % con el mismo valor. **Resultan 614 predictores** (6.763 personas).

**División.** Por familia, con un hash de la madre y semilla fija. Los hermanos quedan en la misma mitad.

**Descubrimiento.** Una regresión logística por predictor, con las covariables del estudio de terquedad. Se eligen los 10 de menor p, descartando los que correlacionan 0,7 o más con uno ya elegido.

**Confirmación.** Los 10 se prueban en la otra mitad, con corrección de Holm (alfa 0,05 bilateral). Replica el que pasa la corrección y mantiene el signo.

**Informe.** Se publican todos los predictores probados (`resultados/todos_real.csv`), repliquen o no.

## Ensayos del método (resultado inventado)

| Ensayo | Con p < 0,05 | Con q < 0,10 | Replican |
|---|---|---|---|
| Resultado al azar | 37 de 613 | 0 | 0 de 10 |
| Efecto escondido en terquedad (OR cercana a 1,65) | 113 de 614 | 72 | 7 de 10 |

En el segundo ensayo la terquedad quedó primera. El efecto sembrado es grande: no dice que la búsqueda encuentre efectos pequeños.

## Limitaciones

- Con media muestra solo se detectan efectos medianos o grandes.
- Las respuestas categóricas se tratan como ordenadas. Antes de interpretar el signo de cualquier hallazgo hay que mirar la codificación: en varios ítems de conducta el número más alto significa menos problema.
- Las covariables no eliminan toda la confusión familiar o económica.
