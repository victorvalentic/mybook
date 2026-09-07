# -- coding: utf-8 --
# Profile file: the study-group cover, and Simonka Káta thinking about Argos
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = ('- Simonka Káta tells Gamaliel Galvin and Klárá Dvořáková that she had a study group, '
        'which went until ten o\u2019clock \u2014 and she is thinking about Argos.')

found = False
for i, line in enumerate(lines):
    if 'they thought Simonka Káta was studying at Charles University' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'dinner search beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = 'they thought Simonka Káta was studying at Charles University.'
new2 = (old2 + ' Simonka Káta tells them that she had a study group, which went until ten '
        'o\u2019clock \u2014 and she is thinking about Argos.')
assert old2 in text2, 'search sentence not found in key_next_generation.md'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
