# -- coding: utf-8 --
# Profile + next-gen: Eli's sister is Salena Sarai's girlfriend at the academy;
# Eli's schools (Saint Emily, Saint Jean de Brébeuf)
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

sister = '- Eli\u2019s sister is one of Salena Sarai\u2019s girlfriends at Victoria Ballet Academy.'
school = '- He is attending Saint Emily and Saint Jean de Brébeuf.'

f1 = f2 = False
for i, line in enumerate(lines):
    if not f1 and '- Salena Sarai and Eli meet at Victoria Ballet Academy.' in line:
        lines.insert(i + 1, sister); f1 = True; continue
    if not f2 and '- Eli is born on December 10, 2055' in line:
        lines.insert(i + 1, school); f2 = True; continue
assert f1, 'meeting beat not found'
assert f2, 'birthday beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('profile: both beats inserted')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
old2 = 'they meet at Victoria Ballet Academy.'
new2 = ('they meet at Victoria Ballet Academy, where Eli\u2019s sister is one of Salena Sarai\u2019s '
        'girlfriends; he himself is attending Saint Emily and Saint Jean de Brébeuf.')
assert old2 in t, 'meeting sentence not found'
t = t.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
