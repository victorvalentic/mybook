# -- coding: utf-8 --
# Profile + next-gen: bite-to-activate pill detail; Salena Sarai section (Eli, Brisbane, four children)
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

bite = '- Simonka Káta is required to bite on the toothpaste pill to activate it.'
section = [
    '## Salena Sarai in Brisbane',
    '',
    '- Salena Sarai is living with Eli.',
    '- They are living in Brisbane and have four children.',
    '',
]

found1 = found2 = False
for i, line in enumerate(lines):
    if not found1 and 'another pill with toothpaste on it' in line:
        lines.insert(i + 1, bite); found1 = True; continue
    if not found2 and line.startswith('## Klárá Dvořáková Child-Protection Storyline'):
        for k, s in enumerate(section):
            lines.insert(i + k, s)
        found2 = True; continue
assert found1, 'toothpaste pill beat not found'
assert found2, 'Child-Protection heading not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: bite beat + Salena Sarai section inserted')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old1 = 'Holic gives Simonka Káta another pill with toothpaste on it, and gives her a bath with cold water.'
new1 = old1 + ' Simonka Káta is required to bite on the toothpaste pill to activate it.'
assert old1 in t; t = t.replace(old1, new1)
old2 = '- In the summer of Simonka Káta\u2019s twenty-third year \u2014 2093 \u2014 Palmer Peter and Salena Sarai are thirty-seven; they turn thirty-eight on July 1, 2093.'
new2 = old2 + '\n- Salena Sarai lives with Eli in Brisbane; they have four children.'
assert old2 in t; t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
