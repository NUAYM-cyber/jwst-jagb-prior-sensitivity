# Bounded Prior Sensitivity of JWST JAGB Distances

**Release:** 0.1.0 (23 December 2026). This repository is one release in a four-week sequence, not a new H0 measurement.

## Scope and result

Stage 9 applies one truncated luminosity-function likelihood to the fixed GO-1685 target list under bounded flat-in-mu (A), flat-in-D (B), and normalized D^2 (C) priors on [1,100] Mpc.

## Contents

Contains Stage 9 code, per-host posterior comparison, prior definitions, ArviZ diagnostics, NetCDF traces, the distance posterior figure, and Table 3.

## Reproduce

Obtain `JAGB_Stars.csv` from Zenodo record 10666761, place it under data/, verify the frozen selection counts in src/model_common.py, then run `python src/stage9_prior_comparison.py` from this repository root. Sampling can be lengthy on a CPU-only laptop; reuse the included traces unless a justified new fit is required.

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
