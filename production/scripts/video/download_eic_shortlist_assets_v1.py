"""Download and verify ONLY the 4 Wikimedia Commons PD/CC0 source images for DIR-05C visual shortlist.

Zero overwrite / zero deletion: uses exclusive file creation ('xb' / 'x') and checks ffprobe decode integrity.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import urllib.parse
import urllib.request

REPO_ROOT = pathlib.Path(r"D:\history-indian-subcontinent")
OUT_DIR = REPO_ROOT / "production" / "generated" / "assets" / "eic_shortlist_20261127"
MANIFEST_PATH = OUT_DIR / "source_assets_manifest.json"
USER_AGENT = "HIS-Documentary-Research/1.0 (https://github.com/khoslasaurav07/history-indian-subcontinent)"

ASSETS = [
    {
        "asset_id": "EIC-A01",
        "commons_title": (
            "File:Gezicht_op_Fort_William_te_Calcutta_Fort_William_in_the_kingdom_of_Bengal."
            "_Belonging_to_the_East_India_Company_of_England_(titel_op_object)"
            "_Nederzettingen_van_de_VOC_(serietitel),_RP-P-1932-440.jpg"
        ),
        "local_filename": "EIC-A01_fort_william_1754_rijksmuseum_cc0.jpg",
        "expected_date": "1754",
        "expected_licenses": ("CC0",),
        "source_repo": "Wikimedia Commons / Rijksmuseum RP-P-1932-440",
        "historical_caveat": "Contemporary 1754 copperplate view; use for pre-1756 Calcutta/Fort William settlement context.",
    },
    {
        "asset_id": "EIC-A02",
        "commons_title": "File:Calcutta,_1756.png",
        "local_filename": "EIC-A02_calcutta_plan_1756_pd.png",
        "expected_date": "1756",
        "expected_licenses": ("Public domain",),
        "source_repo": "Wikimedia Commons (John Call & J. Cheevers)",
        "historical_caveat": "1756 military operations plan of Calcutta; verify orientation/labels when annotating.",
    },
    {
        "asset_id": "EIC-A04",
        "commons_title": (
            "File:1776_Rennell_-_Dury_Wall_Map_of_Bihar_and_Bengal,_India_"
            "-_Geographicus_-_BaharBengal-dury-1776.jpg"
        ),
        "local_filename": "EIC-A04_rennell_dury_bihar_bengal_1776_pd.jpg",
        "expected_date": "1776",
        "expected_licenses": ("Public domain",),
        "source_repo": "Wikimedia Commons (James Rennell / Andrew Dury)",
        "historical_caveat": "Published 1776 (11 years post-1765); period cartographic reference only, NOT exact 1756 borders.",
    },
    {
        "asset_id": "EIC-A07",
        "commons_title": "File:Shah_%27Alam_conveying_the_grant_of_the_Diwani_to_Lord_Clive.jpg",
        "local_filename": "EIC-A07_west_diwani_c1818_pd.jpg",
        "expected_date": "1818",
        "expected_licenses": ("Public domain",),
        "source_repo": "Wikimedia Commons / British Library Foster 29 (Benjamin West)",
        "historical_caveat": "Painted c. 1818 (~53 years post-event); MUST carry NOT EYEWITNESS disclosure.",
    },
]


def query_imageinfo(commons_title: str) -> dict:
    clean_title = urllib.parse.unquote(commons_title)
    params = urllib.parse.urlencode(
        {
            "action": "query",
            "titles": clean_title,
            "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
            "format": "json",
        }
    )
    req = urllib.request.Request(
        f"https://commons.wikimedia.org/w/api.php?{params}",
        headers={"User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    pages = data.get("query", {}).get("pages", {})
    if len(pages) != 1:
        raise RuntimeError(f"Expected 1 page for {clean_title}, got {len(pages)}")
    pid, page = next(iter(pages.items()))
    info_list = page.get("imageinfo") or []
    if not info_list:
        raise RuntimeError(f"No imageinfo for {clean_title}")
    return {"page_id": int(pid), "page_title": page["title"], "info": info_list[0]}


def download_exclusive(url: str, dest: pathlib.Path) -> bytes:
    if dest.exists():
        raise FileExistsError(f"Refusing to overwrite existing file: {dest}")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=120) as resp:
        payload = resp.read()
    with dest.open("xb") as f:
        f.write(payload)
    return payload


def run_ffprobe(path: pathlib.Path) -> dict:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "stream=codec_name,width,height,pix_fmt",
        "-of",
        "json",
        str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    parsed = json.loads(res.stdout)
    streams = parsed.get("streams") or []
    if not streams:
        raise RuntimeError(f"ffprobe found 0 streams for {path}")
    return streams[0]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if MANIFEST_PATH.exists():
        raise FileExistsError(f"Refusing to overwrite manifest: {MANIFEST_PATH}")

    records = []
    for item in ASSETS:
        meta = query_imageinfo(item["commons_title"])
        info = meta["info"]
        em = info.get("extmetadata", {})
        license_short = (em.get("LicenseShortName") or {}).get("value", "")
        if license_short not in item["expected_licenses"]:
            raise RuntimeError(
                f"{item['asset_id']} unexpected license {license_short!r}; expected {item['expected_licenses']}"
            )

        dest = OUT_DIR / item["local_filename"]
        raw = download_exclusive(info["url"], dest)
        sha256_hex = hashlib.sha256(raw).hexdigest()
        probe = run_ffprobe(dest)
        if probe["width"] != info["width"] or probe["height"] != info["height"]:
            raise RuntimeError(
                f"{item['asset_id']} dimension mismatch: api=({info['width']}x{info['height']}) ffprobe=({probe['width']}x{probe['height']})"
            )

        rec = {
            "asset_id": item["asset_id"],
            "commons_page_url": f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(meta['page_title'].replace(' ', '_'))}",
            "commons_page_id": meta["page_id"],
            "commons_title": meta["page_title"],
            "download_url": info["url"],
            "license_short": license_short,
            "license_url": (em.get("LicenseUrl") or {}).get("value"),
            "date_metadata": (em.get("DateTimeOriginal") or {}).get("value"),
            "source_repo": item["source_repo"],
            "historical_caveat": item["historical_caveat"],
            "local_rel_path": str(dest.relative_to(REPO_ROOT)).replace("\\", "/"),
            "bytes": len(raw),
            "raw_sha256": sha256_hex,
            "ffprobe": probe,
        }
        records.append(rec)
        print(
            f"VERIFIED {item['asset_id']}: {probe['width']}x{probe['height']} {probe['codec_name']} "
            f"bytes={len(raw)} sha256={sha256_hex}"
        )

    manifest = {
        "task_id": "DIR-05C-VOICE-SHORTLIST",
        "spend_usd": 0.0,
        "asset_count": len(records),
        "excluded_assets": ["EIC-A08_treaty_allahabad_1765", "NAM_1964_11_65_1", "V13_Flow_Codex", "A009", "A010"],
        "assets": records,
    }
    with MANIFEST_PATH.open("x", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"WROTE {MANIFEST_PATH} sha256={hashlib.sha256(MANIFEST_PATH.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
