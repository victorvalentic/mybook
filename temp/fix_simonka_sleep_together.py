# -- coding: utf-8 --
# Correction: Simonka Káta and Argos sleep together — replace the "lies awake
# while Argos sleeps beside her" wording in profile + next-generation summary.
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    text = f.read()

old = ('- Simonka Káta can\u2019t sleep at all: she lies awake through her first night as a dog pet, '
       'while Argos sleeps beside her.')
new = ('- Simonka Káta and Argos sleep together in the kennel, but Simonka Káta can\u2019t sleep at all: '
       'she lies awake through her first night as a dog pet.')
assert old in text, 'old beat not found in profile'
text = text.replace(old, new)
with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
print('profile: beat corrected')

path2 = 'Mike and Terri Anne/key_next_generation.md'
with open(path2, encoding='utf-8') as f:
    text2 = f.read()
old2 = 'Simonka Káta can\u2019t sleep at all that night.'
new2 = 'Simonka Káta and Argos sleep together in the kennel, but Simonka Káta can\u2019t sleep at all that night.'
assert old2 in text2, 'old sentence not found in key_next_generation.md'
text2 = text2.replace(old2, new2)
with open(path2, 'w', encoding='utf-8') as f:
    f.write(text2)
print('next-generation: synced')
