# Childhood headstrongness and self-employment (NLSY79): a preregistered study

Preregistered study of whether maternally rated childhood headstrongness (ages 4–14) predicts self-employment at age 25+ in the NLSY79 Child and Young Adult data, plus a preregistered exploratory search over 614 childhood predictors with discovery/confirmation split by family.

**Main result:** headstrongness was not confirmed as a predictor (OR per SD = 1.07, 95% CI 0.99–1.16, p = .077); the exploratory search produced no usable finding. See the manuscript.

**Author:** Esteban Leonardo Cervi, independent researcher (https://www.estebancervi.com). Analysis design, code, execution and drafting were carried out with an AI assistant (Claude, Anthropic) under the author's direction; see the AI-use statement in the manuscript.

## Where things are

| What | File |
|---|---|
| Manuscript (English) | [`manuscript_en.md`](manuscript_en.md) |
| Preregistered plan, headstrongness (v3, English translation) | [`preregistration_headstrongness_v3.md`](preregistration_headstrongness_v3.md) |
| Preregistered plan, automated search (English translation) | [`preregistration_automated_search.md`](preregistration_automated_search.md) |
| Superseded plan, fear of strangers (English translation) | [`preregistration_fear_of_strangers_v1_superseded.md`](preregistration_fear_of_strangers_v1_superseded.md) |
| Plain-language walkthrough (English translation) | [`plain_language_walkthrough.md`](plain_language_walkthrough.md) |
| Original Spanish plans (the time-stamped record), Spanish manuscript and walkthrough | [`original_es/`](original_es/) |
| Analysis and search code | [`scripts/`](scripts/) |

## About the time-stamped record

The **Spanish plans** in `original_es/` are the originals and their content is unchanged, so their SHA-256 hashes and commit history stay valid (they were moved there on December 15, 2026 without editing them). The English files in the root are translations for readers; if they differ from the Spanish originals, the originals prevail.

The plan could not be registered on OSF or Zenodo (account verification failed), so it was time-stamped with Git commits (`5421dd0`: plans v1/v2 and code; `d65f641`: plan v3), before the real outcome was analyzed. The analysis was run once, on December 15, 2026. Deviations and failures are listed in Section 5 of the manuscript.

## Data

Public NLSY79 data (Bureau of Labor Statistics, https://www.nlsinfo.org/). Not redistributed here. Scripts are written with Spanish variable names and comments.

## License

MIT (see `LICENSE`).
