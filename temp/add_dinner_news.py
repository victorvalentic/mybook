# -- coding: utf-8 --
# Profile file: at dinner, the parents tell Simonka Káta the pregnancy news
# and about Klárka Pavlînka's shopping search.
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- At dinner, Gamaliel Galvin and Klárá Dvořáková tell Simonka Káta the news: Klárka Pavlînka is pregnant.',
    '- They also tell her that Klárka Pavlînka came looking for her to take her shopping in Jewish Town \u2014 they thought Simonka Káta was studying at Charles University.',
]

found = False
for i, line in enumerate(lines):
    if 'an invitation to dinner with Gamaliel Galvin and Klárá Dvořáková' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'declining beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = 'she has an invitation to dinner with Gamaliel Galvin and Klárá Dvořáková.'
new2 = (old2 + ' At dinner, Gamaliel Galvin and Klárá Dvořáková tell her the news of Klárka '
        'Pavlînka\u2019s pregnancy, and that Klárka Pavlînka came looking for her to take her '
        'shopping in Jewish Town \u2014 they thought Simonka Káta was studying at Charles University.')
assert old2 in text2, 'declining sentence not found in key_next_generation.md'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
