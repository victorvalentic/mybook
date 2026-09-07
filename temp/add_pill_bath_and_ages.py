# -- coding: utf-8 --
# Profile + next-gen: fourth pill with toothpaste + cold-water bath;
# record Palmer Peter and Salena Sarai's ages during the Holic summer (2093).
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beat1 = ('- Holic gives Simonka Káta another pill with toothpaste on it, and gives her a bath '
         'with cold water.')
beat2 = ('- In the summer of Simonka Káta\u2019s twenty-third year \u2014 the summer of 2093, when the '
         'Holic story happens \u2014 Palmer Peter and Salena Sarai are thirty-seven years old; they '
         'turn thirty-eight on July 1, 2093.')

found1 = found2 = False
for i, line in enumerate(lines):
    if not found1 and 'that her pill box is in her purse' in line:
        lines.insert(i + 1, beat1); found1 = True; continue
    if not found2 and '- He is a Muslim. When he is nineteen, he changes his religion.' in line:
        lines.insert(i + 1, beat2); found2 = True; continue
assert found1, 'remembered-medicines beat not found'
assert found2, 'muslim beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: both beats inserted')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old1 = 'Holic remembered what Simonka Káta told him when he put the dog collar on her.'
new1 = (old1 + ' Holic gives Simonka Káta another pill with toothpaste on it, and gives her '
        'a bath with cold water.')
assert old1 in t; t = t.replace(old1, new1)
old2 = '- He is a Muslim. When he is nineteen, he changes his religion.'
new2 = (old2 + '\n- In the summer of Simonka Káta\u2019s twenty-third year \u2014 2093 \u2014 Palmer Peter '
        'and Salena Sarai are thirty-seven; they turn thirty-eight on July 1, 2093.')
assert old2 in t; t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
