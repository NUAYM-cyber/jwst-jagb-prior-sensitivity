"""Stage 9: identical truncated LF likelihood under three bounded distance priors."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import arviz as az
import xarray as xr
from model_common import ROOT, OUT, LOGS, SEED, HOSTS, GALAXIES, PRIOR_BETA, selected_go_samples, build_joint_model, sample_model, diagnostic_summary, posterior_array, qsummary


def main():
    samples, bounds = selected_go_samples()
    idatas = {}
    diagnostics = []
    for i, prior in enumerate(PRIOR_BETA):
        path = OUT / f"trace_{prior}.nc"
        if path.exists():
            idata = az.from_netcdf(path)
            print(f"REUSED existing trace {path.name}", flush=True)
        else:
            model = build_joint_model(samples, bounds, prior=prior)
            idata = sample_model(model, path, SEED + 100 * i)
        idatas[prior] = idata
        d = diagnostic_summary(idata)
        d.insert(0, "prior", prior)
        diagnostics.append(d)
        d.to_csv(OUT / f"diagnostics_{prior}.csv", index=False)
        print(f"SAVED {path.name}; max_rhat={d.rhat.max():.4f}; min_bulk_ess={d.ess_bulk.min():.0f}; divergences={int(d.divergences_total.max())}", flush=True)
    pd.concat(diagnostics, ignore_index=True).to_csv(OUT / "prior_mcmc_diagnostics.csv", index=False)
    # Individual traces are saved immediately; combine prior-labeled group trees for archive use.
    combined_groups = {}
    for prior, idata in idatas.items():
        for group in idata.groups:
            if group != "/":
                combined_groups[f"/{prior}/{group.strip('/')}"] = idata[group].to_dataset()
    combined = xr.DataTree.from_dict(combined_groups)
    combined.to_netcdf(OUT / "traces_priors.nc")
    rng = np.random.default_rng(SEED + 303)
    rows = []
    n_draws = 30000
    for g in HOSTS:
        draws = {p: posterior_array(idatas[p], f"mu_{g}") for p in PRIOR_BETA}
        summaries = {p: qsummary(v) for p, v in draws.items()}
        ia = rng.integers(0, len(draws["A_flat_mu"]), size=n_draws)
        for variant, label in [("B_flat_D", "B_minus_A"), ("C_volume_D2", "C_minus_A")]:
            ib = rng.integers(0, len(draws[variant]), size=n_draws)
            delta = draws[variant][ib] - draws["A_flat_mu"][ia]
            summ = qsummary(delta)
            if variant == "B_flat_D":
                b = summ
            else:
                c = summ
        row = {"galaxy": g}
        for p, tag in [("A_flat_mu", "A"), ("B_flat_D", "B"), ("C_volume_D2", "C")]:
            for k, v in summaries[p].items():
                row[f"mu_{tag}_{k}"] = v
        for tag, summ in [("B_minus_A", b), ("C_minus_A", c)]:
            variant = "B_flat_D" if tag == "B_minus_A" else "C_volume_D2"
            row[f"delta_{tag}_median"] = summaries[variant]["median"] - summaries["A_flat_mu"]["median"]
            row[f"delta_{tag}_q16"] = summ["q16"]
            row[f"delta_{tag}_q84"] = summ["q84"]
            row[f"delta_{tag}_q025"] = summ["q025"]
            row[f"delta_{tag}_q975"] = summ["q975"]
        row["interpretation"] = "posterior conditional on GO-1685 released cuts and fixed named target list"
        rows.append(row)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "prior_comparison.csv", index=False)
    pd.DataFrame([{"prior": p, "mu_bounds_mag": "[25,35]", "distance_bounds_mpc": "[1,100]", "mu_prior_density": "proportional to exp(beta*mu), normalized on bounds", "distance_prior_density": {"A_flat_mu": "proportional to 1/D", "B_flat_D": "constant", "C_volume_D2": "3 D^2/(100^3-1^3)"}[p], "beta_mag_inverse": PRIOR_BETA[p], "host_selection_corrected": False} for p in PRIOR_BETA]).to_csv(OUT / "prior_definitions.csv", index=False)
    print(df[["galaxy", "delta_B_minus_A_median", "delta_B_minus_A_q16", "delta_B_minus_A_q84", "delta_C_minus_A_median", "delta_C_minus_A_q16", "delta_C_minus_A_q84"]].to_string(index=False))
    return df


if __name__ == "__main__":
    main()
