# -- coding: utf-8 --
# Profile + next-gen: Eli attended the academy too (correction); sleepovers ->
# Zendaya meets the relatives; Salena Sarai buys the farm for the practice.
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

out, done = [], {'attend': False, 'sleep': False, 'farm': False}
for line in lines:
    out.append(line)
    if not done['attend'] and '- Salena Sarai and Eli meet at Victoria Ballet Academy.' in line:
        out.append('- Eli attends Victoria Ballet Academy, too \u2014 he and Salena Sarai attend the same school.')
        done['attend'] = True
    elif not done['sleep'] and 'Eli\u2019s sister Zendaya is one of Salena Sarai\u2019s girlfriends' in line:
        out.append('- Salena Sarai and Zendaya have a lot of sleepovers, so Zendaya meets Salena Sarai\u2019s relatives.')
        done['sleep'] = True
    elif not done['farm'] and '- Eli opens a veterinary practice.' in line:
        out.append('- Salena Sarai buys a farm for Eli\u2019s practice, thirty minutes outside Brisbane.')
        done['farm'] = True
assert all(done.values()), f'anchors not all found: {done}'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('profile: three beats inserted')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    t = f.read()
r1o = 'they meet at Victoria Ballet Academy, where Eli\u2019s sister Zendaya is one of Salena Sarai\u2019s girlfriends;'
r1n = ('they meet at Victoria Ballet Academy, which they attend together; Eli\u2019s sister Zendaya '
       'is one of Salena Sarai\u2019s girlfriends, and Salena Sarai and Zendaya have a lot of '
       'sleepovers, so Zendaya meets Salena Sarai\u2019s relatives;')
r2o = 'Eli opens a veterinary practice.'
r2n = r2o + ' Salena Sarai buys a farm for the practice, thirty minutes outside Brisbane.'
for o, n in ((r1o, r1n), (r2o, r2n)):
    assert o in t, o[:40]
    t = t.replace(o, n)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(t)
print('next-generation: synced')
