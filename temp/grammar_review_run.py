# -- coding: utf-8 --
"""Full-corpus grammar review. Runs LanguageTool 5.9 (local) over every active
.md file, plus regex consistency checks. Writes temp/grammar_findings.json."""
import json, os, re, sys, unicodedata
from collections import Counter, defaultdict

import language_tool_python

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# ---- files to review: all .md except *.backup.md -----------------------------
files = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if not d.startswith('.')]
    for fn in sorted(filenames):
        if fn.endswith('.md') and not fn.endswith('.backup.md'):
            files.append(os.path.join(dirpath, fn))
files.sort()

# ---- whitelist: alphabetic tokens appearing >= 2 times in the corpus ---------
token_re = re.compile(r"[^\W\d_]+", re.UNICODE)
counter = Counter()
for path in files:
    with open(path, encoding='utf-8') as f:
        for tok in token_re.findall(f.read()):
            counter[tok] += 1
known = {t.lower() for t, n in counter.items() if n >= 2}

tool = language_tool_python.LanguageTool('en-US', language_tool_download_version='5.9')
tool.disabled_categories = ['STYLE', 'REDUNDANCY', 'TYPOGRAPHY']
# keep: TYPOS (spell), GRAMMAR, PUNCTUATION, CASING, CONFUSED_WORDS, MISC

findings = []
for path in files:
    rel = os.path.relpath(path, ROOT)
    with open(path, encoding='utf-8') as f:
        lines = f.read().split('\n')
    for lineno, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped or stripped.startswith('|---'):
            continue
        try:
            matches = tool.check(line)
        except Exception as e:
            print('LT error', rel, lineno, e, file=sys.stderr)
            continue
        for m in matches:
            cat = m.category.upper() if m.category else ''
            rule = m.rule_id or ''
            word = m.matched_text or ''
            # suppress spell-check hits on consistently-used names
            if rule == 'MORFOLOGIK_RULE_EN_US' or 'SPELL' in rule.upper():
                norm = re.sub(r"^[^\w]+|[^\w]+$", '', word).lower()
                base = norm.rstrip("s\u2019'")
                if norm in known or base in known:
                    continue
            findings.append({
                'file': rel, 'line': lineno, 'rule': rule, 'cat': cat,
                'msg': m.message, 'word': word,
                'repl': list(m.replacements)[:4],
                'ctx': (m.context or '')[:200],
            })
    print('done', rel, file=sys.stderr)
tool.close()

with open(os.path.join(ROOT, 'temp', 'grammar_findings.json'), 'w', encoding='utf-8') as f:
    json.dump(findings, f, ensure_ascii=False, indent=1)
print('total findings:', len(findings))
print(Counter(x['cat'] for x in findings).most_common())
print(Counter(x['rule'] for x in findings).most_common(25))
