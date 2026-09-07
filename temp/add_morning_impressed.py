# -- coding: utf-8 --
# Profile file: morning beat — Argos leaves; Holic is impressed she slept with him
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = ('- In the morning, after Argos leaves Holic\u2019s mansion, Simonka Káta eats her dog food, '
        'and Holic tells her that he is impressed that she slept with Argos.')

found = False
for i, line in enumerate(lines):
    if 'she settles against Argos in the kennel' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'sleep beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = 'Simonka Káta can\u2019t sleep at all at first, but then she settles against Argos, and they sleep together.'
new2 = (old2 + ' The next morning, after Argos leaves, Holic tells Simonka Káta \u2014 while she eats '
        'her dog food \u2014 that he is impressed that she slept with Argos.')
assert old2 in text2, 'sleep sentence not found in key_next_generation.md'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
