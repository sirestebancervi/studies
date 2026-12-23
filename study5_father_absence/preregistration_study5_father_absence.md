# Study 5 preregistration: Father absence in childhood and self-employment in adulthood

Version 1, December 23, 2026. Time-stamped by Git commit and SHA-256 hash, as in the previous studies. The real outcome has **not** been crossed with any father-absence variable. Only coding and coverage were checked (Section 7), without reading the outcome.

## 1. Question and motivation

Psychoanalytic accounts of the entrepreneur (Kets de Vries and colleagues) propose that entrepreneurs often grew up with an absent or difficult father. This study tests the **behavioral proxy** of that idea that the data allow: whether children who did not have a father or father-figure present in their lives are more likely to be self-employed as adults. It does not test the intrapsychic mechanisms the theory describes (identification, conflict, compensation), which are not measured.

## 2. Background (search results only, **not read in full; to verify before citing**)

One search found no longitudinal study that follows children from father absence or parental loss to adult self-employment. What it found: a conceptual paper in the Kets de Vries line (International Journal of Applied Psychoanalytic Studies, 2005) that develops the "fatherlessness" idea and states that fatherlessness alone is neither necessary nor sufficient for entrepreneurship; a 2007 cross-sectional comparison of start-up owners with a comparison group framed in psychoanalytic terms; and a German study of 461 people (Chlosta & Patzelt, *Small Business Economics*, 2010) finding that parental self-employment raises the likelihood of self-employment. The search is one query and does not exclude that tests exist. A 2022 article notes that attachment theory has rarely been studied in relation to entrepreneurship.

**Prior look at related variables.** Father-related HOME items were among the 614 predictors of the exploratory search in Study 1 (single standardized items, half-sample discovery and confirmation). The per-item results are in `results/all_real.csv`; **they were not inspected for this plan**. The composite measure below was not tested there.

## 3. Data and sample

NLSY79 Child and Young Adult (public 1979–2020) linked to the main file. Children with employment data at 25+ (6,763) and at least 2 father-status assessments at ages 0–14 (**6,479**, coverage check).

## 4. Measures

**Exposure (fixed now).** From the HOME inventory answered by the mother at each survey year with the child aged 0–14, a year is coded *father absent* if the child **never sees a father(-figure)** (HOME parts C–D, 6–14 years) or has **no father, step-father or father-figure** (HOME parts A–D); *father present* if the child sees one. The exposure is the **share of the child's assessments coded absent**, requiring at least 2 assessments, scaled per +25 percentage points. In the coverage check, 22% of children were absent in at least one assessment, 8% in at least half, and 2% in all. "Father" includes biological fathers, step-fathers and father-figures; the measure says nothing about the quality of the relationship.

**Outcomes.** Self-employment (class of worker = 4; a family business counts as 0) at 25 or older: **any self-employment** (H1; about 895 cases) and **incorporated self-employment** (H2; about 240 cases).

**Covariates.** Sex, racial or ethnic group, birth year, birth order, mother's education and AFQT, mother's self-employment between the child's birth and age 14, number of adult rounds, and the **family income position** at ages 0–14 of Study 4 (mean within-year percentile; missing indicator when fewer than 5 income years), because father absence goes with lower family income.

## 5. Hypotheses and analysis

- **H1 (confirmatory):** father absence is associated with any self-employment (two-sided; the psychoanalytic prediction is positive).
- **H2 (confirmatory):** father absence is associated with incorporated self-employment (two-sided; positive predicted).

Logistic regression with errors clustered by mother (`scripts/father_analysis.py`, to be committed before the real run). Holm correction, global alpha .05. Because incorporated self-employment has few cases, a non-significant H2 is reported as *not detected* with its confidence interval, never as *no effect*.

**Sensitivity (reported whatever the result):** without the income covariate; at least 3 assessments; mothers never self-employed during the child's years 0–14; inverse probability weighting for adult follow-up; between-sibling linear model. No other exposure definition (for example, father seen daily, or age windows) will be examined as part of this study.

## 6. Power (rough, closed form)

About 895 and 240 cases among 6,479 children give a standard error of the log odds ratio per SD of roughly 0.036 for H1 and 0.067 for H2, so a true OR of 1.10 per SD is detected with about 75% power for H1, and an OR of 1.15 with about 50% power for H2. The adjustment for family income and clustering reduces power somewhat.

## 7. Coverage check already done (coding only)

6,693 of 6,763 children have at least one father-status assessment at ages 0–14 (6,479 have two or more; most have 4–6). The outcome was not read.

## 8. Limitations

- Mother-reported presence of a father or father-figure; it does not measure the father's death, conflict or the child's inner experience. This is a test of a behavioral proxy, not of the psychoanalytic theory.
- Father absence is strongly related to income, mother's education and neighborhood; the covariates do not remove this confounding. The between-sibling check has little variation.
- Same cohort as Studies 1, 3 and 4; not an independent sample. Only H1 and H2 are confirmatory.
- Self-employment is not entrepreneurship. U.S. sample.
