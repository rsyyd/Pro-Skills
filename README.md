# Pro Skills

Skill kerja untuk agent coding, dikemas sebagai marketplace plugin Claude dan bisa dipasang sebagai Agent
Skill biasa di OpenCode, Codex, Cursor, atau Claude Code.

Skill membaca permintaan untuk sinyal konteks, lalu mengarahkan ke modul referensi yang dibutuhkan tugas
itu saja: video dan motion, Remotion, aset 3D, tulisan, riset, dan checklist. Kode hanya alat menuju
deliverable, jadi panduannya mengikuti pekerjaan, bukan framework.

## Instalasi

### Marketplace plugin Claude Code

```bash
/plugin marketplace add rsyyd/Pro-Skills
/plugin install pro-skills@pro-skills
```

### OpenCode, Codex, Cursor, atau folder skills

```bash
git clone https://github.com/rsyyd/Pro-Skills.git
cp -r Pro-Skills/plugins/pro-skills/skills/pro-skills ~/.config/opencode/skills/pro-skills
```

Nama folder yang dipasang harus sama dengan `name` di frontmatter (`pro-skills`).

## Isi paket

| Bagian | Letak |
|---|---|
| Titik masuk dan tabel routing | [`SKILL.md`](plugins/pro-skills/skills/pro-skills/SKILL.md) |
| Routing konteks lebih rinci | [`references/00-context-routing.md`](plugins/pro-skills/skills/pro-skills/references/00-context-routing.md) |
| Modul domain | [`references/`](plugins/pro-skills/skills/pro-skills/references/) |
| Skrip | [`scripts/`](plugins/pro-skills/skills/pro-skills/scripts/) |
| Riwayat versi | [`CHANGELOG.md`](plugins/pro-skills/skills/pro-skills/CHANGELOG.md) |

## Validasi

```bash
python3 tests/check_marketplace.py

cd plugins/pro-skills/skills/pro-skills
python3 scripts/validate.py .
python3 scripts/check-links.py   # butuh jaringan
```

## Lisensi

MIT, Copyright 2026 rsyyd — lihat [`LICENSE`](LICENSE).
