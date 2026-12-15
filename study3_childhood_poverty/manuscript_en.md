# Family Poverty in Childhood and Incorporated versus Unincorporated Self-Employment in Adulthood: A Preregistered Study Using the NLSY79 Child and Young Adult Data

**Author:** Esteban Leonardo Cervi, independent researcher (https://www.estebancervi.com)
**Version date:** December 15, 2026
**Time-stamped plan and code:** https://github.com/sirestebancervi/studies (plan commit `b4466e9`; analysis script commit `2d5bc58`; real results commit `95af8c1`)

## Abstract

**Objective.** To test whether growing up in a family below the poverty line is associated with incorporated or unincorporated self-employment in adulthood.

**Method.** Longitudinal study of 6,209 children of NLSY79 women with at least 5 observed years of family poverty status at ages 0–14 and employment reported at 25 or older. Exposure: share of observed years the family was below the federal poverty line (per +25 percentage points). Outcomes: incorporated self-employment (242 cases) and unincorporated self-employment (618 cases). Preregistered logistic regressions with mother-clustered standard errors and Holm correction for two hypotheses.

**Results.** Neither hypothesis was confirmed. Poverty exposure was associated with lower odds of incorporated self-employment (OR = 0.91; 95% CI 0.80–1.03; p = .145) and higher odds of unincorporated self-employment (OR = 1.08; 95% CI 0.99–1.17; p = .070); the Holm threshold for the smaller p was .025. The pattern is consistent with self-employment as a response to necessity, but it is a tendency and not a confirmed result. Sensitivity analyses gave similar estimates.

**Conclusion.** In this sample, family poverty in childhood is at most weakly related to the type of self-employment in adulthood. The hypothesis that childhood scarcity pushes people toward entrepreneurship, in the sense of incorporated self-employment, is not supported; the direction points the other way.

**Keywords:** childhood poverty, self-employment, entrepreneurship, incorporation, longitudinal study, preregistration, NLSY79.

## 1. Introduction

Does childhood scarcity push people toward entrepreneurship? Two opposite arguments exist. Scarcity could teach self-reliance and tolerance of uncertainty, favoring entrepreneurial choices. Alternatively, family resources provide capital, networks and education, which favor entrepreneurship, particularly the incorporated kind, while poverty may push people into self-employment out of necessity. Levine and Rubinstein (2017) show that incorporated and unincorporated self-employment differ in who enters them and in what they do; they argue that the incorporated are the better proxy for entrepreneurs. A search of the literature found related work on family financial resources and self-employment (see References, items marked "to verify"), but no study that puts childhood family poverty and incorporated versus unincorporated self-employment in the same model was identified.

This study tests two two-sided hypotheses, one for each type of self-employment.

## 2. Method

### 2.1 Preregistration

The plan (`study3_childhood_poverty/preregistration_study3_childhood_poverty.md`) was time-stamped on GitHub on December 15, 2026, before the real outcome was crossed with any poverty variable. OSF and Zenodo were not available (account verification failed), so Git commits and SHA-256 hashes sent by email serve as the record. The analysis script was committed before the single real run. Only coding and coverage were checked beforehand, with a randomly generated fake outcome.

### 2.2 Data and sample

NLSY79 Child and Young Adult public file (1979–2020), linked to the NLSY79 main file (1979–2022) for the mother's family poverty status and background. The sample comprises children with employment information at age 25 or older (6,763) and at least 5 observed years of family poverty status at ages 0–14: **6,209**. This is the same cohort as Study 1 (headstrongness); it is a different question and not an independent sample.

### 2.3 Measures

**Exposure.** Share of observed years, with the child aged 0–14, in which the family was below the federal poverty line (NLSY79 variables *Family poverty status in [year]*; 1 = below, 0 = not below; negative codes are missing). Reference years available: 1978–1993 annually and 1995, 1997, 1999, 2001 and 2003. At least 5 observed years were required. The mean share was 0.30; 60% of the children were in poverty in at least one observed year and 7% in every observed year. The coefficient is expressed per +25 percentage points. The measure is the family's income position, not the child's perception of scarcity.

**Outcomes.** Self-employment (class of worker = 4; a family business counts as 0) in at least one round at age 25 or older: **incorporated** (242 cases) and **unincorporated**, defined at the person level as ever self-employed and never incorporated (618 cases). The plan did not specify the handling of people with both types; this is the operationalization used in the code.

**Covariates.** Sex, racial or ethnic group, birth year, birth order, mother's education and AFQT score, mother's self-employment between the child's birth and age 14, and number of adult rounds. Missing values were set to the mean plus a missingness indicator.

### 2.4 Analysis

Logistic regression with robust standard errors clustered by mother. Hypotheses, two-sided:

- **H1:** poverty exposure is associated with incorporated self-employment.
- **H2:** poverty exposure is associated with unincorporated self-employment.

Holm correction (global alpha .05). **Interpretation rule fixed in advance:** because H1 has limited power (about 250 cases), a non-significant H1 is reported as *not detected*, never as *no effect*, with its confidence interval. Incorporated and unincorporated self-employment were not merged to gain cases.

Sensitivity (reported whatever the result): at least 8 observed years; mothers never self-employed during the child's years 0–14; inverse probability weighting for adult follow-up; a between-sibling linear probability model with mother fixed effects. Exploratory (declared as such): exposure in ages 0–5 versus 6–14, requiring at least 2 observed years in the window (the minimum was not specified in the plan).

## 3. Results

**Table 1.** Poverty exposure (per +25 percentage points of years in poverty) and self-employment at 25+; n = 6,209.

| Analysis | Cases | OR | 95% CI | p |
|---|---|---|---|---|
| **H1** incorporated | 242 | 0.91 | 0.80–1.03 | .145 |
| **H2** unincorporated | 618 | 1.08 | 0.99–1.17 | .070 |

With Holm correction, the smaller p (.070) did not meet the .025 threshold: **neither hypothesis is confirmed.** For +25 percentage points *less* poverty, the odds of incorporated self-employment are about 10% higher (OR 1.10; 95% CI 0.97–1.25).

**Table 2.** Sensitivity and exploratory analyses.

| Analysis | Outcome | n | Cases | OR (95% CI) | p |
|---|---|---|---|---|---|
| ≥ 8 observed years | Incorporated | 4,897 | 202 | 0.90 (0.78–1.04) | .149 |
| | Unincorporated | 4,897 | 513 | 1.11 (1.02–1.22) | .022 |
| Mother never self-employed 0–14 | Incorporated | 4,404 | 160 | 0.92 (0.80–1.08) | .309 |
| | Unincorporated | 4,404 | 416 | 1.11 (1.01–1.21) | .027 |
| IPW for follow-up | Incorporated | 6,209 | 242 | 0.92 (0.81–1.04) | .179 |
| | Unincorporated | 6,209 | 618 | 1.07 (0.99–1.16) | .102 |
| Exposure at ages 0–5 | Incorporated | 6,083 | 237 | 0.96 (0.86–1.07) | .411 |
| | Unincorporated | 6,083 | 602 | 1.04 (0.97–1.12) | .287 |
| Exposure at ages 6–14 | Incorporated | 6,101 | 239 | 0.92 (0.81–1.04) | .164 |
| | Unincorporated | 6,101 | 611 | 1.07 (1.00–1.15) | .062 |

Between siblings (n = 5,152), the linear difference per +25 percentage points was +0.0071 for incorporated (95% CI −0.0091 to +0.0234) and +0.0250 for unincorporated (95% CI −0.0036 to +0.0536). The two sensitivity analyses in which unincorporated self-employment reaches p < .05 have no multiplicity correction and were examined because the main result was close; they are not treated as findings.

## 4. Discussion

Poverty exposure in childhood was not confirmed as a predictor of either type of self-employment. The estimates lean in a consistent direction: more poverty, somewhat lower odds of incorporated self-employment and somewhat higher odds of unincorporated self-employment. This is the pattern one would expect if unincorporated self-employment is partly a response to necessity and incorporated self-employment is helped by family resources. It is only a tendency here, and the confidence intervals include the null.

The hypothesis that motivated the study, that childhood scarcity pushes toward entrepreneurship, is not supported when entrepreneurship is read as incorporated self-employment: the estimate goes the other way. The incorporated outcome has only 242 cases, so a small effect cannot be excluded and the result is reported as *not detected*. The unincorporated outcome has more cases (618) and its interval (0.99–1.17) excludes large effects in either direction.

### Limitations

- Same cohort as Study 1; analyzing several questions on one dataset raises the chance of a lucky finding. Only H1 and H2 are confirmatory.
- Measured poverty, not perceived scarcity; poverty status is not observed in even years after 1994, and exposure after 2003 is not used.
- Family income correlates with parental education, race, neighborhood and parental business ownership; the covariates do not remove this confounding, and the sibling design removes much of the variation in exposure.
- Self-employment is not entrepreneurship. U.S. sample, no sampling weights.

## 5. Deviations from the plan

1. The person-level definition of unincorporated self-employment (ever self-employed and never incorporated) was not specified in the plan.
2. The minimum of 2 observed years for the exploratory windows was not specified in the plan.
3. A first run of the analysis script on the fake outcome failed in the follow-up weighting step because of perfect separation in the selection model; the number of adult rounds was set to zero for that step, as in Study 1. The fix was made before the real run.

## 6. Declarations

**Use of artificial intelligence.** The design of the analysis, the code, its execution and the drafting of this manuscript were carried out with an artificial intelligence assistant (Claude, by Anthropic). The author directed the AI assistant and the development of the research: he set the goal, chose among the alternatives the assistant proposed at each stage, and approved the plan before any real outcome data were analyzed. The author signs as responsible for all content.

**Data and code.** The data are public (NLS, Bureau of Labor Statistics) and are not redistributed. Code, plans and results are in the repository indicated above.

**Conflicts of interest.** The author declares no conflicts of interest.

**Funding.** The author received no specific funding for this work.

## References

- Levine, R., & Rubinstein, Y. (2017). Smart and illicit: Who becomes an entrepreneur and do they earn more? *Quarterly Journal of Economics*. NBER Working Paper 19276. https://www.nber.org/papers/w19276
- *To verify before submission* (found by search, not read): NBER Working Paper 5622 (National Longitudinal Surveys; separates family financial resources from family human capital in the move to self-employment); Sarada and Tocoian, parent–child links in the PSID; a Small Business Administration report on NLSY97 family income and net worth and self-employment.
