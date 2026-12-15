# Childhood Headstrongness and Self-Employment in Adulthood: A Preregistered Study Using the NLSY79 Child and Young Adult Data

**Author:** Esteban Leonardo Cervi, independent researcher (https://www.estebancervi.com)
**Version date:** December 15, 2026
**Time-stamped plan and code:** https://github.com/sirestebancervi/childhood-temperament-entrepreneurship-prereg (plan v2 commit: `5421dd0`; amendment v3: `d65f641`)

## Abstract

**Objective.** To test whether childhood headstrongness, rated by the mother between ages 4 and 14, predicts self-employment at age 25 and older, and to explore automatically whether any other childhood characteristic predicts it better.

**Method.** Longitudinal study of 6,697 children of NLSY79 women (895 self-employed). Predictor: the headstrong subscale of the Behavior Problems Index, averaged across survey rounds and standardized. Preregistered confirmatory analysis (logistic regression with mother-clustered standard errors; Holm correction for two hypotheses). Exploratory search over 614 childhood predictors, with discovery and confirmation in separate family-level halves of the sample.

**Results.** Headstrongness was not confirmed as a predictor of self-employment (OR per standard deviation = 1.07; 95% CI 0.99–1.16; p = .077; Holm threshold .025). The association did not differ by sex (interaction OR = 1.00; p = .98) and was not observed for incorporated self-employment (OR = 0.98). Between siblings, one additional standard deviation of headstrongness was associated with +2.4 percentage points in self-employment (95% CI +0.7 to +4.1; sensitivity analysis, no multiplicity correction). Of 614 predictors, one replicated; a later inspection showed it was produced by 10 outlying answers to an administrative item, and it is not treated as a finding.

**Conclusion.** Maternally rated childhood headstrongness is not a strong predictor of self-employment. A small effect cannot be ruled out, and the between-sibling signal warrants replication in another sample.

**Keywords:** childhood headstrongness, self-employment, entrepreneurship, longitudinal study, preregistration, NLSY79.

## 1. Introduction

One line of research holds that rule-breaking behavior in adolescence anticipates adult entrepreneurship. In a Swedish sample followed for about 37 years, rule-breaking at school, at home, and during leisure time was associated with later founding a business, mainly in males (Obschonka et al., 2013). In the NLSY79, illicit behavior measured in 1980 and cognitive aptitude predict, especially in combination, incorporated self-employment (Levine & Rubinstein, 2017). The same cohort has been used to study childhood temperament and life outcomes (Wright & Jackson, 2022) and ADHD and entrepreneurship (Tran et al., 2026). None of these studies examines childhood headstrongness as observed by the mother, which is an early and mild form of opposition to rules.

This study asks whether children described as more headstrong are more likely to be self-employed as adults, and whether the relationship differs between males and females. We added an automated search for other childhood predictors, with rules fixed in advance, to assess whether some trait we had not thought of has more predictive power.

## 2. Method

### 2.1 Preregistration and deviations

The plan was fixed before any predictor was crossed with the real outcome. Only sample totals (number of people with adult employment data and number self-employed) were viewed with the real outcome. The code was tested with a randomly generated fake outcome. The plan could not be registered on OSF or Zenodo (account verification failed), so it was time-stamped using a public GitHub repository and SHA-256 hashes sent by email. Version 3 of the plan, written before the real analysis, closed two points left open in version 2: no sampling weights are used, and the review of prior work was completed. The analysis was run once, on December 15, 2026. Deviations and known failures are detailed in Section 5.

### 2.2 Data and sample

NLSY79 Child and Young Adult public file, 1979–2020, linked to the main NLSY79 file, 1979–2022, for maternal data. The sample comprises people with a headstrongness score and employment reported at age 25 or older: **6,697** (3,339 males and 3,358 females).

### 2.3 Measures

**Predictor.** Headstrong subscale of the Behavior Problems Index, using the age-adjusted standard score for all children, reported by the mother between ages 4 and 14, averaged across all available rounds (median of 5) and standardized. Stability between rounds two years apart is r = .57.

**Primary outcome.** Self-employment (class of worker = 4) in at least one round at age 25 or older. Work in a family business counts as 0. **Secondary outcome:** incorporated self-employment in the same job (250 cases).

**Covariates.** Sex, racial or ethnic group, birth year, birth order, gestational weeks, birth weight, maternal education and AFQT score, maternal self-employment between the child's birth and age 14, and number of adult rounds. Missing data were assigned the mean together with a missingness indicator.

### 2.4 Confirmatory analysis

Logistic regression with robust standard errors clustered by mother. Two confirmatory hypotheses, with Holm correction (global alpha .05, two-sided):

- **H1:** greater headstrongness, more self-employment (OR > 1).
- **H2:** the association is weaker in females (headstrongness × female interaction < 1).

The secondary hypothesis H3 concerns the association with incorporated self-employment. Sensitivity analyses were: by sex, self-employment in 2 or more rounds, weighting by probability of follow-up, and a between-sibling comparison (linear probability model with mother fixed effects). Fear of strangers in early infancy was evaluated as a secondary predictor. An equivalence criterion was set (90% CI within OR 0.83–1.20).

**Power.** With an assumed reliability of 0.6 and no covariates, simulation (200 replications) indicates power of 62% for OR = 1.15 and 84% for OR = 1.20. Power for H2 was not computed and is lower.

### 2.5 Exploratory search

Questions from the child file answered between ages 0 and 14 from the families temperament, motor and social development, behavior problems, home, home observation, child self-administered, school, health, child background and self-concept, plus cognitive test scores. Variables mentioning business or self-employment, dates, identifiers, survey control variables, percentiles and sex-specific scores were excluded. Each answer was standardized by question and age and averaged per child. We required at least 3,000 people with employment at age 25 or older and fewer than 95% identical values. This left **614 predictors**.

The sample was split by family using a hash of the mother's identifier and a fixed seed (siblings in the same half). In the first half, one logistic regression per predictor was fitted with the same covariates, and the 10 with the lowest p were selected (discarding correlations of 0.7 or higher among them). In the second half these 10 were tested with Holm correction. The search was run once. Before using real data it was tested with fake outcomes: with a purely random outcome, 37 of 613 predictors had p < .05 in the first half and none of the top 10 replicated; with a large effect hidden in headstrongness (OR near 1.65), headstrongness ranked first and 7 of 10 replicated.

## 3. Results

### 3.1 Confirmatory analysis

**Table 1.** Childhood headstrongness (per standard deviation) and self-employment at age 25 or older.

| Analysis | n | Cases | OR | 95% CI | p |
|---|---|---|---|---|---|
| **H1** headstrongness → self-employment | 6,697 | 895 | 1.07 | 0.99–1.16 | .077 |
| **H2** headstrongness × female | 6,697 | 895 | 1.00 | 0.86–1.17 | .978 |
| H3 headstrongness → incorporated | 6,697 | 250 | 0.98 | 0.85–1.13 | .773 |
| Males only | 3,339 | 494 | 1.07 | 0.96–1.19 | .251 |
| Females only | 3,358 | 401 | 1.08 | 0.96–1.22 | .187 |
| Self-employed in 2+ rounds | 6,697 | 259 | 1.03 | 0.90–1.19 | .642 |
| Weighted by follow-up | 6,697 | 895 | 1.06 | 0.97–1.15 | .183 |
| Fear of strangers (secondary) | 3,335 | 340 | 0.93 | 0.82–1.05 | .226 |
| Fear, 4 items (secondary) | 3,335 | 340 | 0.96 | 0.84–1.10 | .598 |

With Holm correction, H1 required p < .025 and H2 p < .05: **neither is confirmed**. The H1 estimate is in the predicted direction and its lower limit sits just at the null. The association is similar in males and females.

In the between-sibling comparison (n = 5,621), one additional standard deviation of headstrongness was associated with +0.0241 in the probability of self-employment (95% CI +0.0074 to +0.0409). This was a sensitivity analysis and falls outside the Holm correction.

The intervals in the rows above fit within the equivalence criterion (OR 0.83–1.20). Because the mother's measure has limited reliability, this equivalence should not be read as absence of an effect: it rules out medium or large effects, not small ones.

### 3.2 Exploratory search

Of 614 predictors tested in the first half, 38 had p < .05 (about 31 are expected by chance) and 1 had q < .10. In the second half, **1 of 10** predictors replicated (Table 2). The full list is in `resultados/todos_real.csv`.

**Table 2.** Top 10 predictors from the first half and their test in the second half.

| Predictor | OR (first half) | OR (second half) | p (second half) | Replicates? |
|---|---|---|---|---|
| Child background: verify with mother that age is correct | 1.25 | 1.22 | .0011 | Yes |
| Development (22–47 months): has drawn figures with 2 or more body parts | 1.21 | 1.13 | .073 | No |
| Self-report: on a usual summer day reads books or magazines for fun | 0.79 | 0.95 | .525 | No |
| Development (22–47 months): has gone to the toilet alone | 1.30 | 1.04 | .615 | No |
| Child background: currently attends preschool | 1.18 | 1.03 | .617 | No |
| Self-report: where child learned the most about computers | 1.19 | 0.97 | .696 | No |
| Self-report: feels too busy to get everything done | 0.83 | 0.99 | .820 | No |
| Home observation: building has no structural or health hazards | 1.19 | 1.01 | .902 | No |
| Self-report: on a usual summer day watches TV | 0.72 | 0.99 | .939 | No |
| Home (6–9 years): how close the child feels toward the mother | 1.22 | 0.99 | .949 | No |

The only predictor that replicated is an administrative verification item. Almost all children answered "yes" and only 10 answered "no"; after standardizing by age, those 10 answers take values between −8 and −22 standard deviations, and they generate the effect. **It is not interpreted as a finding.** The other nine predictors did not replicate and their second-half estimates are close to 1.

## 4. Discussion

Maternally rated childhood headstrongness did not predict self-employment at age 25 and older in a confirmed way. The point estimate (OR = 1.07 per standard deviation) and its interval (0.99–1.16) rule out medium or large effects, but not a small one. There was no difference between sexes, which does not support the idea that the effect is specific to males, and no association with incorporated self-employment was observed, the form of entrepreneurship closest to that described by Levine and Rubinstein (2017).

The only signal worth following up is the between-sibling comparison, which shows a positive association with an interval that excludes zero. Comparing siblings controls for what they share (family, neighborhood, resources), so this signal is less vulnerable to family confounding than the overall estimate. It should be interpreted with caution for three reasons: it is a sensitivity analysis with no multiplicity correction, it uses a linear probability model, and siblings may differ in how the mother perceives them. It should be treated as a hypothesis for a new sample.

The automated search with real data produced no usable findings. Its behavior was what one would expect from noise: about 38 of 614 predictors with p < .05, a single "replicator", and that replicator an artifact. This suggests that, in this cohort and with half-samples, none of the 614 childhood characteristics measured has a medium or large effect on self-employment detectable with this method.

### Limitations

- Headstrongness is reported only by the mother. Her rating may reflect her own character or parenting style, and the mother may also influence whether the child becomes an entrepreneur.
- Self-employment is not the same as entrepreneurship. It includes independent trades that differ from high-growth entrepreneurship, and the number of incorporated cases is small.
- Maternal education, maternal AFQT and maternal self-employment were controlled, but family income and presence of two parents were not, which Levine and Rubinstein (2017) do control.
- The reliability of the measure limits power and attenuates any real effect.
- With a half-sample at each step, the search only detects medium or large effects.
- Categorical answers were treated as ordered.
- U.S. sample, no sampling weights.
- The full text of Obschonka et al. (2013) could not be read; what is cited is based on its abstract and press descriptions.

## 5. Deviations and procedural failures

1. The plan was not registered on OSF or Zenodo. It was time-stamped with GitHub and SHA-256 hashes (Section 2.1).
2. Version 3 of the plan was written before the real analysis. The changes were closing the use of weights and completing the review of prior work.
3. **The filter for nearly constant predictors in the search was applied after standardization.** It did not detect an item with 10 outlying answers, which turned out to be the only predictor that replicated. We decided neither to correct the filter nor to repeat the search, because that would have allowed changing the result after seeing it. Results are reported as they came out.
4. The plan's equivalence criterion proved insufficient to conclude absence of an effect with a poorly reliable measure (Section 3.1).
5. After the real analysis, no results analysis outside the plan was run. Only the distribution of the administrative item that replicated was inspected, without crossing it with the outcome, to understand why it came out.

## 6. Declarations

**Use of artificial intelligence.** The design of the analysis, the code, its execution and the drafting of this manuscript were carried out with an artificial intelligence assistant (Claude, by Anthropic). The author directed the AI assistant and the development of the research: he set the goal, chose among the alternatives the assistant proposed at each stage (including the study topic and the exploratory search), and approved the plan before any real outcome data were analyzed. The author signs as responsible for all content. Data, code and change history are public so that any reader can reproduce them.

**Data and code.** The data are public (NLS, Bureau of Labor Statistics) and are not redistributed. Code, plans and results are in the repository indicated above.

**Conflicts of interest.** The author declares no conflicts of interest.

**Funding.** The author received no specific funding for this work.

## References

- Levine, R., & Rubinstein, Y. (2017). Smart and illicit: Who becomes an entrepreneur and do they earn more? *Quarterly Journal of Economics*. NBER Working Paper 19276. https://www.nber.org/papers/w19276
- Obschonka, M., Andersson, H., Silbereisen, R. K., & Sverke, M. (2013). Rule-breaking, crime, and entrepreneurship: A replication and extension study with 37-year longitudinal data. *Journal of Vocational Behavior, 83*, 386–396. https://doi.org/10.1016/j.jvb.2013.06.007
- Tran, Yu, Wiklund, & Stephan (2026). ADHD and entrepreneurship using NLSY79 data. https://doi.org/10.1111/apps.70113
- Wright, A. J., & Jackson, J. J. (2022). Childhood temperament and adulthood personality differentially predict life outcomes. *Scientific Reports*.
