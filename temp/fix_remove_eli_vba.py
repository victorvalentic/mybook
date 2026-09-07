# -- coding: utf-8 --
# Correction: remove the wrong beat claiming Eli attends Victoria Ballet Academy
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

bad = '- Eli attends Victoria Ballet Academy, too \u2014 he and Salena Sarai attend the same school.'
assert bad in lines, 'beat not found'
lines.remove(bad)
with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: wrong beat removed')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old = ('they meet at Victoria Ballet Academy, which they attend together; Eli\u2019s sister Zendaya '
       'is one of Salena Sarai\u2019s girlfriends,')
new = ('they meet at Victoria Ballet Academy, where Eli\u2019s sister Zendaya is one of Salena '
       'Sarai\u2019s girlfriends,')
assert old in t, 'clause not found in next-gen'
t = t.replace(old, new)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: reverted')
