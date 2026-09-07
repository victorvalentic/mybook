# -- coding: utf-8 --
# Profile + next-gen: Zendaya visits Eli; Salena Sarai visits both of them
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = '- Zendaya visits Eli, and then Salena Sarai visits both of them.'
anchor = '- Salena Sarai and Eli are friends in Australia, but Zendaya yells at them'

found = False
for i, line in enumerate(lines):
    if line.startswith(anchor):
        lines.insert(i, beat)
        found = True
        break
assert found, 'yelling beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted at line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old2 = 'They are friends in Australia first \u2014 Zendaya yells at them'
new2 = ('Zendaya visits Eli, and then Salena Sarai visits both of them. They are friends in '
        'Australia first \u2014 Zendaya yells at them')
assert old2 in t, 'friends sentence not found'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
