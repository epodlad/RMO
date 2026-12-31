# Scientific reproduction

The application retains the R139 scientific state. The web transport and packaging do not change the MHD equations, numerical tolerances or saved observational classifications. The interface preserves the distinction between model consistency, bounded search results and observational identification.

## Verified application cases

`verification/release_smoke.py` starts an isolated local service. It compares A63's returned assessment with the saved assessment, checks its PDF and request identity, and runs the B01 contact example with independent policy checks. `verification/public_service_smoke.py` checks session separation, public-origin behavior and shared calculation capacity at the HTTP boundary behind an HTTPS proxy. These are programmatic checks, not interactive browser acceptance.

## Event calculations

[E05 spectroscopy](https://doi.org/10.5281/zenodo.25810241) provides the processed Hinode/EIS spectra and code for the central Doppler shift and effective density. [Solar Front Identification](https://doi.org/10.5281/zenodo.25810483) provides the E05 and E11 calculations, wave systems, comparisons and movies.

Run `python reproduce.py` in the spectroscopy archive and `python run.py all` in the front identification package after installing their respective dependencies. These archives reproduce the specified diagnostics only. Other event records on the website are saved examples.
