# -- coding: utf-8 --
"""Curate LanguageTool findings into a trustworthy fix list + review doc."""
import json, os, re, csv
from collections import Counter, defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
F = json.load(open(os.path.join(ROOT, 'temp', 'grammar_findings.json'), encoding='utf-8'))
by = defaultdict(list)
for x in F:
    by[x['rule']].append(x)

def short(f):
    return f.replace('Mike and Terri Anne Daughters /', 'Daughters/').replace('Mike and Terri Anne/', 'Master/')

# ---- high-confidence real fixes ------------------------------------------------
real = []          # (file, line, kind, bad, good)
def add(rule, goodfn=None, kind=None):
    for x in by[rule]:
        good = goodfn(x) if goodfn else (x['repl'][0] if x['repl'] else '')
        real.append((x['file'], x['line'], kind or rule, x['word'], good))

# 1) lowercase pronoun i -> I
add('I_LOWERCASE', lambda x: 'I', 'lowercase-i')
# 2) broken contractions Don'T -> don't
CONTRA = {'don’t':"don't",'didn’t':"didn't",'isn’t':"isn't",'wasn’t':"wasn't",
          'hadn’t':"hadn't",'won’t':"won't",'can’t':"can't",'doesn’t':"doesn't",
          'don’T':"don't",'didn’T':"didn't",'isn’T':"isn't",'wasn’T':"wasn't",
          'hadn’T':"hadn't",'won’T':"won't",'can’T':"can't",'doesn’T':"doesn't"}
# 3) proper-noun casing
add('EN_SPECIFIC_CASE', lambda x: x['repl'][0] if x['repl'] else x['word'], 'proper-noun-case')
# 4) holiday / misc capitalization
add('CAPITALIZATION', lambda x: x['repl'][0] if x['repl'] else x['word'], 'capitalization')
# 5) acronyms + one-offs via explicit table
EXPLICIT = [
    ('Ob-Gyn', 'OB-GYN', 'acronym'),
    ('Gp', 'GP', 'acronym'),
    ('Bmi', 'BMI', 'acronym'),
    ('Tias', 'TIAS', 'acronym'),
    ('it department', 'IT department', 'acronym'),
    ('post-partum', 'postpartum', 'spelling-standard'),
    ('crepe', 'crêpe', 'diacritic-optional'),
    ('Glace', 'Glacé', 'diacritic-optional'),
]
# gather counts for explicit tokens from findings + raw file scan
files = []
for dp, dn, fns in os.walk(ROOT):
    dn[:] = [d for d in dn if not d.startswith('.')]
    for fn in fns:
        if fn.endswith('.md') and not fn.endswith('.backup.md'):
            files.append(os.path.join(dp, fn))

explicit_counts = {}
for bad, good, kind in EXPLICIT:
    n = 0; where = []
    rx = re.compile(re.escape(bad))
    for f in files:
        c = len(rx.findall(open(f, encoding='utf-8').read()))
        if c:
            n += c; where.append((short(os.path.relpath(f, ROOT)), c))
    explicit_counts[bad] = (good, kind, n, where)

# ---- write machine-readable CSV of high-confidence fixes -----------------------
csv_path = os.path.join(ROOT, 'temp', 'grammar_fixes.csv')
with open(csv_path, 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow(['file', 'line', 'kind', 'find', 'replace_with'])
    for f, ln, kind, bad, good in sorted(real, key=lambda r: (r[0], r[1])):
        w.writerow([short(f), ln, kind, bad, good])

# ---- stats for the doc ---------------------------------------------------------
low_by_file = Counter(short(x['file']) for x in by['I_LOWERCASE'])
pn = Counter(x['word'] for x in by['EN_SPECIFIC_CASE'])
contra_total = 0
contra_where = Counter()
rx_c = re.compile(r"\b\w+(?:n’T|n'T|’T|'T)\b")
for f in files:
    rel = short(os.path.relpath(f, ROOT))
    ms = rx_c.findall(open(f, encoding='utf-8').read())
    if ms:
        contra_total += len(ms); contra_where[rel] = len(ms)

print("CSV rows:", len(real))
print("lowercase-i:", sum(low_by_file.values()))
print("contractions:", contra_total, dict(contra_where))
print("proper-noun-case:", sum(pn.values()), dict(pn))
for bad,(good,kind,n,where) in explicit_counts.items():
    print(f"  {bad} -> {good}: {n}")
# dump stats json for the doc builder
json.dump({
  'low_by_file': dict(low_by_file),
  'pn': dict(pn),
  'contra_total': contra_total, 'contra_where': dict(contra_where),
  'explicit': {k: {'good':v[0],'kind':v[1],'n':v[2],'where':v[3]} for k,v in explicit_counts.items()},
  'n_real_csv': len(real),
}, open(os.path.join(ROOT,'temp','grammar_stats.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
