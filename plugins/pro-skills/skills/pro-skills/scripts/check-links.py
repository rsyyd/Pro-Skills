#!/usr/bin/env python3
"""Periksa repo GitHub dan jalur install yang dirujuk di references/ dan SKILL.md.

Pakai: python3 scripts/check-links.py [folder-skill] [--json] [--no-paths]

Melaporkan repo yang 404 (hapus entrinya), yang dipindah (perbarui nama), dan
jalur install `--skill <nama>` atau `skills/<nama>` yang tidak ditemukan di repo
sumbernya. Permintaan yang kena batas laju (429) atau galat 5xx diulang dengan
jeda. Set GITHUB_TOKEN untuk batas API yang lebih longgar. Hanya memakai pustaka
standar; butuh akses ke github.com dan api.github.com.
"""
import glob, json, os, re, sys, time, urllib.error, urllib.request

args = [a for a in sys.argv[1:] if not a.startswith("--")]
AS_JSON = "--json" in sys.argv
CHECK_PATHS = "--no-paths" not in sys.argv
root = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REPO = r"[A-Za-z0-9][\w.-]*/[\w.-]*[A-Za-z0-9]"
found = {}      # repo -> {file}
path_refs = []  # (repo, nama-skill-atau-jalur, file)
cand_lines = []  # (baris, file) untuk pencocokan jalur setelah semua repo terkumpul


def add(repo, f):
    repo = repo.removesuffix(".git").strip("`.,;:)")
    if re.fullmatch(REPO, repo):
        found.setdefault(repo, set()).add(os.path.basename(f))
        return repo
    return None


files = glob.glob(os.path.join(root, "references", "*.md")) + [os.path.join(root, "SKILL.md")]
for f in files:
    text = open(f, encoding="utf-8").read()
    for m in re.finditer(r"github\.com/(" + REPO + ")", text):
        add(m.group(1), f)
    for m in re.finditer(r"(?:skills add|marketplace add|skill install)\s+(" + REPO + ")", text):
        add(m.group(1), f)
    for m in re.finditer(r"^#+ .*\((" + REPO + r")\)\s*$", text, re.M):
        add(m.group(1), f)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if "Sumber" in cells:
            col = cells.index("Sumber")
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                rc = [c.strip() for c in row.strip().strip("|").split("|")]
                if col < len(rc):
                    for part in rc[col].split(","):
                        add(re.sub(r"\s*\(.*$", "", part.strip()), f)
    cand_lines.extend((ln, os.path.basename(f)) for ln in lines)


for line, fname in cand_lines:
    names = [m.group(1) for m in re.finditer(r"--skill\s+([\w.-]+)", line)]
    names += [m.group(1) for m in re.finditer(r"(?<![\w/.-])(skills/[\w.-]+)", line)]
    if not names:
        continue
    repos = [r.removesuffix(".git") for r in re.findall(REPO, line)]
    repos = [r for r in repos if r in found]
    if not repos:
        continue
    for n in names:
        path_refs.append((repos[0], n, fname))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


opener = urllib.request.build_opener(NoRedirect)
TOKEN = os.environ.get("GITHUB_TOKEN")


def fetch(url, method="HEAD", api=False, retries=3):
    """Kembalikan (kode, header Location, isi). Ulangi pada 429 dan 5xx."""
    for attempt in range(retries):
        req = urllib.request.Request(url, method=method)
        req.add_header("User-Agent", "pro-skills-check-links")
        if api:
            req.add_header("Accept", "application/vnd.github+json")
            if TOKEN:
                req.add_header("Authorization", "Bearer " + TOKEN)
        try:
            r = opener.open(req, timeout=20)
            return r.status, "", (r.read().decode("utf-8", "replace") if method == "GET" else "")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                wait = int(e.headers.get("Retry-After", 0) or 0) or 2 ** (attempt + 1)
                time.sleep(min(wait, 30))
                continue
            return e.code, e.headers.get("Location", ""), ""
        except Exception as e:  # jaringan
            if attempt < retries - 1:
                time.sleep(2 ** (attempt + 1))
                continue
            return 0, str(e), ""


problems, warnings = [], []
alive = set()
for repo in sorted(found):
    code, loc, _ = fetch("https://github.com/" + repo)
    if code == 200:
        alive.add(repo)
        continue
    label = "PINDAH" if code in (301, 302, 308) else "TIDAK ADA" if code == 404 else "ERROR" if code == 0 else str(code)
    problems.append({"jenis": label, "repo": repo, "ke": loc, "di": sorted(found[repo])})

trees = {}


def raw_has(repo, rel):
    code, _, _ = fetch("https://raw.githubusercontent.com/%s/HEAD/%s" % (repo, rel))
    return code == 200


if CHECK_PATHS:
    for repo, name, fname in sorted(set(path_refs)):
        if repo not in alive:
            continue
        if repo not in trees:
            code, _, body = fetch("https://api.github.com/repos/%s/git/trees/HEAD?recursive=1" % repo, "GET", api=True)
            try:
                data = json.loads(body) if code == 200 else None
            except ValueError:
                data = None
            trees[repo] = data if data and not data.get("truncated") else None
        data = trees[repo]
        if data:
            paths = [e["path"] for e in data.get("tree", [])]
            if name.startswith("skills/"):
                ok = any(p.startswith(name + "/") for p in paths)
            else:
                ok = any(p.endswith("/" + name + "/SKILL.md") or p == name + "/SKILL.md" or p == "SKILL.md" for p in paths)
            if not ok:
                problems.append({"jenis": "JALUR TIDAK ADA", "repo": repo, "jalur": name, "di": fname})
            continue
        # API tidak tersedia (batas laju atau pohon terpotong): coba lokasi umum lewat raw
        cands = [name + "/SKILL.md"] if name.startswith("skills/") else [
            "skills/%s/SKILL.md" % name, "%s/SKILL.md" % name, ".claude/skills/%s/SKILL.md" % name, "SKILL.md"]
        if any(raw_has(repo, c) for c in cands):
            continue
        warnings.append({"jenis": "JALUR TIDAK TERVERIFIKASI (cek manual)", "repo": repo, "jalur": name, "di": fname})

if AS_JSON:
    print(json.dumps({"diperiksa": len(found), "masalah": problems, "peringatan": warnings}, ensure_ascii=False, indent=2))
else:
    for p in problems:
        extra = p.get("ke") or p.get("jalur") or ""
        print("%-22s %s %s (di %s)" % (p["jenis"], p["repo"], extra, p["di"] if isinstance(p["di"], str) else ", ".join(p["di"])))
    for w in warnings:
        print("PERINGATAN %-24s %s %s (di %s)" % (w["jenis"], w["repo"], w["jalur"], w["di"]))
    print("%d repo diperiksa, %d jalur dirujuk, %d masalah, %d peringatan" % (len(found), len(path_refs), len(problems), len(warnings)))
sys.exit(1 if problems else 0)
