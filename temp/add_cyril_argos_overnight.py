# -- coding: utf-8 --
# Profile file: name the other owner (Cyril) and his male dog pet (Argos);
# Cyril lets Argos stay the night with Simonka Káta.
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- The other owner\u2019s name is Cyril, and his male dog pet\u2019s name is Argos.',
    '- Cyril lets Argos stay the night with Simonka Káta: the male dog pet sleeps in the kennel with her, and Simonka Káta spends her first night as a dog pet with Argos.',
]

found = False
for i, line in enumerate(lines):
    if 'trained to breed any female dog pet' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'breeding beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

# key_next_generation.md: sync the club-member bullet
path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text = f.read()

old = 'Her not stopping it is a choice she makes for Holic, not something done to her.'
new = ('Her not stopping it is a choice she makes for Holic, not something done to her. '
       'The club member is Cyril, and his male dog pet is Argos; Cyril lets Argos stay the '
       'night with Simonka Káta, sleeping in the kennel with her.')
assert old in text, 'club member bullet not found in key_next_generation.md'
text = text.replace(old, new)

with open(path2, 'w', encoding='utf-8') as f:
    f.write(text)
print('next-generation: bullet synced')
