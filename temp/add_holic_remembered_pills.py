# -- coding: utf-8 --
# Profile file: make explicit that Holic remembered her OI medicines from the collar scene
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = ('- The first two are Simonka Káta\u2019s Osteogenesis Imperfecta medicines: Holic remembered '
        'what she told him when he put the dog collar on her \u2014 that she takes Fosamax Plus D '
        'and Actonel with Calcium, and that her pill box is in her purse.')

found = False
for i, line in enumerate(lines):
    if 'Holic gives her three pills: Fosamax Plus D' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'three-pills beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = 'Holic gives her three pills: Fosamax Plus D, Actonel with Calcium, and the morning-after pill.'
new2 = (old2 + ' The first two are her Osteogenesis Imperfecta medicines \u2014 Holic remembered what '
        'Simonka Káta told him when he put the dog collar on her.')
assert old2 in text2, 'three-pills sentence not found in key_next_generation.md'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
