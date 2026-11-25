# Supporting Research Data and Verification Code

**Associated manuscript:** *Spectral Identifiability and Information Geometry for Space-Time Fractional Diffusion-Reaction Inverse Problems: A Controlled Learning-Based Recovery Study*

**Deposit version:** 1.0.0  
**Primary resource type:** Research dataset, with supporting verification code  
**Repository contents:** Numerical supporting data, derived analysis tables, selected observation schedules, figures, supplementary schedule table, and scripts.

## Purpose and scope

This repository provides the retained numerical supporting materials and verification code associated with the manuscript. It is designed to let readers inspect the retained observation-design evidence, review the archived seed-level recovery metrics, independently recompute the aggregate summaries and paired comparisons, and regenerate Figures 3–4 from the archived seed-level files.

The deposit is a **verification and partial-reproduction archive**. It is not represented as a complete reconstruction of every historical model-training run. The distinction is important for accurate interpretation of what the deposited files can reproduce.

## Repository contents

- `data/seed_level_metrics/` — six CSV files covering strong, weak, and rank-deficient design regimes at two noise levels; each file contains ten optimizer-seed records (seeds 0–9).
- `data/observation_design/` — the selected 36-point observation schedule, nominal sensitivity/rank summaries, evidence summary, and claim–evidence matrix.
- `data/derived/` — recomputed seed-level summaries, paired-seed statistics, and archived comparison/validation outputs.
- `data/auxiliary/` — retained auxiliary metric exports for provenance and cross-checking.
- `code/reproduce_icetm27_sensitivity.py` — recovered finite-spectral forward evaluator and centred finite-difference sensitivity calculation for the three retained observation schedules.
- `code/recompute_seed_metrics_and_figures.py` — recalculates summary statistics and paired comparisons from the six retained seed-level CSV files and regenerates Figures 3–4.
- `figures/` — the retained Figures 3–4 outputs.
- `docs/` — Supplementary Table S1 containing the selected observation schedules.
- `DATASET_INVENTORY.md` — file-level inventory and key table fields.
- `SHA256_MANIFEST.csv` — SHA-256 checksums for the deposited files (excluding the manifest itself).

## Reproducing the retained outputs

Use Python 3 with the packages listed in `requirements.txt`. Run these commands from the repository root.

```bash
python code/reproduce_icetm27_sensitivity.py
python code/recompute_seed_metrics_and_figures.py
```

The sensitivity script evaluates the retained finite-spectral forward map and calculates centred finite-difference sensitivities for the strong, weak, and rank-deficient observation schedules. The second script reads the six `fit_all_*.csv` files, recomputes the six condition summaries and matched-seed paired comparisons, and regenerates Figures 3–4. The aggregate script uses sample standard deviations (`ddof=1`) and applies Holm correction across the six paired Wilcoxon contrasts.

The seed values 0–9 are optimizer initializations. They are not independent physical experiments or a patient cohort.

## Scope of the available evidence

The deposited files support: (1) independent evaluation of the selected finite-spectral forward map; (2) recalculation of nominal scaled sensitivity singular values and numerical ranks for the three retained design regimes; (3) recalculation of the six ten-seed metric summaries from the retained `fit_all_*.csv` files; (4) recalculation of the six paired comparisons using matched seed identifiers 0–9; and (5) regeneration of Figures 3–4 from the retained seed-level metric summaries.

The following historical materials are not included in this deposit because they were not recovered in the project archive: the original end-to-end MLP training and data-generation program; exact train/validation/test parameter arrays and split-generation seed; original case-level predictions and exact observation-noise arrays; original scaler objects/transforms and complete software/environment metadata; all historical early-stopping details; the 800-candidate observation-design generator, candidate set, search seed and selection log; and the 100-point robustness sample, its sampling procedure and random seed. Accordingly, the archive does not regenerate the historical neural-network training runs bit-for-bit. No matched nonlinear least-squares baseline or physical/clinical validation data are supplied. The retained parameter metric is a joint scaled four-parameter error; componentwise MLP RMSE values for individual parameters are not supplied.

These scope statements describe the contents of this deposit, not a judgement about the broader manuscript. They are included so readers can distinguish the retained, independently checkable numerical evidence from historical computational assets that are unavailable.

## Data integrity and provenance

The six seed-level CSV files are retained as the primary input for the recomputed aggregate tables and figures. Derived summaries and figures can be regenerated using the script above. The SHA-256 manifest permits a user to check that files have not changed after download. New analyses should be written to a separate output location rather than overwriting the archived source CSV files.

## Authors and contributions

All seven authors share the institutional affiliation: **Department of Mathematics, Faculty of Science and Technology, Mewar University, Gangrar, Chittorgarh, Rajasthan, India.**

1. **Abubakar Sulaiman Muhammad** — Conceptualization; Methodology; Data curation; Writing – original draft; Project administration; Resources.
2. **Pramod Mehta** — Investigation; Project administration; Supervision.
3. **Najib Bello Halilu** — Investigation.
4. **Kabiru Isah** — Supervision.
5. **Adamu Musa Garba** — Formal analysis.
6. **Firdausi Umar Muhammad** — Formal analysis.
7. **Muhammad Sabi’u Zakari** — Software; Validation; Visualization; Writing – review & editing.

The author order and CRediT allocation, including Validation assigned to Muhammad Sabi’u Zakari, were approved by the author team as confirmed by the corresponding author. ORCID identifiers are provided in `.zenodo.json` and `CITATION.cff`.

## Citation

Please cite the specific Zenodo version associated with the manuscript, using the DOI assigned when this release is published. The machine-readable author metadata is provided in `CITATION.cff` and `.zenodo.json`.

## Reuse and licences

The research data, derived tables, figures, documentation, and supplementary materials are licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. See the repository-root `LICENSE` file and https://creativecommons.org/licenses/by/4.0/.

The original source code in `code/` is licensed separately under the **MIT License**. See `code/LICENSE`. These are intentionally separate licences for different components of the deposit. When creating the Zenodo record, select both licences if the mixed-licence selector is available, and check that the record describes the dataset/documentation as CC BY 4.0 and the code as MIT.

## Reuse and licence

The applicable reuse licence must be shown on the final Zenodo record and should be consistent with the rights held by the authors and any third-party terms. Zenodo currently defaults new records to **Creative Commons Attribution 4.0 International (CC BY 4.0)**; the author team should confirm or change that selection before publishing the record. A repository-level `LICENSE` file should be added to match the approved rights arrangement before the GitHub repository is made public.
