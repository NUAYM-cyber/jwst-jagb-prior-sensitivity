# Data provenance and setup

Contains Stage 9 code, per-host posterior comparison, prior definitions, ArviZ diagnostics, NetCDF traces, the distance posterior figure, and Table 3.

The primary SH0ES GO-1685 JAGB catalogue is Zenodo record 10666761 (`JAGB_Stars.csv`, CC BY 4.0): https://zenodo.org/records/10666761. When a rerun requires it and it is not included in this week's draft, download that exact file into `data/JAGB_Stars.csv`, record retrieval date and SHA-256, and preserve its attribution.

The independent CCHP GO-1995 release is Zenodo record 15121835 v4 (CC0): https://zenodo.org/records/15121835. It uses different filters/reductions and must remain separate absent an explicit, modeled transformation.

Never replace either release silently with a newer version. No raw JWST FITS data, DOLPHOT products, or fabricated AST completeness curves are supplied.
