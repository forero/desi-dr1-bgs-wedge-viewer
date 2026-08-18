# DESI DR1 BGS Wedge Explorer

An interactive explorer for a thin declination slice of official DESI Data
Release 1 (DR1) Bright Galaxy Survey (BGS) galaxies, shown as a freely
orbitable **3D scatter plot** (click and drag to rotate). Viewed face-on it
forms the classic right-ascension vs. comoving-distance **wedge diagram**
("slice of the universe" style plot); tilting it shows just how thin the
declination slice really is. Unlike [desi-bgs-cosmic-web-viewer](https://github.com/forero/desi-bgs-cosmic-web-viewer),
this dataset carries **no cosmic web classification** &mdash; it's raw galaxy
positions from the official public DR1 release, and the void/sheet/filament/
knot structure is exactly what you see directly in the point pattern.

**Live demo:** https://forero.github.io/desi-dr1-bgs-wedge-viewer/

## Data source

The underlying catalog is the official **DESI DR1 Large Scale Structure
(LSS) BGS_BRIGHT clustering catalog** (real detections, no randoms), from
the `iron`/`v1.5pip` reduction:

> DESI Collaboration et al. (2026), *Data Release 1 of the Dark Energy
> Spectroscopic Instrument*.
> https://data.desi.lbl.gov/doc/releases/dr1/

Source file: `BGS_BRIGHT_NGC_clustering.dat.fits` (~410 MB, 2,909,876 rows),
downloaded from the PIC public webdav mirror:
`https://webdav-hdfs.pic.es/data/public/DESI/DR1/survey/catalogs/dr1/LSS/iron/LSScats/v1.5pip/`

Licensed **CC BY 4.0**. Required acknowledgment text (DESI's data license
terms, see [data.desi.lbl.gov/doc/acknowledgments](https://data.desi.lbl.gov/doc/acknowledgments/)):

> This research used data obtained with the Dark Energy Spectroscopic
> Instrument (DESI). DESI construction and operations is managed by the
> Lawrence Berkeley National Laboratory. This material is based upon work
> supported by the U.S. Department of Energy, Office of Science, Office of
> High-Energy Physics, under Contract No. DE-AC02-05CH11231, and by the
> National Energy Research Scientific Computing Center, a DOE Office of
> Science User Facility under the same contract. Additional support for
> DESI was provided by the U.S. National Science Foundation (NSF), Division
> of Astronomical Sciences under Contract No. AST-0950945 to the NSF's
> National Optical-Infrared Astronomy Research Laboratory; the Science and
> Technology Facilities Council of the United Kingdom; the Gordon and Betty
> Moore Foundation; the Heising-Simons Foundation; the French Alternative
> Energies and Atomic Energy Commission (CEA); the National Council of
> Humanities, Science and Technology of Mexico (CONAHCYT); the Ministry of
> Science and Innovation of Spain (MICINN), and by the DESI Member
> Institutions: www.desi.lbl.gov/collaborating-institutions. The DESI
> collaboration is honored to be permitted to conduct scientific research
> on I'oligam Du'ag (Kitt Peak), a mountain with particular significance to
> the Tohono O'odham Nation. Any opinions, findings, and conclusions or
> recommendations expressed in this material are those of the author(s)
> and do not necessarily reflect the views of the U.S. National Science
> Foundation, the U.S. Department of Energy, or any of the listed funding
> agencies.

## What's in this repo

- `data/bgs_wedge.json` &mdash; 36,014 real BGS_BRIGHT galaxies with
  `DEC &isin; [-0.25&deg;, 0.25&deg;)` (NGC footprint, RA spans 125&deg;-252&deg;
  continuously). See [`data/README.md`](data/README.md) for column
  definitions.
- `index.html` &mdash; the interactive viewer. Fetches `data/bgs_wedge.json`,
  converts each galaxy's RA/Dec/comoving-distance to Cartesian x/y/z in the
  browser, and renders a Plotly 3D scatter plot (drag to orbit), with
  controls to color by redshift or completeness weight, filter by redshift
  range, and adjust marker size/opacity.
- `scripts/build_wedge_extract.py` &mdash; downloads the source FITS catalog
  and rebuilds the JSON extract for any declination slice.

The 0.5&deg;-wide slice was picked as a data-driven trade-off: thin enough to
render smoothly in-browser (36k points) and thick enough to have continuous
RA coverage with only a handful of small fiber-assignment gaps (visible as
short empty streaks in the wedge &mdash; a real feature of the survey, not a
plotting artifact).

## Viewing locally

No build step. Any static file server works:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

Opening `index.html` directly via `file://` will not work; the browser
blocks the `fetch()` of the JSON data file under that scheme.

## Regenerating the data extract for a different slice

```bash
pip install astropy requests numpy
python scripts/build_wedge_extract.py --dec-center 0.0 --dec-halfwidth 0.25
```

The script caches the ~410 MB source FITS file under `data/.cache/`
(gitignored) so repeat runs with a different slice don't re-download it.
