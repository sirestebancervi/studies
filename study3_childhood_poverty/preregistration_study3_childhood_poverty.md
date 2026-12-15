# Study 3 preregistration: Family poverty in childhood and self-employment in adulthood

Version 1, December 15, 2026. Time-stamped by Git commit and SHA-256 hash, as in Studies 1 and 2 (OSF and Zenodo were not available). **The real outcome has not been crossed with any poverty variable.** Only coding and coverage were checked (Section 7), with a randomly generated fake outcome. The analysis will be run once, after this plan is dated.

## 1. Question

Do people who grew up in families below the poverty line become self-employed more or less often as adults, and does the answer differ for incorporated and unincorporated self-employment?

## 2. Background (search results only, **not read in full; to verify before citing**)

A single search found no study that puts childhood family poverty and incorporated versus unincorporated self-employment in the same model. Related work found in the search, all to be verified:
- NLSY97, Small Business Administration report: family income and net worth had a positive but very small association with the probability of self-employment.
- Sarada and Tocoian (PSID parent–child links): entrepreneurship as long-term self-employment, incorporated and unincorporated.
- NBER Working Paper 5622 (National Longitudinal Surveys): separates family financial resources from family human capital in the move to self-employment.
- Levine and Rubinstein (2017) show that incorporated and unincorporated self-employment differ in who enters them.

**The prior therefore leans in the opposite direction from the idea that motivated this study:** more family resources tend to go with more entrepreneurship, particularly incorporated. A hardship-as-motivation effect would have to work against that. The hypotheses below are two-sided for this reason.

## 3. Data and sample

NLSY79 Child and Young Adult (public 1979–2020), linked to the NLSY79 main file for the mother's family poverty status. Sample: children with adult employment information at age 25 or older (6,763) and at least 5 observed years of family poverty status between ages 0 and 14 (**6,209**, coverage check only). The same people as Study 1; this is a different question, not an independent sample (see Section 8).

## 4. Measures

**Exposure (primary, fixed now).** Share of the observed years with the child aged 0–14 in which the family was below the federal poverty line (NLSY79 *Family poverty status in [year]*, 1 = below, 0 = not below; negative codes are missing). Reference years available: 1978–1993 annually, then 1995, 1997, 1999, 2001, 2003. The share is computed over years with valid data and requires at least 5. Scaled so that the coefficient is per +25 percentage points.

**What this does not measure:** the child's *perception* of scarcity. Poverty here is the family's measured income position. This is a limitation of the data, not a choice.

**Outcomes.** Same coding as Study 1: any self-employment (class of worker = 4, not a family business) in a round at age 25 or older, split in two:
- **Incorporated** self-employment in that job.
- **Unincorporated** self-employment: self-employed and not incorporated.

**Covariates.** Sex, racial or ethnic group, birth year, birth order, mother's education and AFQT score, mother's self-employment between the child's birth and age 14, and number of adult rounds. Missing values: mean plus an indicator, as in Study 1. Mother's education and AFQT are included because they predict both poverty and the outcome.

## 5. Hypotheses and analysis

- **H1 (confirmatory):** poverty exposure is associated with incorporated self-employment (two-sided; prior expectation: negative).
- **H2 (confirmatory):** poverty exposure is associated with unincorporated self-employment (two-sided; prior expectation: positive if self-employment is a necessity response, negative if resources dominate).

Logistic regression with errors clustered by mother, Holm correction for the two hypotheses (alpha .05 global). Report all odds ratios with 95% CIs.

**Sensitivity (reported whatever the result):** between-sibling linear probability model with mother fixed effects (exposure differs between siblings only because of the years in which each was 0–14); at least 8 observed years; excluding mothers with any self-employment during the child's years 0–14; inverse probability weighting for adult follow-up.

**Exploratory, declared as such (not part of the confirmatory result):** early (0–5) versus later (6–14) exposure windows. These two windows are the only alternative definitions that will be examined, and both will be reported whatever the result.

## 6. Power (rough, closed-form; not a simulation)

**Interpretation rule fixed in advance.** H1 (incorporated, about 250 cases) has limited power. If H1 is not significant it will be reported as *not detected*, never as *no effect*, and its confidence interval will be given so readers can see which effect sizes are excluded. H2 (unincorporated, about 650 cases) has good power, so a null there is informative for medium and large effects. Incorporated and unincorporated self-employment will not be merged into one outcome to gain cases, because the merged group mixes entrepreneurs with independent tradespeople.

With the Study 1 outcome counts (about 250 incorporated and about 650 unincorporated cases among 6,697 people), the standard error of a log odds ratio per SD of a standardized predictor is roughly 0.067 for incorporated and 0.043 for unincorporated. An OR of 1.15 per SD would be detected with about 45–55% power for incorporated (at the Holm threshold) and about 90% for unincorporated. These are optimistic: the clustering and the covariates reduce power. The incorporated outcome is the weak point.

## 7. Coverage check already done (coding only)

Coding: poverty status 0 = not below, 1 = below, negatives = missing. Among the 6,763 children with adult employment data: 6,209 have at least 5 observed years; the mean share of years in poverty is 0.30; 7% were below the poverty line in every observed year; 60% in at least one. Birth years are concentrated in 1975–1994. This check used the fake outcome; no poverty variable has been crossed with the real outcome.

## 8. Limitations

- Same cohort as Study 1: not independent evidence, and analyzing several questions in one dataset raises the chance of a lucky finding. Study 3 is confirmatory only for H1 and H2 as stated.
- Measured poverty, not perceived scarcity; poverty status is not observed in even years after 1994.
- The family's income is correlated with parental education, parental business ownership, race and neighborhood; the covariates do not eliminate this confounding. The sibling design reduces it but also removes much of the variation in exposure.
- Self-employment is not the same as entrepreneurship.
- U.S. sample.
