# -- coding: utf-8 --
# Profile file: add Simonka Káta's wanting-to-please-Holic beats (kennel scene)
path = 'Mike and Terri Anne Daughters /Patti Anne and Aleksander/profile.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

beats = [
    '- Simonka Káta wants to please Holic: alone in the kennel, what she feels is not fear but a focused need to do it right — how she holds herself, how quickly she comes when he calls, how neatly she eats from the bowls. Every small thing becomes a way of showing him that she is a good pet.',
    '- When Holic comes back to the kennel, Simonka Káta waits for his praise before anything else. Praise from Holic matters to her more than the collar, the kennel, or the bowls — and he notices that she is waiting for it.',
    '- This wanting-to-please is also what explains what comes later: when the club member\u2019s male dog pet comes over, her not stopping the breeding is a choice she makes for Holic, not something done to her — she has the right, and she chooses.',
]

found = False
for i, line in enumerate(lines):
    if 'the first with dog food, the second with water' in line:
        for k, b in enumerate(beats):
            lines.insert(i + 1 + k, b)
        found = True
        break
assert found, 'kennel/bowls beat not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
