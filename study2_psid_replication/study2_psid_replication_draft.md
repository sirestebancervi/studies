# Study 2 (DRAFT, not yet time-stamped): Between-sibling replication of the headstrongness–self-employment signal in the PSID Child Development Supplement

Draft of December 15, 2026. **No PSID data have been downloaded or viewed.** This draft is finalized and pushed as a dated plan only after the coding-only check described in Section 6. Everything marked **[TO VERIFY]** depends on documentation not yet read in full.

## 1. Background and why this study

Study 1 (`study1_headstrongness/manuscript_en.md`) found no confirmed association between maternally rated childhood headstrongness and self-employment (OR per SD = 1.07; 95% CI 0.99–1.16; p = .077). Its only lead was a **between-sibling** estimate of +2.4 percentage points per SD (95% CI +0.7 to +4.1), a sensitivity analysis outside the Holm correction, found after the main result was known. This study tests that lead **once, in an independent sample**, with the hypothesis fixed in advance. Study 1 estimates are the prior; they were not selected from this sample.

A between-sibling design reduces confounding by everything siblings share (family resources, neighborhood, parenting style on average, part of genetic background). It does **not** establish causation: birth order, differential parental treatment and other within-family differences remain.

## 2. Data

PSID Child Development Supplement (CDS-I 1997 and CDS-II 2002), linked by person identifier to the PSID main family and individual files for adult employment. The CDS Behavior Problems Index (BPI) uses the same item set as the NLSY (CDS-I user guide supplement; the CDS-I externalizing scale has 15 items, alpha .87). Primary caregiver (usually the mother) reports.

**Not verified [TO VERIFY]:** how many sibling pairs have valid BPI data and adult employment at age 25 or older; the exact class-of-worker variable for self-employment in the PSID main file for adults born in the CDS cohorts.

## 3. Measures

**Predictor.** The CDS does not provide a "headstrong" subscale (it provides externalizing, internalizing and total). The NLSY headstrong item list could not be verified in the documentation read, so this is a **conceptual replication**. Headstrongness is defined here, before any outcome is seen, as the mean of three face-valid BPI items: *is disobedient*, *is stubborn, sullen, or irritable*, *has a very strong temper and loses it easily*. Average over CDS-I and CDS-II when both are available; standardized within the analytic sample. Sensitivity: the full externalizing scale.

**Outcome.** Self-employment in at least one adult employment record at age 25 or older in the PSID, defined by the PSID class-of-worker coding for the main job **[TO VERIFY; to be fixed using the codebook only, without crossing with the predictor]**. Work in a family business or unpaid family work is coded 0 unless the codebook shows self-employment is otherwise indistinguishable.

**Covariates (within-family model).** Sex, age at the BPI measurement, and number of adult observations. Birth order is included as a sensitivity check because it differs between siblings.

## 4. Hypothesis and analysis

**H (confirmatory, directional):** within a family, the sibling with the higher headstrongness score is more likely to be self-employed in adulthood (β > 0).

**Analysis:** linear probability model with family fixed effects and standard errors clustered by family (same as Study 1); one-sided test, alpha = .05. Directional because the hypothesis and its sign come from an earlier, independent estimate. Secondary: conditional logit.

**Estimand reported regardless of p:** β with a 95% CI, and a fixed-effect meta-analytic pooled estimate with Study 1's between-sibling estimate.

**Inclusion:** families with at least two children with valid BPI and adult employment data and at least one pair that differs in the outcome (as the fixed-effects model requires).

## 5. Power (simulation, before data)

Simulation in `scripts/power_study2.py` (2,000 replications per cell; base rate 12%; sibling correlation of the predictor 0.3, an assumption; family fixed-effects model; one-sided alpha .05; no real data). Power to detect a between-sibling effect:

| Usable sibling pairs | β = +0.024 (Study 1 estimate) | β = +0.012 (half of it) | β = 0 (false positives) |
|---|---|---|---|
| 300 | 29% | 14% | 6% |
| 400 | 36% | 16% | 5% |
| 600 | 46% | 19% | 6% |
| 800 | 56% | 23% | 5% |
| 1,250 | 73% | 30% | 4% |

**This study is probably underpowered**, especially because Study 1's estimate was selected as the most promising of several and the true effect is likely smaller. The CDS has about 2,700 children with BPI data and at most two per family, so the number of sibling pairs may be below 800. The main product is therefore the **estimate with its interval and the pooled estimate with Study 1**, not a pass/fail verdict. If fewer than 400 pairs are usable, the study is reported as inconclusive and not as a failed replication.

## 6. Order of work before dating the plan

1. Register for PSID data access (user).
2. Download the CDS BPI items, family identifiers and adult employment variables.
3. **Coding-only check**: confirm the item codes and coding of the class-of-worker variable and count usable pairs, **without computing any association** between predictor and outcome.
4. Fill the **[TO VERIFY]** items, finalize and push this plan, and send the hash by email.
5. Run the analysis once.

## 7. Limitations

- Conceptual replication: a three-item headstrongness measure, not the NLSY subscale.
- Probably underpowered (Section 5).
- Between-sibling design reduces but does not remove confounding; no causal claim.
- Self-employment is not entrepreneurship.
- U.S. sample, same country and broadly the same era as Study 1; it is independent in sample but not in context.
