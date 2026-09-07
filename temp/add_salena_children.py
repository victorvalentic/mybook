# -- coding: utf-8 --
# Profile + next-gen: Salena Sarai and Eli's four children; no marriage; school
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- The four children are Aleksander Eli Junior, Xana Dylan, Maddie Kendall, and Kaylee Kennedy.',
    '- Salena Sarai and Eli aren\u2019t getting married.',
    '- The children are attending **Northside Christian College**.',
]

found = False
for i, line in enumerate(lines):
    if 'They are living in Brisbane and have four children.' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'Brisbane beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old2 = '- Salena Sarai lives with Eli in Brisbane; they have four children.'
new2 = ('- Salena Sarai lives with Eli in Brisbane; they have four children: Aleksander Eli Junior, '
        'Xana Dylan, Maddie Kendall, and Kaylee Kennedy. Salena Sarai and Eli aren\u2019t getting '
        'married. The children are attending **Northside Christian College**.')
assert old2 in t, 'Salena bullet not found'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
