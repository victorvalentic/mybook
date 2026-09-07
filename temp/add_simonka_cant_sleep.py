# -- coding: utf-8 --
# Profile file: Simonka Káta can't sleep at all on her first night in the kennel
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = ('- Simonka Káta can\u2019t sleep at all: she lies awake through her first night as a dog pet, '
        'while Argos sleeps beside her.')

found = False
for i, line in enumerate(lines):
    if 'spends her first night as a dog pet with Argos' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'stay-the-night beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

# key_next_generation.md: sync
path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text = f.read()

old = 'Cyril lets Argos stay the night with Simonka Káta, sleeping in the kennel with her.'
new = ('Cyril lets Argos stay the night with Simonka Káta, sleeping in the kennel with her. '
       'Simonka Káta can\u2019t sleep at all that night.')
assert old in text, 'Cyril/Argos sentence not found in key_next_generation.md'
text = text.replace(old, new)

with open(path2, 'w', encoding='utf-8') as f:
    f.write(text)
print('next-generation: synced')
