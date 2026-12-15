> **English translation** of `study1_headstrongness/original_es/prerregistro_miedo_extranos.md` (Spanish original, commit `5421dd0`). This plan was **superseded** by the headstrongness plan before any predictor was crossed with the real outcome; it is kept for transparency. The Spanish file is the time-stamped record.

# Fear of strangers in early infancy and self-employment in adulthood

Preregistration draft, version 1 (December 13, 2026). Not registered.

**Data status:** coding, predictor distribution and sample size were reviewed. The predictor was not crossed with any labor outcome.

## 1. Question

Do infants who show less fear of the unfamiliar work more often for themselves at age 25 or older?

## 2. Background

- Behavioral inhibition at 14 months predicted more reserved adults at age 26, but not education or professional attainment (Tang et al., 2020, PNAS, n = 165). https://www.pnas.org/doi/10.1073/pnas.1917376117
- In adults, risk tolerance is associated with self-employment (Caliendo, Fossen and Kritikos). https://docs.iza.org/dp5566.pdf
- Childhood measures of risk preference did not predict self-employment in Blanchflower and Oswald (1998). Citation taken from a secondary source: what they measured must still be verified in the original. https://www.edegan.com/pdfs/Blanchflower%20Oswald%20(1998)%20-%20What%20Makes%20An%20Entrepreneur.pdf
- Wright and Jackson (2022) used NLSY79 temperament to predict many life outcomes, without including self-employment or entrepreneurship. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9206675/fullTextXML

No study of this relationship appeared in the searches done so far. This is not a systematic review.

## 3. Data

NLSY79 Child and Young Adult, public file 1979–2020.

| | n |
|---|---|
| With a fear-of-strangers measure | 5,371 |
| Also with employment reported at 25+ (analytic sample) | 3,335 |
| Of these, ever self-employed | 340 |
| Of these, incorporated | 108 |
| Families with 2 or more children in the sample | 875 |
| Families with outcome-discordant siblings | 173 |

Birth year (10th, 50th and 90th percentiles): 1984, 1988, 1993.

## 4. Measures

**Main predictor.** Mother's answer to "how often does the child cry or pull away from strangers?" (1 = almost never, 5 = almost always; 6 = not applicable, excluded). Standardized within each age band (0–11 and 12–23 months) and survey year. If there are two measurements, they are averaged.

**Secondary predictor.** Average of four items: strangers, dogs or cats, doctor and separation from the mother.

| | 0–11 months | 12–23 months |
|---|---|---|
| "Almost never" afraid of strangers | 62.7% | 40.1% |
| Alpha of 4 items | 0.65 | 0.62 |

**Primary outcome.** Self-employment (class of worker = 4) in at least one round at age 25+.

**Secondary outcome.** Incorporated self-employment. Before registering, it must be checked that the incorporation flag corresponds to the same job.

## 5. Hypotheses

- **H1 (confirmatory):** the more fear of strangers, the lower the probability of self-employment (odds ratio < 1).
- **H2 (secondary):** the association is stronger for incorporated self-employment.
- **Exploratory:** risk-taking in adolescence as a mediator; differences by sex.

## 6. Analysis

- Logistic regression, errors clustered by mother.
- Covariates: sex, racial or ethnic group, birth year, birth order, birth weight, gestational weeks, mother's education and number of adult rounds observed. The AFQT score and the mother's self-employment require the NLSY79 main file, not yet downloaded; they must be incorporated before registering or declared outside the plan.
- Alpha = 0.05 two-sided for H1.
- **Equivalence test:** if the odds ratio per standard deviation falls, with its 90% interval, between 0.83 and 1.20, we will conclude there is no relevant association **with the measured response**. This does not allow the same conclusion about the temperament trait (see Section 7).
- Sensitivity: inverse probability of follow-up weighting; family fixed-effects model; 4-item predictor; self-employment in two or more rounds.

## 7. Power (simulation)

500 simulations per cell, with the real predictor and families, simulated outcome (about 10% cases), family clustering and a model without covariates (`scripts/power.py`). "Reliability" is the proportion of the response that reflects the trait; its real value is unknown.

| Reliability | True OR of the trait | Detects the effect | Declares equivalence |
|---|---|---|---|
| any | 1.00 | 4% | 90% |
| 1.0 | 0.85 | 71% | 14% |
| 1.0 | 0.80 | 92% | 2% |
| 0.6 | 0.85 | 49% | 32% |
| 0.6 | 0.80 | 76% | 12% |
| 0.3 | 0.85 | 29% | 55% |
| 0.3 | 0.80 | 47% | 35% |

With a poorly reliable measure, equivalence is often declared even though the trait does have an effect.

## 8. Known limitations

- **Stability:** in the 116 children measured in both age bands, the correlation of the strangers item was −0.07. The subsample is small and particular, but it suggests that a single measurement may capture a passing state rather than a trait.
- A single informant (the mother) and modest reliability, which attenuates effects.
- Uneven follow-up: those with adult data had somewhat more fear as infants (2.14 versus 2.03).
- Self-employment is not the same as entrepreneurship.
- U.S. sample; children of women born between 1957 and 1964.
