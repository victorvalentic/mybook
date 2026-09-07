# -- coding: utf-8 --
# Profile + next-gen: Salena Sarai and Zendaya are bisexual
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = '- Salena Sarai and Zendaya are bisexual.'

found = False
for i, line in enumerate(lines):
    if '- Zendaya is living in London.' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'London beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old2 = 'Eli and Zendaya are adopted twins, and Zendaya is living in London.'
new2 = old2 + ' Salena Sarai and Zendaya are bisexual.'
assert old2 in t, 'twins/London sentence not found'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
