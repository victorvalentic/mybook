# -- coding: utf-8 --
# Profile + next-gen: friends in Australia; Zendaya's yell; dating from third year
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- Salena Sarai and Eli are friends in Australia, but Zendaya yells at them because she thinks they are a perfect couple.',
    '- Salena Sarai and Eli start dating in their third year.',
]

found = False
for i, line in enumerate(lines):
    if '- He is attending Saint Emily and Saint Jean de Brébeuf.' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'schools beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old2 = 'Salena Sarai and Eli are in a long-distance relationship while they attend universities in Australia:'
new2 = ('They are friends in Australia first \u2014 Zendaya yells at them because she thinks they '
        'are a perfect couple \u2014 and start dating in their third year. Salena Sarai and Eli are '
        'in a long-distance relationship while they attend universities in Australia:')
assert old2 in t, 'long-distance sentence not found'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
