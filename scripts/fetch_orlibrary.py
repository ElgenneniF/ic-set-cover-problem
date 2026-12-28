"""Baixa e valida as 55 instâncias clássicas de WSCP da OR-Library (Beasley, conjuntos 4-6, A-D, NRE-NRF)."""

import hashlib
import json
from pathlib import Path
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from setcover.orlibrary import parse_orlibrary_text  # noqa: E402

BASE_URL = "https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/"

INSTANCES = (
    [f"scp4{i}" for i in range(1, 11)]
    + [f"scp5{i}" for i in range(1, 11)]
    + [f"scp6{i}" for i in range(1, 6)]
    + [f"scpa{i}" for i in range(1, 6)]
    + [f"scpb{i}" for i in range(1, 6)]
    + [f"scpc{i}" for i in range(1, 6)]
    + [f"scpd{i}" for i in range(1, 6)]
    + [f"scpnre{i}" for i in range(1, 6)]
    + [f"scpnrf{i}" for i in range(1, 6)]
)


def main():
    out_dir = ROOT / "data/raw/orlibrary"
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = []

    for idx, name in enumerate(INSTANCES, start=1):
        dest = out_dir / f"{name}.txt"
        url = f"{BASE_URL}{name}.txt"
        if not dest.exists():
            req = urllib.request.Request(url, headers={"User-Agent": "ic-set-cover-problem/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
            dest.write_bytes(data)
        else:
            data = dest.read_bytes()

        rec = parse_orlibrary_text(data.decode("utf-8"), name=name)
        sha = hashlib.sha256(data).hexdigest()
        manifest.append({
            "name": name,
            "url": url,
            "bytes": len(data),
            "sha256_raw": sha,
            "m": rec["m"],
            "n": rec["n"],
            "density": rec["descriptors"]["density"],
        })
        print(f"[{idx}/{len(INSTANCES)}] {name}: m={rec['m']}, n={rec['n']}, d={rec['descriptors']['density']:.4f}")

    (out_dir / "orlibrary_manifest.json").write_text(
        json.dumps({"source": BASE_URL, "count": len(manifest), "instances": manifest}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"status": "ok", "downloaded": len(manifest), "output_dir": str(out_dir)}))


if __name__ == "__main__":
    main()
