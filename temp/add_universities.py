# -- coding: utf-8 --
# Profile + next-gen: long-distance relationship at Australian universities; UWA; vet goal
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- Salena Sarai and Eli are in a long-distance relationship while they attend universities in Australia.',
    '- Salena Sarai is attending the University of Western Australia.',
    '- Eli wants to be a veterinarian.',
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
old2 = 'he himself is attending Saint Emily and Saint Jean de Brébeuf.'
new2 = (old2 + ' Salena Sarai and Eli are in a long-distance relationship while they attend '
        'universities in Australia: she is attending the University of Western Australia, and '
        'Eli wants to be a veterinarian.')
assert old2 in t, 'schools clause not found'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
