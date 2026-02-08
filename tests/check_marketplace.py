#!/usr/bin/env python3
"""Periksa kemasan marketplace plugin Claude di akar repo.

Pakai: python3 tests/check_marketplace.py     (exit 0 = semua lolos)

Pemeriksaan
  1. `.claude-plugin/marketplace.json` bisa diparse dan punya name, owner, serta plugins.
  2. Setiap entri plugin punya name dan source relatif yang menunjuk ke dalam repo.
  3. Manifest plugin di source itu bisa diparse dan memakai name yang sama.
  4. Setiap skill di `skills/` plugin punya SKILL.md yang `name`-nya sama dengan nama foldernya.
  5. README plugin ada dan cukup panjang untuk daftar direktori.
  6. Tautan markdown lokal di README menunjuk path yang ada.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAGAL: list[str] = []

TERLARANG = {
    "claude-code-marketplace", "claude-code-plugins", "claude-plugins-official",
    "anthropic-marketplace", "anthropic-plugins", "agent-skills", "anthropic-agent-skills",
    "life-sciences", "knowledge-work-plugins", "claude-for-legal",
    "claude-for-financial-services", "financial-services-plugins", "first-party-plugins",
    "claude-tag-plugins", "claude-community", "claude-plugins-community", "healthcare",
}
POLA_NAMA = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def cek(kondisi: bool, pesan: str) -> None:
    if not kondisi:
        GAGAL.append(pesan)


def muat_json(path: Path) -> dict:
    cek(path.is_file(), f"ada: {path.relative_to(ROOT)}")
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        GAGAL.append(f"{path.relative_to(ROOT)} JSON valid: {exc}")
        return {}
    cek(isinstance(data, dict), f"{path.relative_to(ROOT)} berupa objek JSON")
    return data if isinstance(data, dict) else {}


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


def periksa_marketplace() -> None:
    path = ROOT / ".claude-plugin/marketplace.json"
    data = muat_json(path)
    nama = data.get("name", "")
    cek(bool(nama), "marketplace punya name")
    cek(POLA_NAMA.match(nama) is not None, f"name marketplace bisa dipasang: {nama!r}")
    cek(nama not in TERLARANG, f"name marketplace tidak terlarang: {nama!r}")
    owner = data.get("owner", {})
    cek(isinstance(owner, dict) and bool(owner.get("name")), "owner.name marketplace terisi")
    cek(bool(data.get("description")), "marketplace punya description")
    plugins = data.get("plugins", [])
    cek(isinstance(plugins, list) and len(plugins) > 0, "marketplace memuat minimal satu plugin")

    for i, entri in enumerate(plugins if isinstance(plugins, list) else []):
        cek(isinstance(entri, dict), f"plugins[{i}] berupa objek")
        if not isinstance(entri, dict):
            continue
        nama_plugin = entri.get("name", "")
        cek(bool(nama_plugin), f"plugins[{i}] punya name")
        cek(POLA_NAMA.match(nama_plugin) is not None,
            f"name plugins[{i}] bisa dipasang: {nama_plugin!r}")
        source = entri.get("source", "")
        cek(isinstance(source, str) and bool(source),
            f"plugins[{i}] punya source berupa string")
        if not isinstance(source, str) or not source:
            continue
        cek(".." not in source, f"source plugins[{i}] tanpa '..': {source}")
        cek(source.startswith("./"),
            f"source plugins[{i}] diawali './': {source}")
        cek(source not in {".", "./"},
            f"source plugins[{i}] berupa subfolder, bukan akar marketplace "
            f"(claude.ai melewati plugin di akar): {source}")
        akar_plugin = (ROOT / source).resolve()
        cek(akar_plugin.is_dir() and akar_plugin.is_relative_to(ROOT),
            f"source plugins[{i}] berada di dalam repo: {source}")
        cek(not (akar_plugin / "bin").is_dir(),
            f"plugins[{i}] tidak punya bin/ di level atas (claude.ai menolak plugin seperti itu)")
        manifest = muat_json(akar_plugin / ".claude-plugin/plugin.json")
        cek(manifest.get("name") == nama_plugin,
            f"name plugin.json plugins[{i}] sama dengan entri: "
            f"{manifest.get('name')!r} vs {nama_plugin!r}")
        cek(bool(manifest.get("version")), f"plugin.json plugins[{i}] punya version")
        cek(bool(manifest.get("description")), f"plugin.json plugins[{i}] punya description")
        cek(bool(manifest.get("license")), f"plugin.json plugins[{i}] punya license")

        folder_skills = akar_plugin / "skills"
        daftar_skill = sorted(folder_skills.glob("*/SKILL.md"))
        cek(bool(daftar_skill), f"plugins[{i}] punya minimal satu skills/<nama>/SKILL.md")
        for skill_md in daftar_skill:
            fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            cek(fm is not None, f"frontmatter {skill_md.relative_to(ROOT)} bisa diparse")
            if fm is None:
                continue
            cek(fm.get("name") == skill_md.parent.name,
                f"name {skill_md.relative_to(ROOT)} sama dengan foldernya "
                f"({fm.get('name')!r} vs {skill_md.parent.name!r})")
            desc = fm.get("description", "")
            cek(0 < len(desc) <= 1024,
                f"description {skill_md.relative_to(ROOT)} 1..1024 karakter")

        folder_agent = akar_plugin / "agents"
        if folder_agent.is_dir():
            for agent_md in sorted(folder_agent.glob("*.md")):
                if agent_md.name == "README.md":
                    continue
                fm = parse_frontmatter(agent_md.read_text(encoding="utf-8"))
                cek(fm is not None, f"frontmatter {agent_md.relative_to(ROOT)} bisa diparse")
                if fm is None:
                    continue
                cek(fm.get("name") == agent_md.stem,
                    f"name {agent_md.relative_to(ROOT)} sama dengan nama file "
                    f"({fm.get('name')!r} vs {agent_md.stem!r})")
                cek(bool(fm.get("description")),
                    f"{agent_md.relative_to(ROOT)} punya description")

        readme_plugin = akar_plugin / "README.md"
        cek(readme_plugin.is_file(),
            f"plugins[{i}] punya README.md di folder plugin")
        if readme_plugin.is_file():
            teks = re.sub(r"```.*?```", "", readme_plugin.read_text(encoding="utf-8"), flags=re.S)
            kata = len(re.findall(r"\w+", teks))
            cek(kata >= 40, f"README plugins[{i}] minimal 40 kata ({kata})")

    readme = ROOT / "README.md"
    cek(readme.is_file(), "README.md marketplace ada")
    if readme.is_file():
        kata = len(re.findall(r"\w+", re.sub(r"```.*?```", "", readme.read_text(encoding="utf-8"),
                                             flags=re.S)))
        cek(kata >= 40, f"README marketplace minimal 40 kata ({kata})")


def periksa_tautan_lokal() -> None:
    """Tautan lokal di README harus menuju path yang ada; URL eksternal dilewati."""
    for readme in [ROOT / "README.md", *sorted(ROOT.glob("plugins/*/README.md"))]:
        if not readme.is_file():
            continue
        teks = re.sub(r"```.*?```", "", readme.read_text(encoding="utf-8"), flags=re.S)
        for target in re.findall(r"\]\(([^)\s]+)\)", teks):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = (readme.parent / target.split("#", 1)[0]).resolve()
            cek(path.exists(),
                f"{readme.relative_to(ROOT)} menautkan path yang ada: {target}")


def main() -> int:
    periksa_marketplace()
    periksa_tautan_lokal()
    for f in GAGAL:
        print(f"GAGAL {f}")
    print(f"{'LULUS' if not GAGAL else 'GAGAL'} — {len(GAGAL)} asersi gagal")
    return 1 if GAGAL else 0


if __name__ == "__main__":
    sys.exit(main())
