# -- coding: utf-8 --
# Profile file: Palmer Peter is a Muslim — he changes his religion at nineteen
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat = '- He is a Muslim. When he is nineteen, he changes his religion.'

found = False
for i, line in enumerate(lines):
    if 'He has five wives: Aurora, Theadora, Addyson, Dakota, and Madison.' in line:
        lines.insert(i + 1, beat)
        found = True
        break
assert found, 'five-wives beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: inserted after line', i + 1)

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = ('- Palmer Peter lives in Saudi Arabia and has five wives: Aurora, Theadora, '
        'Addyson, Dakota, and Madison.')
assert old2 in text2, 'Saudi Arabia bullet not found'
new2 = old2 + '\n- He is a Muslim. When he is nineteen, he changes his religion.'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
