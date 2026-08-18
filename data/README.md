# `bgs_wedge.json`

36,014 real (non-random) BGS_BRIGHT galaxies from official DESI DR1, with
`DEC &isin; [-0.25, 0.25)` degrees, drawn from
`BGS_BRIGHT_NGC_clustering.dat.fits`
([data.desi.lbl.gov/doc/releases/dr1](https://data.desi.lbl.gov/doc/releases/dr1/), CC BY 4.0).
See [`../scripts/build_wedge_extract.py`](../scripts/build_wedge_extract.py)
for the exact extraction logic.

A JSON array of objects, one per galaxy:

| field | meaning |
|-------|---------|
| `id`  | DESI `TARGETID` |
| `ra`, `dec` | position on sky, degrees |
| `z`   | spectroscopic redshift |
| `dc`  | comoving distance, Mpc (Planck18 flat &Lambda;CDM, computed from `z` with `astropy.cosmology`) |
| `w`   | `WEIGHT` column from the official catalog (combined completeness/systematics weight) |

No cosmic web classification is included &mdash; this is a direct extract of
the official DR1 clustering catalog, unlike
[desi-bgs-cosmic-web-viewer](https://github.com/forero/desi-bgs-cosmic-web-viewer)'s
zone-11 extract.
