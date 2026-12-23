# Bounded Prior Sensitivity of JWST JAGB Distances

**Release:** 0.1.0 (23 December 2026). This repository is one release in a staged sequence, not a new H0 measurement.

> **Start here if you are new to this project.** This is repository 2 of 3 in a staged JWST JAGB series: (1) [catalogue provenance and selection audit](https://github.com/NUAYM-cyber/jwst-jagb-catalogue-provenance-audit); (2) bounded prior sensitivity — this repo; (3) [anchor validation and H₀ gate](https://github.com/NUAYM-cyber/jwst-jagb-anchor-validation). Each repository can be used on its own. If you want to continue the research, read [`NEXT_STEPS.md`](NEXT_STEPS.md) after this README.

## Scope and result

Stage 9 applies one truncated luminosity-function likelihood to the fixed GO-1685 target list under bounded flat-in-mu (A), flat-in-D (B), and normalized D^2 (C) priors on [1,100] Mpc (mu in [25,35]; see `results/prior_definitions.csv`). The three fits share identical data, cuts, and likelihood, so their differences isolate the effect of the distance prior alone.

Headline sensitivity (posterior medians relative to Model A, from `results/prior_comparison.csv`): flat-in-D (B) shifts hosts by only about +0.03 to +0.04 mag, while the D-squared volume benchmark (C) shifts medians by roughly +0.46 to +0.48 mag with much wider intervals. Model C is a mathematical benchmark only; it does not correct for targeted SN-host selection.

## Contents

- `src/stage9_prior_comparison.py`: fits/reuses the three prior cases and writes diagnostics, the combined trace archive, and the comparison table. `src/model_common.py` holds the frozen selection, likelihood, priors, and sampler settings.
- `results/`: per-prior diagnostics (`diagnostics_*.csv`, `prior_mcmc_diagnostics.csv`), `prior_comparison.csv`, `prior_definitions.csv`, and NetCDF traces (`trace_*.nc`, combined `traces_priors.nc`).
- `figures/fig6_distance_posteriors.pdf` and `tables/tab3_prior_comparison.*`: distance-posterior figure and Table 3.
- `docs/selection_flow.md` and `data/README.md`: fixed target list and data provenance/setup.
- `environment/software_versions.json`, `requirements.txt`, `logs/README.md`: recorded environment and logging guidance.
- [`NEXT_STEPS.md`](NEXT_STEPS.md): convergence fixes, likelihood stress tests, and what is needed for a selection-aware extension.

## Reproduce

You need the GO-1685 catalogue, which is not redistributed in this repository: download `JAGB_Stars.csv` from Zenodo record [10666761](https://zenodo.org/records/10666761) (CC BY 4.0), place it at `data/JAGB_Stars.csv`, and record its SHA-256. Then, from the repository root:

```powershell
python -m pip install -r requirements.txt
python src/stage9_prior_comparison.py
```

The script first checks the frozen per-galaxy selection counts in `src/model_common.py` (NGC 4258: 1050; NGC 1448: 816; NGC 1559: 5127; NGC 5584: 3154; NGC 5643: 1303, after the colour and magnitude cuts defined there) and stops with an error if your file does not match. Existing traces in `results/` are reused automatically (`REUSED existing trace ...`); to refit a prior, move its trace aside with a logged reason. Sampling is lengthy on a CPU-only laptop; reuse the included traces unless a justified new fit is required.

The recorded environment is in `environment/software_versions.json`; install pins in `requirements.txt` and compare data hashes before running. Use Python 3.15 where supported. For PyMC fits on a low-memory machine, use two chains and one core, save NetCDF traces immediately, and log each command and exit code. The generated sample count and diagnostics are not automatically evidence of convergence.

## Limitations and interpretation

These are exploratory posterior summaries, not validated inference: max R-hat 1.10, minimum bulk ESS 25, two divergences; all prior fits fall below the working ESS threshold 400. No selection correction or H0 result.

Do not describe this repository as resolving or reducing the Hubble tension. Do not infer H0 by converting distance shifts. See `docs/` and `data/README.md` for exact scope and provenance.

## Citation, license, and publication status

Cite this repository using [`CITATION.cff`](CITATION.cff), and cite the underlying data releases and papers independently. The repository's analysis code has no selected open-source license; see [`LICENSE_STATUS.md`](LICENSE_STATUS.md). A public GitHub repository does not itself grant permission to reuse unlicensed code. The upstream GO-1685 catalogue is CC BY 4.0 and the CCHP Zenodo v4 catalogue is CC0 1.0; preserve those source terms and attribution when reusing the data. Add a release DOI after archival if a DOI record is created.

## Related sources

- SH0ES GO-1685 public JAGB catalogue: https://zenodo.org/records/10666761
- CCHP-JAGB release: https://zenodo.org/records/15121835 and https://github.com/abiglee7/CCHP-JAGB
- Pantheon+SH0ES data release: https://github.com/PantheonPlusSH0ES/DataRelease
