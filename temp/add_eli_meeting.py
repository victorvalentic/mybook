# -- coding: utf-8 --
# Profile + next-gen: Salena Sarai and Eli meet at Victoria Ballet Academy;
# record Eli's birthday (December 10, 2055)
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- Salena Sarai and Eli meet at Victoria Ballet Academy.',
    '- Eli is born on December 10, 2055 \u2014 he is twenty-five when Aleksander Eli Junior is born, and turns twenty-six on December 10, 2081.',
]

found = False
for i, line in enumerate(lines):
    if '- Salena Sarai is living with Eli.' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'living-with-Eli beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old2 = '- Salena Sarai lives with Eli in Brisbane; they have four children:'
new2 = ('- Salena Sarai lives with Eli in Brisbane; they meet at Victoria Ballet Academy. Eli is '
        'born on December 10, 2055 \u2014 twenty-five when Aleksander Eli Junior is born, turning '
        'twenty-six on December 10, 2081. They have four children:')
assert old2 in t, 'Salena bullet not found'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
