# Continuing this research: next steps

This note is for a researcher who wants to extend the bounded-prior sensitivity analysis. Read the `README.md` first for scope, data terms, and the exploratory status of the results.

## Where this repository leaves off

- One truncated skew-normal luminosity-function likelihood is fitted to the fixed five-galaxy GO-1685 sample under three bounded distance priors on [1, 100] Mpc (mu in [25, 35]): **A** flat in mu, **B** flat in distance D, **C** normalized D-squared (volume benchmark only).
- Per-host posterior medians and A-relative shifts are in `results/prior_comparison.csv` and `tables/tab3_prior_comparison.*`. Flat-in-D shifts are small (about +0.03 to +0.04 mag); the D-squared case shifts medians by roughly +0.46 to +0.48 mag with much wider intervals. These are prior-sensitivity diagnostics, not corrected distances.
- Diagnostics do **not** meet working convergence thresholds: max R-hat 1.10, minimum bulk ESS 25, two divergences. Treat all posteriors as exploratory.
- The likelihood conditions on the released magnitude cuts and fixed target list. There is no completeness correction, no host-selection correction, and no H0 inference. Do not convert distance shifts into H0.

## Sensible continuations

1. **Fix the sampling first.** Before interpreting any prior comparison, rerun with more draws/tuning, check divergences and ESS per parameter (`results/prior_mcmc_diagnostics.csv`), and confirm the ranking of A/B/C survives. The current traces are a starting point, not converged posteriors.
2. **Stress-test the likelihood.** Vary the LF family (e.g. alternative shapes), the per-galaxy magnitude bounds in `src/model_common.py`, and the colour cut (1.0 < F150W-F277W < 1.5). Report how much of the A/B/C spread is prior-driven versus likelihood-driven.
3. **Add the missing selection physics.** A defensible next step needs the raw AST recovery records and host-selection frame described in the companion catalogue-audit repository (jwst-jagb-catalogue-provenance-audit). Without them, keep claims catalogue-conditional.
4. **Mind the bounds.** Priors B and C pile mass toward the 100 Mpc bound for distant hosts; check boundary behaviour explicitly before drawing conclusions, and consider whether [1, 100] Mpc is the right support for each host.
5. **Keep catalogues separate.** Do not merge GO-1685 (F150W/F277W) with CCHP GO-1995 (F115W + F356W/F444W) without an explicit transformation and offset model.

## Practical guidance

- Download `JAGB_Stars.csv` from Zenodo 10666761 into `data/`, confirm the frozen per-galaxy counts in `src/model_common.py` (the script raises an error if they differ), then run `python src/stage9_prior_comparison.py` from the repository root. Existing traces are reused automatically; delete or rename a trace only with a logged reason.
- Use Python 3.15 with the pinned `requirements.txt` where possible; on low-memory machines keep chains=2, cores=1 and save NetCDF traces immediately.
- Sampling is slow on a CPU-only laptop. Reuse the included traces for exploratory plots and reserve new fits for justified questions.
- Cite the Zenodo catalogue and this repository separately; see `README.md` and `LICENSE_STATUS.md` for reuse terms.
