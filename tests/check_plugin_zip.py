#!/usr/bin/env python3
"""Periksa arsip plugin Pro Skills untuk unggahan manual di claude.ai.

Pakai: python3 tests/check_plugin_zip.py [dist/pro-skills-plugin-<versi>.zip ...]

Pemeriksaan
  1. `.claude-plugin/plugin.json` ada di akar arsip dan JSON-nya valid.
  2. `skills/pro-skills/SKILL.md` ada di akar arsip dan cocok dengan manifest.
  3. `README.md` ada di akar arsip.
  4. Tidak ada folder `bin/` di akar plugin (claude.ai menolaknya).
  5. Semua path aman (relatif, tanpa `..`) dan tidak ada entri ganda.
  6. Isi arsip sama persis dengan folder `plugins/pro-skills` di repo.
  7. Baris checksum di `pro-skills-<versi>.sha256` cocok untuk arsip ini.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = ROOT / "plugins/pro-skills"
SKIP_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}


def daftar_harapan() -> dict[str, bytes]:
    out: dict[str, bytes] = {}
    for path in sorted(PLUGIN_DIR.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(PLUGIN_DIR)
        if any(part in SKIP_DIRS for part in rel.parts) or path.suffix == ".pyc":
            continue
        if path.name in SKIP_FILES:
            continue
        out[rel.as_posix()] = path.read_bytes()
    return out


def parse_frontmatter(teks: str) -> dict[str, str] | None:
    if not teks.startswith("---\n"):
        return None
    akhir = teks.find("\n---\n", 4)
    if akhir == -1:
        return None
    isi: dict[str, str] = {}
    for baris in teks[4:akhir].splitlines():
        if not baris.strip() or baris.startswith((" ", "\t")):
            continue
        kunci, sep, nilai = baris.partition(":")
        if sep:
            isi[kunci.strip()] = nilai.strip().strip("'\"")
    return isi


def periksa(path: Path) -> list[str]:
    galat: list[str] = []
    if not path.is_file():
        return [f"arsip tidak ada: {path}"]

    try:
        with zipfile.ZipFile(path) as zf:
            rusak = zf.testzip()
            if rusak is not None:
                galat.append(f"{path.name}: entri rusak: {rusak}")
            nama = zf.namelist()
            if len(nama) != len(set(nama)):
                galat.append(f"{path.name}: ada entri ganda")
            for n in nama:
                if n.startswith("/") or "\\" in n or ".." in n.split("/"):
                    galat.append(f"{path.name}: path tidak aman: {n!r}")
            if any(n == "bin" or n.startswith("bin/") for n in nama):
                galat.append(f"{path.name}: ada folder bin/ di akar plugin")
            isi = {n: zf.read(n) for n in nama if not n.endswith("/")}
    except (zipfile.BadZipFile, OSError) as exc:
        return [f"{path.name}: bukan zip yang bisa dibaca: {exc}"]

    manifest_raw = isi.get(".claude-plugin/plugin.json")
    if manifest_raw is None:
        galat.append(f"{path.name}: .claude-plugin/plugin.json tidak ada di akar")
        manifest: dict = {}
    else:
        try:
            manifest = json.loads(manifest_raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            galat.append(f"{path.name}: plugin.json tidak valid: {exc}")
            manifest = {}
        if not isinstance(manifest, dict):
            galat.append(f"{path.name}: plugin.json bukan objek JSON")
            manifest = {}

    for kunci in ("name", "version", "description", "license"):
        if not manifest.get(kunci):
            galat.append(f"{path.name}: plugin.json tanpa {kunci}")
    if manifest.get("name") != "pro-skills":
        galat.append(f"{path.name}: name plugin.json harus pro-skills, dapat {manifest.get('name')!r}")

    skill_raw = isi.get("skills/pro-skills/SKILL.md")
    if skill_raw is None:
        galat.append(f"{path.name}: skills/pro-skills/SKILL.md tidak ada di akar")
    else:
        teks_skill = skill_raw.decode("utf-8")
        fm = parse_frontmatter(teks_skill)
        if fm is None:
            galat.append(f"{path.name}: SKILL.md tanpa frontmatter")
        else:
            if fm.get("name") != "pro-skills":
                galat.append(f"{path.name}: name SKILL.md harus pro-skills, dapat {fm.get('name')!r}")
            versi_manifest = manifest.get("version")
            cocok = re.search(r'^\s+version:\s*"?([\d.]+)"?', teks_skill, re.M)
            versi_skill = cocok.group(1) if cocok else None
            if versi_manifest and versi_skill != versi_manifest:
                galat.append(
                    f"{path.name}: versi SKILL.md {versi_skill!r} berbeda dari plugin.json {versi_manifest!r}"
                )
            if versi_manifest and path.name != f"pro-skills-plugin-{versi_manifest}.zip":
                galat.append(
                    f"{path.name}: nama arsip tidak cocok dengan versi {versi_manifest}"
                )

    if "README.md" not in isi:
        galat.append(f"{path.name}: README.md tidak ada di akar")

    harapan = daftar_harapan()
    if set(isi) != set(harapan):
        kurang = sorted(set(harapan) - set(isi))
        lebih = sorted(set(isi) - set(harapan))
        if kurang:
            galat.append(f"{path.name}: entri kurang: {', '.join(kurang[:5])}")
        if lebih:
            galat.append(f"{path.name}: entri asing: {', '.join(lebih[:5])}")
    for rel, data in harapan.items():
        if rel in isi and isi[rel] != data:
            galat.append(f"{path.name}: isi berbeda dari repo: {rel}")

    versi = manifest.get("version")
    if isinstance(versi, str) and versi:
        sums = path.with_name(f"pro-skills-{versi}.sha256")
        if not sums.is_file():
            galat.append(f"{path.name}: checksum tidak ada: {sums.name}")
        else:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            baris = {
                bagian.split("  ", 1)[1]: bagian.split("  ", 1)[0]
                for bagian in sums.read_text(encoding="utf-8").splitlines()
                if "  " in bagian
            }
            if baris.get(path.name) != digest:
                galat.append(f"{path.name}: checksum tidak cocok dengan {sums.name}")
            for nama_aset in (f"pro-skills-{versi}.zip", f"pro-skills-{versi}.skill"):
                if nama_aset not in baris:
                    galat.append(f"{sums.name}: tidak mencantumkan {nama_aset}")

    return galat


def main(argv: list[str]) -> int:
    if argv:
        arsip = [Path(a) for a in argv]
    else:
        arsip = sorted((ROOT / "dist").glob("pro-skills-plugin-*.zip"))
        if not arsip:
            print("GAGAL — tidak ada arsip plugin; jalankan tools/package.py dulu")
            return 1

    semua_galat: list[str] = []
    for path in arsip:
        semua_galat.extend(periksa(path))
    for g in semua_galat:
        print(f"GAGAL {g}")
    if semua_galat:
        print(f"GAGAL — {len(semua_galat)} asersi gagal")
        return 1
    print(f"LULUS — {len(arsip)} arsip plugin siap diunggah")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
