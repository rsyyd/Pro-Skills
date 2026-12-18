#!/usr/bin/env python3
"""Bangun aset rilis paket Pro Skills.

Pakai
  python3 tools/package.py [--out dist]

Menghasilkan, untuk versi di plugins/pro-skills/.claude-plugin/plugin.json:
  pro-skills-<versi>.zip          folder skill, di-zip dengan prefiks pro-skills/
  pro-skills-<versi>.skill        arsip yang sama, dinamai untuk pemasangan langsung
  pro-skills-plugin-<versi>.zip   folder plugin Claude di akar arsip
                                  (.claude-plugin/plugin.json, README.md, skills/) untuk
                                  unggahan manual di claude.ai
  pro-skills-<versi>.sha256       checksum ketiga file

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
PLUGIN_DIR = ROOT / "plugins/pro-skills"
SKILL = PLUGIN_DIR / "skills/pro-skills"
PLUGIN = PLUGIN_DIR / ".claude-plugin/plugin.json"
SKIP_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}
FIXED_DATE = (2026, 1, 1, 0, 0, 0)


def versi() -> str:
    return json.loads(PLUGIN.read_text())["version"]


def daftar_file(akar: Path) -> list[Path]:
    out = []
    for path in sorted(akar.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(akar)
        if any(part in SKIP_DIRS for part in rel.parts) or path.suffix == ".pyc":
            continue
        if path.name in SKIP_FILES:
            continue
        out.append(path)
    return out


def bangun_zip(tujuan: Path, akar: Path, prefiks: str = "") -> None:
    with zipfile.ZipFile(tujuan, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in daftar_file(akar):
            rel = path.relative_to(akar).as_posix()
            nama = f"{prefiks}/{rel}" if prefiks else rel
            info = zipfile.ZipInfo(nama)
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
    if not PLUGIN_DIR.is_dir():
        print(f"folder plugin tidak ada: {PLUGIN_DIR}", file=sys.stderr)
        return 1

    out.mkdir(parents=True, exist_ok=True)
    ver = versi()
    zip_path = out / f"pro-skills-{ver}.zip"
    skill_path = out / f"pro-skills-{ver}.skill"
    plugin_path = out / f"pro-skills-plugin-{ver}.zip"

    bangun_zip(zip_path, SKILL, "pro-skills")
    shutil.copy2(zip_path, skill_path)
    bangun_zip(plugin_path, PLUGIN_DIR)

    sums = out / f"pro-skills-{ver}.sha256"
    baris = [f"{checksum(p)}  {p.name}" for p in (zip_path, skill_path, plugin_path)]
    sums.write_text("\n".join(baris) + "\n")

    print(f"pro-skills {ver}")
    for p in (zip_path, skill_path, plugin_path, sums):
        try:
            tampil = p.relative_to(ROOT)
        except ValueError:
            tampil = p
        print(f"  {tampil}  {p.stat().st_size} byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
