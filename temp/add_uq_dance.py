# -- coding: utf-8 --
# Profile + next-gen: Eli at the University of Queensland; Salena Sarai studies dance at UWA
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    t = f.read()

old1 = '- Salena Sarai is attending the University of Western Australia.'
new1 = '- Salena Sarai is attending the University of Western Australia, where she studies dance.'
assert old1 in t, 'UWA beat not found'
t = t.replace(old1, new1)

old2 = '- Eli wants to be a veterinarian.'
new2 = '- Eli wants to be a veterinarian.\n- Eli is attending the University of Queensland.'
assert old2 in t, 'vet goal beat not found'
t = t.replace(old2, new2)

with open(path, 'w', encoding='utf-8') as f:
    f.write(t)
print('profile: updated')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t2 = f.read()
old3 = ('she is attending the University of Western Australia, and Eli wants to be a '
        'veterinarian.')
new3 = ('she is attending the University of Western Australia, where she studies dance; Eli wants '
        'to be a veterinarian and is attending the University of Queensland.')
assert old3 in t2, 'university sentence not found in next-gen'
t2 = t2.replace(old3, new3)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t2)
print('next-generation: synced')
