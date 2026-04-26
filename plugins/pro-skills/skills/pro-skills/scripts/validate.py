#!/usr/bin/env python3
"""Validasi struktur paket pro-skills tanpa jaringan.

Pakai: python3 scripts/validate.py [folder-skill]
Memeriksa: panjang description dan SKILL.md, versi frontmatter sama dengan entri
CHANGELOG teratas, semua modul yang dirujuk SKILL.md ada dan sebaliknya, setiap
modul punya "Terakhir ditinjau", nomor bagian di modul tidak ganda atau loncat,
dan rujukan `references/...` di seluruh paket menuju file yang ada.
Keluar dengan kode 1 bila ada galat.
"""
import glob, os, re, sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
errors, notes = [], []
rd = lambda p: open(os.path.join(root, p), encoding="utf-8").read()

skill = rd("SKILL.md")
fm = re.match(r"---\n(.*?)\n---\n", skill, re.S)
if not fm:
    errors.append("SKILL.md tanpa frontmatter")
    fm_text = ""
else:
    fm_text = fm.group(1)

try:
    import yaml
    parsed = yaml.safe_load(fm_text)
    if not isinstance(parsed, dict):
        errors.append("frontmatter bukan YAML mapping")
except ImportError:
    notes.append("PyYAML tidak ada, parsing YAML dilewati")
except Exception as e:
    errors.append("frontmatter bukan YAML valid: %s" % str(e).splitlines()[0])

desc = re.search(r"^description: (.*)$", fm_text, re.M)
if not desc:
    errors.append("description tidak ada")
elif len(desc.group(1)) > 1024:
    errors.append("description %d karakter (maks 1024)" % len(desc.group(1)))
else:
    notes.append("description %d dari 1024 karakter" % len(desc.group(1)))

comp = re.search(r"^compatibility: (.*)$", fm_text, re.M)
if comp and len(comp.group(1)) > 500:
    errors.append("compatibility lebih dari 500 karakter")

n = len(skill.splitlines())
if n >= 500:
    errors.append("SKILL.md %d baris (disarankan di bawah 500)" % n)
else:
    notes.append("SKILL.md %d baris" % n)

ver = re.search(r'^\s+version: "?([\d.]+)"?', fm_text, re.M)
log = re.search(r"^## ([\d.]+) - ", rd("CHANGELOG.md"), re.M)
if not ver or not log:
    errors.append("versi atau entri CHANGELOG tidak terbaca")
elif ver.group(1) != log.group(1):
    errors.append("versi frontmatter %s berbeda dari CHANGELOG teratas %s" % (ver.group(1), log.group(1)))
else:
    notes.append("versi %s sinkron dengan CHANGELOG" % ver.group(1))

refs_on_disk = sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, "references", "*.md")))
mentioned = set(re.findall(r"references/(\d{2}[a-z]?-[\w-]+\.md)", skill))
for m in sorted(mentioned - set(refs_on_disk)):
    errors.append("SKILL.md merujuk %s yang tidak ada" % m)
for m in sorted(set(refs_on_disk) - mentioned):
    # 03a, 03b dan 00 boleh hanya dirujuk lewat SKILL.md secara langsung; tetap wajib disebut
    errors.append("references/%s tidak dirujuk dari SKILL.md" % m)

all_files = [os.path.join("references", f) for f in refs_on_disk] + ["SKILL.md"]
for f in all_files:
    text = rd(f)
    for m in set(re.findall(r"`(?:references/)?(\d{2}[a-z]?-[\w-]+\.md)`", text)):
        if m not in refs_on_disk:
            errors.append("%s merujuk %s yang tidak ada" % (f, m))
    if f.startswith("references") and "Terakhir ditinjau:" not in text:
        errors.append("%s tanpa baris 'Terakhir ditinjau'" % f)
    nums = [int(x) for x in re.findall(r"^## (\d+)\. ", text, re.M)]
    if nums and nums not in (list(range(1, len(nums) + 1)), list(range(0, len(nums)))):
        errors.append("%s: nomor bagian tidak berurutan %s" % (f, nums))

import hashlib
for line in rd("vendor/SHA256SUMS").splitlines():
    digest, name = line.split("  ", 1)
    path = os.path.join(root, "vendor", name)
    if not os.path.isfile(path) or hashlib.sha256(open(path, "rb").read()).hexdigest() != digest:
        errors.append("vendor/%s hilang atau berubah" % name)

if not os.path.isdir(os.path.join(root, "scripts")):
    errors.append("folder scripts tidak ada")

for x in notes:
    print("ok   ", x)
for e in errors:
    print("GALAT", e)
print("%d galat" % len(errors))
sys.exit(1 if errors else 0)
