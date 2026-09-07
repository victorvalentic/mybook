# -- coding: utf-8 --
# Profile file: Simonka Káta declines staying tonight — dinner with her parents
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = ('- Simonka Káta tells Holic that she doesn\u2019t want to stay for tonight because she has '
        'an invitation to dinner with Gamaliel Galvin and Klárá Dvořáková.')

found = False
for i, line in enumerate(lines):
    if 'another pet will arrive later' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'warning beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = 'and warns her that if she stays, another pet will arrive later.'
new2 = (old2 + ' Simonka Káta tells Holic that she doesn\u2019t want to stay for tonight \u2014 she has '
        'an invitation to dinner with Gamaliel Galvin and Klárá Dvořáková.')
assert old2 in text2, 'warning sentence not found in key_next_generation.md'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
