# -- coding: utf-8 --
# Profile file: Holic invites Simonka Káta to stay another day and night,
# and warns her another pet will arrive later if she stays.
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- Holic asks Simonka Káta whether she wants to stay at his mansion for another day and night.',
    '- Holic warns Simonka Káta that if she stays, another pet will arrive later.',
]

found = False
for i, line in enumerate(lines):
    if 'that her pill box is in her purse' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'remembered-medicines beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = 'Holic remembered what Simonka Káta told him when he put the dog collar on her.'
new2 = (old2 + ' Holic asks Simonka Káta whether she wants to stay for another day and night, '
        'and warns her that if she stays, another pet will arrive later.')
assert old2 in text2, 'remembered-medicines sentence not found in key_next_generation.md'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
