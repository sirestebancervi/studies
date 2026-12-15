> **English translation** of `study1_headstrongness/original_es/prerregistro_busqueda.md` (Spanish original, commit `5421dd0`). The Spanish file is the time-stamped record; if the two differ, the Spanish original prevails. Statements such as "not yet registered" describe the situation on the original date.

# Automated search for childhood predictors of self-employment

Preregistration draft (December 14, 2026). Not yet registered. **Exploratory** study; registered together with `prerregistro_terquedad.md`.

## Order of execution

1. Confirmatory analysis of headstrongness, with the full sample.
2. Search, discovery step (once only).
3. Search, confirmation step (once only).

Headstrongness is also part of the search; its result there does not count as independent evidence.

## Rules (implemented in `scripts/search.py`)

**What is included.** Questions from the NLSY79 child file, rounds from 1986, answered between ages 0 and 14, from these families: temperament, motor and social development, behavior problems, home, home observation, child self-report, school, health, child background and self-concept. From the cognitive tests, scores only.

**What is excluded.** Anything mentioning business or self-employment, dates, identifiers, survey control variables, percentiles and sex-specific scores. The exact list is in the `EXCLUIR` expression in the code.

**Coding.** Each answer is standardized by question and age in years, and averaged per child. Negative answers are missing data; in temperament only 1 to 5 are valid.

**Filter.** At least 3,000 people with employment at 25+, and fewer than 95% with the same value. **This yields 614 predictors** (6,763 people).

**Split.** By family, with a hash of the mother and a fixed seed. Siblings fall in the same half.

**Discovery.** One logistic regression per predictor, with the covariates of the headstrongness study. The 10 with the lowest p are chosen, discarding those correlated 0.7 or more with one already chosen.

**Confirmation.** The 10 are tested in the other half, with Holm correction (alpha 0.05, two-sided). A predictor replicates if it passes the correction and keeps its sign.

**Reporting.** All predictors tested are published (`results/all_real.csv`), whether they replicate or not.

## Method trials (fake outcome)

| Trial | With p < 0.05 | With q < 0.10 | Replicate |
|---|---|---|---|
| Random outcome | 37 of 613 | 0 | 0 of 10 |
| Hidden effect in headstrongness (OR near 1.65) | 113 of 614 | 72 | 7 of 10 |

In the second trial headstrongness ranked first. The planted effect is large: it does not show that the search finds small effects.

## Limitations

- With half of the sample, only medium or large effects are detected.
- Categorical answers are treated as ordered. Before interpreting the sign of any finding, the coding must be checked: in several behavior items the higher number means less of a problem.
- The covariates do not eliminate all family or economic confounding.
