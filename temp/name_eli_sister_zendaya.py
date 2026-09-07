# -- coding: utf-8 --
# Profile + next-gen: name Eli's sister Zendaya
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    t = f.read()
old = '- Eli\u2019s sister is one of Salena Sarai\u2019s girlfriends at Victoria Ballet Academy.'
new = '- Eli\u2019s sister Zendaya is one of Salena Sarai\u2019s girlfriends at Victoria Ballet Academy.'
assert old in t, 'sister beat not found'
t = t.replace(old, new)
with open(path, 'w', encoding='utf-8') as f:
    f.write(t)
print('profile: sister named')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t2 = f.read()
old2 = 'where Eli\u2019s sister is one of Salena Sarai\u2019s girlfriends'
new2 = 'where Eli\u2019s sister Zendaya is one of Salena Sarai\u2019s girlfriends'
assert old2 in t2, 'sister clause not found in next-gen'
t2 = t2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t2)
print('next-generation: synced')
