# -- coding: utf-8 --
# Profile + next-gen: adopted twins; Zendaya in London; vet practice; annual visits
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

out, done = [], {'twins': False, 'practice': False, 'visits': False}
for line in lines:
    out.append(line)
    if not done['twins'] and 'Eli\u2019s sister Zendaya is one of Salena Sarai\u2019s girlfriends' in line:
        out.append('- Eli and Zendaya are adopted twins.')
        out.append('- Zendaya is living in London.')
        done['twins'] = True
    elif not done['practice'] and '- Eli is attending the University of Queensland.' in line:
        out.append('- Eli opens a veterinary practice.')
        done['practice'] = True
    elif not done['visits'] and 'The children are attending **Northside Christian College**.' in line:
        out.append('- Patti Anne and Aleksander try to visit their children every year.')
        out.append('- Zendaya visits the children.')
        done['visits'] = True
assert all(done.values()), f'anchors not all found: {done}'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('profile: five beats inserted')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
r1o = 'he himself is attending Saint Emily and Saint Jean de Brébeuf.'
r1n = r1o + ' Eli and Zendaya are adopted twins, and Zendaya is living in London.'
r2o = 'and is attending the University of Queensland.'
r2n = r2o + ' Eli opens a veterinary practice.'
r3o = 'The children are attending **Northside Christian College**.'
r3n = r3o + ' Patti Anne and Aleksander try to visit their children every year, and Zendaya visits the children.'
for o, n in ((r1o, r1n), (r2o, r2n), (r3o, r3n)):
    assert o in t, o[:40]
    t = t.replace(o, n)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
