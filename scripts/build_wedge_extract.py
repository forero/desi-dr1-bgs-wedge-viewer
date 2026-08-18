"""Build a compact declination-slice ("wedge") JSON extract of the official
DESI DR1 BGS_BRIGHT clustering catalog for the interactive viewer.

Downloads the real-detections BGS_BRIGHT NGC clustering catalog from the
PIC public webdav mirror of the official DESI DR1 LSS catalogs, cuts a thin
declination slice, computes comoving distance (Planck18) from redshift, and
writes a compact JSON array to data/bgs_wedge.json.

Source catalog: BGS_BRIGHT_NGC_clustering.dat.fits, ~410 MB, 2,909,876 rows,
from https://data.desi.lbl.gov/doc/releases/dr1/ (DESI DR1, CC BY 4.0):
https://webdav-hdfs.pic.es/data/public/DESI/DR1/survey/catalogs/dr1/LSS/iron/LSScats/v1.5pip/

Usage:
    python scripts/build_wedge_extract.py --dec-center 0.0 --dec-halfwidth 0.25
"""

import argparse
import json
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits
from astropy.cosmology import Planck18

CATALOG_URL = (
    "https://webdav-hdfs.pic.es/data/public/DESI/DR1/survey/catalogs/dr1/"
    "LSS/iron/LSScats/v1.5pip/BGS_BRIGHT_NGC_clustering.dat.fits"
)


def download(url: str, out_path: Path):
    if out_path.exists():
        return
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1 << 20):
                f.write(chunk)


def build(dec_center: float, dec_halfwidth: float, cache_dir: Path, out_path: Path):
    cache_path = cache_dir / "BGS_BRIGHT_NGC_clustering.dat.fits"
    download(CATALOG_URL, cache_path)

    with fits.open(cache_path) as hdul:
        data = hdul[1].data
        dec = data["DEC"]
        mask = (dec >= dec_center - dec_halfwidth) & (dec < dec_center + dec_halfwidth)
        sub = data[mask]

    dc_mpc = Planck18.comoving_distance(sub["Z"]).value

    rows = []
    for r, dc in zip(sub, dc_mpc):
        rows.append({
            "id": int(r["TARGETID"]),
            "ra": round(float(r["RA"]), 5),
            "dec": round(float(r["DEC"]), 5),
            "z": round(float(r["Z"]), 5),
            "dc": round(float(dc), 2),
            "w": round(float(r["WEIGHT"]), 3),
        })

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(rows, f, separators=(",", ":"), allow_nan=False)
    print(f"wrote {len(rows)} galaxies (Dec in "
          f"[{dec_center - dec_halfwidth}, {dec_center + dec_halfwidth})) to {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dec-center", type=float, default=0.0)
    parser.add_argument("--dec-halfwidth", type=float, default=0.25)
    parser.add_argument("--cache-dir", type=Path, default=Path("data/.cache"))
    parser.add_argument("--out", type=Path, default=Path("data/bgs_wedge.json"))
    args = parser.parse_args()
    build(args.dec_center, args.dec_halfwidth, args.cache_dir, args.out)
