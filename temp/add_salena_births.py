# -- coding: utf-8 --
# Profile + next-gen: grandfather naming, birth spacing, identical twins, birthdays
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- Aleksander Eli Junior is named after his grandfather Aleksander Romanova.',
    '- Salena Sarai and Eli have Aleksander Eli Junior when they are twenty-six and twenty-five; he is born on August 15, 2081.',
    '- Nineteen months later, they have Xana Dylan and Maddie Kendall \u2014 on March 15, 2083.',
    '- Xana Dylan and Maddie Kendall are identical twins.',
    '- Fifteen months after that, they have Kaylee Kennedy \u2014 the last child, born on June 15, 2084.',
]

found = False
for i, line in enumerate(lines):
    if 'The four children are Aleksander Eli Junior' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'children beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old2 = 'Xana Dylan, Maddie Kendall, and Kaylee Kennedy.'
new2 = ('Xana Dylan, Maddie Kendall, and Kaylee Kennedy. Aleksander Eli Junior is named after his '
        'grandfather Aleksander Romanova; he is born on August 15, 2081, when Salena Sarai is '
        'twenty-six and Eli is twenty-five. Nineteen months later \u2014 March 15, 2083 \u2014 they have '
        'Xana Dylan and Maddie Kendall, identical twins; fifteen months after that, on June 15, '
        '2084, Kaylee Kennedy \u2014 the last child.')
assert old2 in t, 'children sentence not found'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
