# Fixed target list and selection flow

The primary SH0ES GO-1685 sample is the named five-galaxy list. NGC 4258 is the maser anchor. NGC 1448, NGC 1559, NGC 5584, and NGC 5643 are Type Ia supernova calibrator hosts. These galaxies were observed in a targeted JWST distance-ladder programme. The analysis conditions on this fixed list rather than modelling a population-level host draw.

The independent CCHP GO-1995 release is kept separate because it uses F115W with F356W or F444W and a different photometric reduction. NGC 4258 is its geometric anchor. Seven SN Ia hosts form the primary CCHP set; NGC 3972, NGC 4038, and NGC 4424 are catalogued but excluded from its primary calibration sample. The CCHP count checks are rounding-consistency checks, not exact reproductions of the published photometry pipeline.

The Model C prior proportional to \(D^2\) is included only as a bounded volume-limited mathematical benchmark. It does not remove targeted SN-host selection bias. The host-selection probability \(S_{\rm host}(D)\) is not identified by the released star catalogues. Per-target roles and counts are in `results/host_selection_summary.csv`.
