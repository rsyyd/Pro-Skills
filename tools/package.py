#!/usr/bin/env python3
"""Bangun aset rilis paket Pro Skills.

Pakai
  python3 tools/package.py [--out dist]

Menghasilkan, untuk versi di plugins/pro-skills/.claude-plugin/plugin.json:
  pro-skills-<versi>.zip      folder skill, di-zip dengan prefiks pro-skills/
  pro-skills-<versi>.skill    arsip yang sama, dinamai untuk pemasangan langsung
  pro-skills-<versi>.sha256   checksum kedua file

Arsipnya deterministik: file diurutkan, timestamp tetap, dan cache dilewati.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugins/pro-skills/skills/pro-skills"
PLUGIN = ROOT / "plugins/pro-skills/.claude-plugin/plugin.json"
SKIP_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}
FIXED_DATE = (2026, 1, 1, 0, 0, 0)


def versi() -> str:
    return json.loads(PLUGIN.read_text())["version"]


def daftar_file() -> list[Path]:
    out = []
    for path in sorted(SKILL.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts) or path.suffix == ".pyc":
            continue
        if path.name in SKIP_FILES:
            continue
        out.append(path)
    return out


def bangun_zip(tujuan: Path) -> None:
    with zipfile.ZipFile(tujuan, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in daftar_file():
            info = zipfile.ZipInfo(str(Path("pro-skills") / path.relative_to(SKILL)))
            info.date_time = FIXED_DATE
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o644 & 0xFFFF) << 16
            zf.writestr(info, path.read_bytes())


def checksum(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for potongan in iter(lambda: fh.read(1 << 20), b""):
            h.update(potongan)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description="Bangun aset rilis Pro Skills.")
    ap.add_argument("--out", default=str(ROOT / "dist"), help="folder keluaran (default: dist/)")
    out = Path(ap.parse_args().out)
    if not SKILL.is_dir():
        print(f"folder skill tidak ada: {SKILL}", file=sys.stderr)
        return 1

    out.mkdir(parents=True, exist_ok=True)
    ver = versi()
    zip_path = out / f"pro-skills-{ver}.zip"
    skill_path = out / f"pro-skills-{ver}.skill"

    bangun_zip(zip_path)
    shutil.copy2(zip_path, skill_path)

    sums = out / f"pro-skills-{ver}.sha256"
    baris = [f"{checksum(p)}  {p.name}" for p in (zip_path, skill_path)]
    sums.write_text("\n".join(baris) + "\n")

    print(f"pro-skills {ver}")
    for p in (zip_path, skill_path, sums):
        try:
            tampil = p.relative_to(ROOT)
        except ValueError:
            tampil = p
        print(f"  {tampil}  {p.stat().st_size} byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
