# Childhood origins of self-employment: preregistered studies with public longitudinal data

A small program of preregistered studies on whether things measured in childhood predict self-employment in adulthood, using public NLSY79 Child and Young Adult data (and, for Study 2, the PSID Child Development Supplement).

**Author:** Esteban Leonardo Cervi, independent researcher (https://www.estebancervi.com). Analysis design, code, execution and drafting were carried out with an AI assistant (Claude, Anthropic) under the author's direction; see the AI-use statement in each manuscript.

## Studies

| Study | Question | Status | Folder |
|---|---|---|---|
| 1 | Does maternally rated childhood headstrongness predict self-employment at 25+? (plus a preregistered exploratory search over 614 childhood predictors) | **Done.** Not confirmed (OR per SD = 1.07, 95% CI 0.99–1.16, p = .077); the search produced no usable finding. Manuscript written. | [`study1_headstrongness/`](study1_headstrongness/) |
| 2 | Is the between-sibling lead from Study 1 replicated in the PSID Child Development Supplement? | **Draft.** Waiting for PSID data access. Probably underpowered (see its Section 5). Not yet time-stamped. | [`study2_psid_replication/`](study2_psid_replication/) |
| 3 | Does family poverty at ages 0–14 predict incorporated and unincorporated self-employment? | **Done** (analysis script committed in `2d5bc58` before the single real run). Neither hypothesis confirmed after Holm: incorporated OR 0.91 (p = .145), unincorporated OR 1.08 (p = .070) per +25 percentage points of years in poverty. Results in `results/study3_analysis_real.txt`. Manuscript: [`study3_childhood_poverty/manuscript_en.md`](study3_childhood_poverty/manuscript_en.md). | [`study3_childhood_poverty/`](study3_childhood_poverty/) |
| 4 | Does a higher family income position at ages 0–14 predict incorporated self-employment? (a second look at Study 3's question with a continuous measure; not independent of Study 3) | **Done** (plan `1e0b065`, script `f1a2dc4`, single real run). The single confirmatory test passed: OR 1.27 per +25 percentile points (95% CI 1.06–1.52; p = .008) for incorporated self-employment; not seen within siblings, so no causal claim. Manuscript: [`study4_family_income/manuscript_en.md`](study4_family_income/manuscript_en.md). | [`study4_family_income/`](study4_family_income/) |
| 5 | Does father absence at ages 0–14 (a behavioral proxy of a psychoanalytic hypothesis) predict self-employment? | **Done** (plan `7f8b16d`, script `6a41f55`, single real run). Not confirmed: any self-employment OR 0.96 per +25 pp of assessments with no father or father-figure (95% CI 0.87–1.05; p = .361); incorporated OR 0.99 (0.85–1.15; p = .880). Results in `results/study5_analysis_real.txt`. Manuscript pending. | [`study5_father_absence/`](study5_father_absence/) |

Code shared by all studies is in [`scripts/`](scripts/) and the real results of Study 1 in [`results/`](results/).

## Time-stamped record

The plans could not be registered on OSF or Zenodo (account verification failed), so each plan is time-stamped with a Git commit and SHA-256 hashes sent by email to the author, before the real outcome is analyzed.

| Plan | Commit | Date |
|---|---|---|
| Study 1 plans v1/v2 and code | `5421dd0` | December 13–14, 2026 |
| Study 1 plan v3 (amendment) | `d65f641` | December 15, 2026 |
| Study 3 plan v1 | `b4466e9` | December 15, 2026 |

These commits are in this repository's history (the repository was started from an earlier one with the same history and these commit identifiers). SHA-256 of the files (content unchanged by the moves):

- Study 1, `original_es/prerregistro_terquedad.md`: `04cb4d353c78f885564607d3fc1672132c2c9f0d42fcce9c6b7d38e1b8e19b1a`
- Study 1, `original_es/prerregistro_busqueda.md`: `9d69511e28507d29b05df17e6421ac7040473d47faaace7217ec0831426e667a`
- Study 3, `preregistration_study3_childhood_poverty.md`: `340c1916d599e8e6bd26e9f474585ccbbaf5c1dc3dbf19edab7bfa223dd2c921`

The **Spanish plans** of Study 1 are in `study1_headstrongness/original_es/` and their content is unchanged; the English files are translations, and if they differ the originals prevail.

## File renaming and moves

On December 15, 2026, after the Study 1 analysis, file and folder names were translated to English **mechanically, without changing the logic**; re-running the code on the fake outcome gives identical output. Later, the documents were moved into one folder per study. The dated plans refer to the old names:

| Old name | New name |
|---|---|
| `scripts/analisis.py` | `scripts/analysis.py` |
| `scripts/busqueda.py` | `scripts/search.py` |
| `scripts/potencia.py` | `scripts/power.py` |
| `scripts/extraer_madre.py` | `scripts/extract_mother.py` |
| `scripts/calidad_medida.py` | `scripts/measure_quality.py` |
| `scripts/calidad_terquedad.py` | `scripts/headstrong_quality.py` |
| `scripts/contar_muestra.py` | `scripts/count_sample.py` |
| `resultados/` | `results/` |
| `resultados/todos_real.csv` | `results/all_real.csv` |
| `datos/` | `data/` (not in the repo) |
| `prerregistro_*.md`, `manuscrito.md` | `study1_headstrongness/original_es/` |

## Data

Public data from the U.S. Bureau of Labor Statistics (https://www.nlsinfo.org/) and, for Study 2, the PSID (https://psidonline.isr.umich.edu/). Not redistributed here. Scripts are written with Spanish variable names and comments.

## License

MIT (see `LICENSE`).
