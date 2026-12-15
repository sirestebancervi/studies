# Childhood headstrongness and self-employment (NLSY79): a preregistered study

Preregistered study of whether maternally rated childhood headstrongness (ages 4–14) predicts self-employment at age 25+ in the NLSY79 Child and Young Adult data, plus a preregistered exploratory search over 614 childhood predictors with discovery/confirmation split by family.

**Main result:** headstrongness was not confirmed as a predictor (OR per SD = 1.07, 95% CI 0.99–1.16, p = .077); the exploratory search produced no usable finding. See the manuscript.

**Author:** Esteban Leonardo Cervi, independent researcher (https://www.estebancervi.com). Analysis design, code, execution and drafting were carried out with an AI assistant (Claude, Anthropic) under the author's direction; see the AI-use statement in the manuscript.

## Where things are

| What | File |
|---|---|
| Manuscript (English) | [`manuscript_en.md`](manuscript_en.md) |
| Manuscript (Spanish) | [`manuscrito.md`](manuscrito.md) |
| Preregistered plan, headstrongness (v3, English translation) | [`en/preregistration_headstrongness_v3.md`](en/preregistration_headstrongness_v3.md) |
| Preregistered plan, automated search (English translation) | [`en/preregistration_automated_search.md`](en/preregistration_automated_search.md) |
| Superseded plan, fear of strangers (English translation) | [`en/preregistration_fear_of_strangers_v1_superseded.md`](en/preregistration_fear_of_strangers_v1_superseded.md) |
| Plain-language walkthrough (English translation) | [`en/plain_language_walkthrough.md`](en/plain_language_walkthrough.md) |
| Analysis and search code | [`scripts/`](scripts/) |

## About the time-stamped record

The **Spanish files** (`prerregistro_terquedad.md`, `prerregistro_busqueda.md`, `prerregistro_miedo_extranos.md`) are the original plans and are left unchanged so that their commit history and SHA-256 hashes stay valid. The files in `en/` are translations for readers; if they differ from the Spanish originals, the originals prevail.

The plan could not be registered on OSF or Zenodo (account verification failed), so it was time-stamped with Git commits (`5421dd0`: plans v1/v2 and code; `d65f641`: plan v3), before the real outcome was analyzed. The analysis was run once, on December 15, 2026. Deviations and failures are listed in Section 5 of the manuscript.

## Data

Public NLSY79 data (Bureau of Labor Statistics, https://www.nlsinfo.org/). Not redistributed here. Scripts are written with Spanish variable names and comments.

## License

MIT (see `LICENSE`).
