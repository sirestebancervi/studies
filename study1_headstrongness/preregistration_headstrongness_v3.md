> **English translation** of `study1_headstrongness/original_es/prerregistro_terquedad.md` (Spanish original, commit `d65f641`, version 3). The Spanish file is the time-stamped record; if the two differ, the Spanish original prevails. Statements such as "not yet registered" describe the situation on the original date.

# Childhood headstrongness and self-employment in adulthood

Preregistration, version 3 (December 15, 2026). Amendment of version 2 (commit 5421dd0, December 13), made before any predictor was crossed with the real outcome: it closes the two points that version 2 left pending (Section 8). Replaces `prerregistro_miedo_extranos.md` as the main plan.

**Data status:** coding, sample and stability of the predictors were reviewed, as well as the outcome totals in the fear, walking and activity subsamples. No predictor was crossed with the outcome. The code was tested with a randomly generated fake outcome.

## 1. Question

Do children described by their mothers as more headstrong (ages 4 to 14) work more often for themselves at age 25 or older? Does this differ between males and females?

## 2. Background

- Rule-breaking at school, at home and during leisure time in adolescence was associated with founding a business later, mainly in males, in a Swedish sample followed for about 37 years (Obschonka et al., 2013). **The full text could not be read** (access denied); these data come from the title, the abstract and press notes, and figures and controls are not verified. https://doi.org/10.1016/j.jvb.2013.06.007
- Levine and Rubinstein (2017; working paper version read in full) use the main NLSY79 sample, that is, the generation of the mothers in our sample, not their children. They measure illicit behavior in 1980 (a 20-question index) and aptitude with the AFQT, and find that both, and above all their combination, predict incorporated self-employment. They control for sex, race, birth year, experience, education of both parents, family income in 1979 and two-parent family. They do not use sampling weights; they weight only by years in each type of employment. They use no measure of childhood behavior or headstrongness. https://nber.org/papers/w19276
- Tran, Yu, Wiklund and Stephan (2026) used these same data for ADHD (diagnosis or consultation). They found no direct effect, but did find interactions with intelligence and sex. In the measurement and control sections that were read they do not use the headstrongness scale. https://doi.org/10.1111/apps.70113

Two searches found no study of childhood headstrongness and self-employment. A systematic review is lacking.

## 3. Data and sample

NLSY79 Child and Young Adult, public file 1979–2020. With a headstrongness score and employment reported at 25+: **6,697 people**.

## 4. Measures

**Predictor.** Headstrong subscale of the Behavior Problems Index, age-adjusted standard score (all children), averaged across all available rounds (median: 5) and standardized. Stability of the raw score between rounds two years apart is r = 0.57.

**Primary outcome.** Self-employment (class of worker = 4) in at least one round at age 25+. Those working in a family business (class 5) count as 0.

**Secondary outcome.** Incorporated self-employment in the same job.

## 5. Hypotheses

- **H1 (confirmatory):** more headstrongness, more self-employment (OR > 1).
- **H2 (confirmatory):** the association is weaker in females (interaction < 1).
- **H3 (secondary):** positive association with incorporated self-employment.
- **Secondary:** fear of strangers in early infancy (more fear, less self-employment).

With two confirmatory hypotheses, the Holm correction is used (global alpha 0.05, two-sided).

## 6. Analysis

As in `scripts/analysis.py`: logistic regression with errors clustered by mother. Covariates: sex, racial or ethnic group, birth year, birth order, gestational weeks, birth weight, mother's education and AFQT score (2006 revision), mother's self-employment between the child's birth and age 14, and number of adult rounds. The mother's data come from the main NLSY79 file 1979–2022 (`scripts/extract_mother.py`). Self-employment is coded 3 up to 1993 and 4 from 1994. In the sample, 1,646 of 6,697 had a mother with some self-employment period; data are missing for that variable in 304 and for AFQT in 260.

Sensitivity: by sex; self-employment in 2+ rounds; weighting by probability of follow-up; between-sibling comparison (linear).

Equivalence: 90% interval entirely between OR 0.83 and 1.20 = no relevant association with the maternal score.

## 7. Power

200 simulations per cell, assumed reliability 0.6, no covariates (`scripts/power.py`).

| True OR of the trait | Detects the effect |
|---|---|
| 1.15 | 62% |
| 1.20 | 84% |

Power for H2 was not computed and will be considerably lower.

## 8. Items pending in version 2, now resolved

- **Background.** Levine and Rubinstein were read in full (Section 2). Obschonka et al. could not be read in full; only what its abstract and the press say is cited, with a warning.
- **Sampling weights.** No analysis uses NLSY sampling weights. The primary analysis is unweighted. Reason: the question concerns the association and not prevalence in the population; the NLSY79 oversampling was by race and ethnic origin and those variables enter as covariates; and the main antecedent does not use weights either. Weighting by probability of follow-up (Section 6) remains as a sensitivity analysis.

## 9. Limitations

Only the mother reports, and she may also influence whether the child becomes an entrepreneur. Family income and presence of two parents are not controlled, although Levine and Rubinstein do; the mother's education and AFQT cover them only in part. Self-employment is not the same as entrepreneurship. U.S. sample.
