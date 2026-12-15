# Family Income Position in Childhood and Incorporated Self-Employment in Adulthood: A Preregistered Second Look Using the NLSY79 Child and Young Adult Data

**Author:** Esteban Leonardo Cervi, independent researcher (https://www.estebancervi.com)
**Version date:** December 15, 2026
**Time-stamped plan and code:** https://github.com/sirestebancervi/studies (plan commit `1e0b065`; analysis script commit `f1a2dc4`)

## Abstract

**Objective.** To test whether a higher family income position in childhood is associated with incorporated self-employment in adulthood, as a second look at the question of Study 3 (family poverty) with a continuous measure of the family's economic position.

**Method.** Longitudinal study of 6,209 children of NLSY79 women with at least 5 observed years of family income at ages 0–14 and employment reported at 25 or older. Exposure: mean within-year percentile of equivalized family income (income divided by the square root of family size), per +25 percentile points. Outcome: incorporated self-employment (242 cases). One confirmatory test (two-sided, alpha .05), preregistered; unincorporated self-employment as a secondary outcome.

**Results.** A higher family income position was associated with higher odds of incorporated self-employment (OR = 1.27 per +25 percentile points; 95% CI 1.06–1.52; p = .008): the confirmatory hypothesis was supported. The estimate was stable across sensitivity analyses (OR 1.27–1.36), and no association with unincorporated self-employment was found (OR = 0.95; 95% CI 0.83–1.09). In a between-sibling model, the association did not appear (−1.7 percentage points; 95% CI −5.1 to +1.8).

**Conclusion.** Children from families with a higher income position were more likely to become incorporated self-employed. The association most likely reflects characteristics that differ between families, such as parental education, wealth or networks, and does not show that income itself causes the outcome. This study is not independent of Study 3: it uses the same sample and a closely related exposure.

**Keywords:** family income, childhood, incorporated self-employment, entrepreneurship, longitudinal study, preregistration, NLSY79.

## 1. Introduction

Study 3 found that family poverty at ages 0–14 was associated, without reaching the preregistered threshold, with lower odds of incorporated self-employment (OR = 0.91 per +25 percentage points of years in poverty; p = .145), which corresponds to roughly 10% higher odds for the same difference in the other direction. Poverty status is a coarse measure that separates poor from not poor and cannot distinguish a middle-class family from a rich one. This study replaces it with the family's income position and tests the direction suggested by the prior literature and by the Study 3 trend: more family resources, more incorporated self-employment. Levine and Rubinstein (2017) show that incorporated and unincorporated self-employment differ in who enters them and argue that the incorporated are the better proxy for entrepreneurs.

**Dependence on Study 3.** This study was proposed after seeing the Study 3 result in the same people, and the two exposures are strongly correlated (r = −0.80). It is therefore a refinement and not an independent replication. For this reason the test is two-sided although the direction was expected.

## 2. Method

### 2.1 Preregistration

The plan (`study4_family_income/preregistration_study4_family_income.md`) was time-stamped on GitHub on December 15, 2026, before the real outcome was crossed with any income variable. OSF and Zenodo were not available (account verification failed); Git commits and SHA-256 hashes serve as the record. The analysis script was committed before the single real run, and it was tested only on a randomly generated fake outcome.

### 2.2 Data and sample

NLSY79 Child and Young Adult public file (1979–2020), linked to the NLSY79 main file (1979–2022) for the mother's family income and background. The sample comprises children with employment information at 25 or older (6,763) and at least 5 observed income years at ages 0–14: **6,209**, the same people as in Study 3.

### 2.3 Measures

**Exposure.** For each reference year, equivalized family income = total net family income (key variable, truncated by the survey) divided by the square root of family size, for respondents with valid income and family size of at least 1. Each family's percentile rank among all respondents of the same reference year was computed, which makes inflation adjustment unnecessary and makes the measure robust to top-coding. The exposure is the mean percentile over the observed years with the child aged 0–14, at least 5 required. Reference years: 1978–1993, 1995, 1997, 1999, 2001 and 2003, as in Study 3. Mean exposure: 38th percentile (SD 22.6; range 1–98). The coefficient is expressed per +25 percentile points.

**Outcomes.** Self-employment (class of worker = 4; family business counted as 0) at 25 or older: **incorporated** (primary; 242 cases) and **unincorporated** (secondary; 618 cases; ever self-employed and never incorporated).

**Covariates.** Sex, racial or ethnic group, birth year, birth order, mother's education and AFQT score, mother's self-employment between the child's birth and age 14, and number of adult rounds.

### 2.4 Analysis

Logistic regression with robust standard errors clustered by mother. **H1 (the only confirmatory test):** higher average family income position at ages 0–14 is associated with higher odds of incorporated self-employment (two-sided, alpha .05; no multiplicity correction because there is a single confirmatory test). Sensitivity analyses, reported whatever the result: without mother's education and AFQT (they may absorb part of the effect), at least 8 observed years, mothers never self-employed during the child's years 0–14, inverse probability weighting for adult follow-up, and a between-sibling linear probability model with mother fixed effects.

## 3. Results

**Table 1.** Family income position (per +25 percentile points) and self-employment at 25+; n = 6,209.

| Analysis | Outcome | n | Cases | OR (95% CI) | p |
|---|---|---|---|---|---|
| **H1 (confirmatory)** | Incorporated | 6,209 | 242 | **1.27 (1.06–1.52)** | .008 |
| Secondary | Unincorporated | 6,209 | 618 | 0.95 (0.83–1.09) | .472 |
| Without mother's education and AFQT | Incorporated | 6,209 | 242 | 1.36 (1.15–1.60) | < .001 |
| | Unincorporated | 6,209 | 618 | 0.97 (0.86–1.10) | .655 |
| ≥ 8 observed years | Incorporated | 4,897 | 202 | 1.33 (1.08–1.64) | .007 |
| | Unincorporated | 4,897 | 513 | 0.90 (0.77–1.04) | .155 |
| Mother never self-employed 0–14 | Incorporated | 4,404 | 160 | 1.31 (1.04–1.65) | .023 |
| | Unincorporated | 4,404 | 416 | 0.88 (0.75–1.02) | .093 |
| IPW for adult follow-up | Incorporated | 6,209 | 242 | 1.27 (1.07–1.52) | .008 |
| | Unincorporated | 6,209 | 618 | 0.95 (0.84–1.09) | .495 |

**H1 is supported.** Each +25 percentile points of average family income position were associated with 27% higher odds of incorporated self-employment. The estimate was stable across all sensitivity analyses (OR 1.27–1.36), and did not change when the mother's own self-employment during the child's years was excluded. There was no association with unincorporated self-employment (OR 0.88–0.97 across analyses; the intervals include 1 in all of them).

**Between siblings** (n = 5,152; linear difference per +25 percentile points): −0.0165 for incorporated (95% CI −0.0509 to +0.0178) and +0.0123 for unincorporated (95% CI −0.0422 to +0.0669). Within families the association disappeared, and the intervals are wide.

## 4. Discussion

A higher family income position in childhood was associated with a higher probability of incorporated self-employment in adulthood, and not with unincorporated self-employment. This fits the pattern from Study 3 (poverty in the opposite direction) and the prior expectation that family resources favor incorporated self-employment, which Levine and Rubinstein (2017) identify as the entrepreneurial form.

**What this does not show.** The result is **not evidence that income causes incorporated self-employment.** Income position is correlated with parental education, wealth, occupation, race, neighborhood and networks, and the covariates adjust for only part of it. Removing mother's education and AFQT from the model strengthened the estimate (OR 1.36), which is what one would expect if these family characteristics account for part of the association. The between-sibling model, which controls for what siblings share, shows no association; because siblings have similar income positions the within-family variation is small and the interval is wide (−5.1 to +1.8 percentage points), so this check neither confirms nor excludes a within-family effect, but it gives no support to a causal reading.

**What the status of the result is.** The confirmatory test was preregistered with a single hypothesis and passed (p = .008), but this study is a second look at the same question on the same sample after Study 3. The result should be read as a refinement of Study 3 and not as independent confirmation, and it should be replicated in another cohort. The incorporated outcome has only 242 cases, so the estimate is imprecise (95% CI 1.06–1.52).

### Limitations

- Same sample as Studies 1 and 3, and an exposure strongly correlated with Study 3's (r = −0.80); not independent evidence.
- Observational data: strong confounding by family characteristics; no causal claim.
- Income position is observed only in the reference years listed and only for the NLSY79 mothers' households; the survey truncates high incomes.
- Self-employment is not entrepreneurship; incorporated cases are few. U.S. sample, no sampling weights.

## 5. Deviations from the plan

None identified. The unincorporated outcome was defined at the person level (ever self-employed and never incorporated), as stated in the plan.

## 6. Declarations

**Use of artificial intelligence.** The design of the analysis, the code, its execution and the drafting of this manuscript were carried out with an artificial intelligence assistant (Claude, by Anthropic). The author directed the AI assistant and the development of the research: he set the goal, chose among the alternatives the assistant proposed at each stage, and approved the plan before any real outcome data were analyzed. The author signs as responsible for all content.

**Data and code.** The data are public (NLS, Bureau of Labor Statistics) and are not redistributed. Code, plans and results are in the repository indicated above.

**Conflicts of interest.** The author declares no conflicts of interest.

**Funding.** The author received no specific funding for this work.

## References

- Levine, R., & Rubinstein, Y. (2017). Smart and illicit: Who becomes an entrepreneur and do they earn more? *Quarterly Journal of Economics*. NBER Working Paper 19276. https://www.nber.org/papers/w19276
- Study 3 of this repository: `study3_childhood_poverty/manuscript_en.md`.
