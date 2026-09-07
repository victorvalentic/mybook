# -- coding: utf-8 --
# Profile file: Holic gives Simonka Káta her three pills (two OI meds + morning-after pill)
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = ('- Holic gives her three pills: Fosamax Plus D, Actonel with Calcium, '
        'and the morning-after pill.')

found = False
for i, line in enumerate(lines):
    if 'impressed that she slept with Argos' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'impressed beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = 'that he is impressed that she slept with Argos.'
new2 = (old2 + ' Holic gives her three pills: Fosamax Plus D, Actonel with Calcium, '
        'and the morning-after pill.')
assert old2 in text2, 'impressed sentence not found in key_next_generation.md'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
