# -- coding: utf-8 --
# Profile + next-gen: Zendaya attends the academy with Salena Sarai; Eli does not attend
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- Zendaya attends Victoria Ballet Academy with Salena Sarai.',
    '- Eli doesn\u2019t attend the academy \u2014 he is only there because of his sister.',
]

found = False
for i, line in enumerate(lines):
    if 'Eli\u2019s sister Zendaya is one of Salena Sarai\u2019s girlfriends' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'sister beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old2 = ('where Eli\u2019s sister Zendaya is one of Salena Sarai\u2019s girlfriends, and Salena Sarai '
        'and Zendaya have a lot of sleepovers,')
new2 = ('where Eli\u2019s sister Zendaya is one of Salena Sarai\u2019s girlfriends and attends the '
        'academy with her \u2014 Eli doesn\u2019t attend and is only there because of his sister; and '
        'Salena Sarai and Zendaya have a lot of sleepovers,')
assert old2 in t, 'clause not found in next-gen'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
