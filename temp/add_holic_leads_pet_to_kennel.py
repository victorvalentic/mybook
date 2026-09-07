# -- coding: utf-8 --
# Profile file: Holic leads the male dog pet to the kennel; Simonka Káta waits at the gate
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = ('- Holic leads the male dog pet to the kennel, where Simonka Káta is waiting for the pet '
        'at the gate.')

found = False
for i, line in enumerate(lines):
    if 'another club member comes over to Holic' in line and 'with his male dog pet' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'club member arrival beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

# key_next_generation.md: sync the club-member bullet
path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text = f.read()

old = ('- Another club member comes over to Holic’s mansion with his male dog pet, trained to '
       'breed any female dog pet. Simonka Káta has the right to stop the breeding')
new = ('- Another club member comes over to Holic’s mansion with his male dog pet, trained to '
       'breed any female dog pet. Holic leads the male dog pet to the kennel, where Simonka '
       'Káta is waiting for the pet at the gate. Simonka Káta has the right to stop the breeding')
assert old in text, 'club member bullet not found in key_next_generation.md'
text = text.replace(old, new)

with open(path2, 'w', encoding='utf-8') as f:
    f.write(text)
print('next-generation: bullet synced')
