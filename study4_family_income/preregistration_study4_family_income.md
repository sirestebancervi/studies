# Study 4 preregistration: Family income position in childhood and incorporated self-employment in adulthood

Version 1, December 15, 2026. Time-stamped by Git commit and SHA-256 hash, as in the previous studies. The real outcome has **not** been crossed with any income variable. Only coding and coverage were checked (Section 6), with a random fake outcome.

## 0. How this study depends on Study 3 (read first)

This study was proposed **after** seeing the Study 3 result on the same people. In Study 3, family poverty (share of years below the poverty line at ages 0–14) was associated with incorporated self-employment with OR 0.91 per +25 percentage points (95% CI 0.80–1.03; p = .145), i.e., about OR 1.10 for the same difference in the other direction. This study replaces the binary poverty measure with a continuous income position. The two exposures are strongly correlated (r = −0.80 in the coverage check), so **this is not independent evidence**: it is a second look at the same question with a more informative measure, on the same sample. The hypothesis direction also comes from the literature (more family resources, more incorporated self-employment) and from the Study 3 trend. For these reasons the test is **two-sided** and the result will be presented as a refinement, not as a replication.

## 1. Question

Do children from families with a higher income position become self-employed through an incorporated business more often as adults?

## 2. Hypothesis

**H1 (the only confirmatory test):** higher average family income position at ages 0–14 is associated with higher odds of incorporated self-employment at 25+ (two-sided, alpha .05; expected sign: positive). No multiplicity correction because there is a single confirmatory test.

**Secondary (reported, not confirmatory):** the same exposure and unincorporated self-employment.

## 3. Data and measures

NLSY79 Child and Young Adult, linked to the NLSY79 main file for the mother's family. Same sample as Study 3: children with adult employment data at 25+ and at least 5 observed income years between ages 0 and 14 (6,209).

**Exposure (fixed now).** For each reference year, equivalized family income = total net family income (KEY, truncated) divided by the square root of family size, for respondents with valid income and family size of at least 1. Each family's **percentile rank** among all respondents in the same reference year is computed (so no inflation adjustment is needed). The exposure is the mean percentile over the observed years with the child aged 0–14, at least 5 years required, scaled per +25 percentile points. Reference years are those of the poverty variable (1978–1993 annually, then 1995, 1997, 1999, 2001, 2003), to match Study 3. Income is top-coded by the survey; ranks are robust to top-coding, and no income level in dollars is used.

**Outcomes.** As in Studies 1 and 3: incorporated self-employment (primary) and unincorporated self-employment (secondary), at age 25 or older. Unincorporated = ever self-employed and never incorporated.

**Covariates.** As in Study 3: sex, racial or ethnic group, birth year, birth order, mother's education and AFQT, mother's self-employment between the child's birth and age 14, and number of adult rounds.

## 4. Analysis

Logistic regression with errors clustered by mother (`scripts/income_analysis.py`, to be written and committed before the real run). Sensitivity (reported whatever the result): without mother's education and AFQT (they may absorb part of the income effect), at least 8 observed years, mothers never self-employed during the child's years 0–14, inverse probability weighting for adult follow-up, and a between-sibling linear model.

**Power.** The incorporated outcome has about 240 cases (Study 3 coverage); a standardized predictor has a standard error of about 0.07 on the log odds scale, so an OR of 1.15 per SD is detected with roughly 50% power. **Interpretation rule:** if H1 is not significant it is reported as *not detected*, never as *no effect*, with the confidence interval.

## 5. Limitations

- Same sample as Studies 1 and 3, and nearly the same exposure as Study 3 (Section 0).
- Family income is correlated with parental education, race, neighborhood and parental business ownership; the covariates do not remove this confounding, and adjusting for mother's education and AFQT may remove real effects of income.
- Income is observed only in the reference years listed, and only for the NLSY79 mothers' households.
- Self-employment is not entrepreneurship. U.S. sample.

## 6. Coverage check already done (coding only)

6,209 of the 6,763 children with adult data have at least 5 observed income years at ages 0–14. The mean exposure is the 38th percentile (SD 22.6; range 1 to 98). Correlation with the Study 3 poverty share: r = −0.80. No income variable has been crossed with the real outcome.
