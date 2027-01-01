# Solar Front Explorer — Riemann Map Operator

<img src="public/assets/59a9c9c98fc149d1487a85c91879768911ce020a6f4553d05ab98785213ba1c4.png" width="330" alt="RMO logo: a solar illustration and a folding fan">

**[Open Solar Front Explorer](https://rmo-solar.org/)**

**A bright front moves across the Sun. What is the plasma doing?**

Solar Front Explorer helps solar observers test whether the plasma states on the two sides of a front satisfy the conservation laws of ideal magnetohydrodynamics (MHD). A front’s speed alone cannot tell us what kind of wave it is.

Start with a solar event or enter your own plasma values to test a single front. You can see which wave types fit your assumptions and which measurements could help distinguish them. The Riemann Map Operator (RMO) also provides worked examples of several waves that start at the same boundary.

## How one boundary produces several waves

Open **Solar front · full MHD fan** to see how one boundary between two plasma states evolves. The calculation follows the direction perpendicular to the front. The SUVI images show the solar event. The initial plasma states and the outer shock speed of 750 km/s are model choices.

For these inputs, seven waves separate eight plasma states. They include one fast rarefaction, two Alfvén rotations, two slow shocks, a contact and an outer fast shock. You can inspect the wave speeds, energy fluxes and vector diagrams. Conservation checks and a finite-volume calculation test the model. They do not establish that all seven waves were observed or that the solution is unique.

**Fast or slow?** opens a separate event (E05). It shows how the assumed geometry affects the interpretation of a front.

## Front-interaction example

The “Explore a front interaction” example follows two prescribed incoming shocks through their collision and displays a connected outgoing regular MHD wave pattern. Users can inspect density, pressure, normal velocity and transverse magnetic field, move through the model time sequence, and export the exact LEFT/RIGHT states and results for an independent solver.

The calculated outgoing pattern includes fast and slow rarefactions, a contact and two shocks. The Alfvén rotations have zero amplitude in this example. The source includes checks of conservation jump conditions, entropy and characteristic relations, together with a finite-volume comparison. The branch search is incomplete; the example does not establish uniqueness or exhaustive coverage of MHD solutions.

This is a dimensionless model benchmark with prescribed states. It is not a reconstruction or classification of an observed solar event. No solar calibration or observed Alfvén-wave detection is claimed.

## Physical inputs

Open the single-front editor. Enter physical values for the two adjacent states using a common frame. The default conversion assumes fully ionized hydrogen with equal electron and proton temperatures. Review the normalized values and apply them before calculating. Enter bounds in normalized units. A blank value is unknown. A zero bound means an exact model value.

The E11 example places the shock at rest and uses the plasma speed relative to it. Changing the reference speed rescales both states without changing the shock family. The single-front editor also accepts normalized inputs directly.

## Verify the package

Run `python verify_manifest.py` from the project root.

To reproduce the solar example, run

`python -B examples/solar20170910_full_fan/run.py`

For scalar conservation checks, run:

`python -B examples/solar20170910_full_fan/check_conservation.py`

The interaction benchmark is documented in docs/FRONT_INTERACTION.md.

## Two ways to use RMO

**Online:** open [https://rmo-solar.org/](https://rmo-solar.org/) and select “Solar front · full MHD fan” or “Explore a front interaction”. The website also provides saved model examples, literature-event reviews and a hosted calculation service for supported inputs. Download inputs and results to retain your work.

**Locally:** extract the ZIP archive and open a terminal in the directory containing requirements.txt. The verified runtime is Python 3.12.14. Install dependencies in a virtual environment:

`python -m pip install -r requirements.txt`

Then start the application:

`python -B -m local_app.server --port 8765`

Open [http://127.0.0.1:8765](http://127.0.0.1:8765) in a browser. README.md gives platform-specific instructions. Opening the HTML file alone does not start the calculation service.

## Scientific scope and citation

Brightness and image-pattern speed alone do not determine the MHD wave type or the plasma velocity. Results depend on the supplied states, uncertainties, assumptions, implemented models and search limits. A literature-input review is not an observational mode identification.

[E05 spectroscopy](https://doi.org/10.5281/zenodo.25810241) provides the processed Hinode/EIS spectra and code for the central Doppler shift and effective density. [Solar Front Identification](https://doi.org/10.5281/zenodo.25877555) provides the E05 and E11 calculations, wave systems, comparisons and movies.

## Feedback

[Open a public issue](https://github.com/epodlad/RMO/issues/new) to report a problem or suggest an improvement. Do not include private or unpublished data.

## License and acknowledgements

Original RMO code is licensed under **Apache-2.0**. Third-party materials retain their own terms and acknowledgements; see THIRD_PARTY_NOTICES.md.

SUVI imagery and video retain NOAA SWPC attribution, with Seaton and Darnel (2018) as the scientific reference.

## Local setup for Windows, Linux and macOS

The verified runtime is **Python 3.12.14**, with dependencies pinned in `requirements.txt`. Install them in a virtual environment, then start the local Python server.

**Linux / macOS:**

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B -m local_app.server --port 8765
```

**Windows — Command Prompt:**

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -B -m local_app.server --port 8765
```

Open **[http://127.0.0.1:8765](http://127.0.0.1:8765)** in a browser. The interface and calculations now run on your computer. Keep the terminal and Python process open while using the application. Opening `public/index.html` directly does not start the calculation service or resolve all assets.

Local completed requests and results are written under `results/local_runs/`, in a new directory for each server session. Set `RMO_RESULTS_DIR` to choose a different output parent. Existing session directories are not overwritten. The interface also offers portable JSON and, where available, PDF downloads.

## Further documentation

- [Solar-front example and portable states](examples/solar20170910_full_fan/README.md)
- [Front-interaction example and physical checks](docs/FRONT_INTERACTION.md)
- [Scientific reproduction](docs/REPRODUCIBILITY.md)
- [Hosting your own Render service](docs/DEPLOY_RENDER.md)
- [Third-party licences and acknowledgements](THIRD_PARTY_NOTICES.md)
