# -- coding: utf-8 --
# Profile file: new section — Palmer Peter in Saudi Arabia with his five wives
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

section = [
    '## Palmer Peter in Saudi Arabia',
    '',
    '- Palmer Peter lives in Saudi Arabia.',
    '- He has five wives: Aurora, Theadora, Addyson, Dakota, and Madison.',
    '',
]

found = False
for i, line in enumerate(lines):
    if line.startswith('## Klárá Dvořáková Child-Protection Storyline'):
        for k, s in enumerate(section):
            lines.insert(i + k, s)
        found = True
        break
assert found, 'Child-Protection Storyline heading not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: section inserted before line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = ('- Salena Sarai — Twin of Palmer Peter; child of Patti Anne and Aleksander Romanova; '
        'birthday July 1, 2055; born when Patti Anne is thirty-two and Gamaliel Galvin is twelve.')
assert old2 in text2, 'Salena Sarai bullet not found'
new2 = old2 + ('\n- Palmer Peter lives in Saudi Arabia and has five wives: Aurora, Theadora, '
               'Addyson, Dakota, and Madison.')
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: bullet added')
