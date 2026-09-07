# -- coding: utf-8 --
# key_next_generation.md: add fourth-generation section (Gamaliel Galvin and
# Klárka/Simonka + the Holic thread), after the Northern Ontario Cottage Trip
# section and before the Jessica Isabella and Emma section.
path = 'Mike and Terri Anne/key_next_generation.md'
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

section = [
    '### Next Generation: Gamaliel Galvin and Klárá Dvořáková’s Children',
    '',
    '- Gamaliel Galvin and Klárá Dvořáková have two daughters only: Klárka Pavlînka, born when Klárá Dvořáková is twenty-four, and Simonka Káta, born when Klárá Dvořáková is twenty-six. The family lives in Prague, where Gamaliel Galvin and Klárá Dvořáková start their own ballet academy: **Pražská baletní akademie** — the Prague Ballet Academy, in Czech.',
    '- Klárka Pavlînka works at the academy since she graduates — in the audition department, and as a junior ballet teacher. Her boyfriend is Raphael: they are about the same age — he is twenty-seven and she is twenty-five — and he is always welcome for dinner. Both daughters have Osteogenesis Imperfecta, like their mother, and take Fosamax Plus D and Actonel with Calcium.',
    '- Graduation school trips: Klárka Pavlînka’s class goes to Rome, and Simonka Káta’s class goes to Paris; each shares a hotel room with Gamaliel Galvin.',
    '- Simonka Káta is the younger daughter. She is twenty-three and attending Charles University — in Prague — for a Master’s in psychology. She wanted to be a child psychologist — but she changes her mind.',
    '- In the summer of Simonka Káta’s twenty-third year she meets Holic, a member of a dominant-and-submissive club whose members keep human dog pets. The scenes between them are depicted.',
    '- Second date: Holic sends his driver to pick Simonka Káta up. They have lunch, and he gives her a tour of his mansion, including a memorial room for his dead wolfdog — the walls full of photographs, and on the table the dog’s collar beside an urn with its ashes.',
    '- Holic asks Simonka Káta whether she wants to wear the dog collar. She says yes, and he tells her that a human dog pet must be undressed. She immediately gets undressed — first telling him that she takes Fosamax Plus D and Actonel with Calcium for her Osteogenesis Imperfecta, her pill box in her purse — and he puts the collar around her neck. She gets down on her knees. Holic walks out of the room without yelling, and she follows him on all fours. He shows her the kennel and the run — where she must sleep and do her exercises — puts her into the kennel, and sets two bowls inside: dog food, and water.',
    '- Simonka Káta wants to please Holic: alone in the kennel, what she feels is not fear but a focused need to do it right — how she holds herself, how quickly she comes when he calls, how neatly she eats from the bowls. When Holic comes back to the kennel, she waits for his praise before anything else. Praise from Holic matters to her more than the collar, the kennel, or the bowls — and he notices that she is waiting for it.',
    '- Another club member comes over to Holic’s mansion with his male dog pet, trained to breed any female dog pet. Simonka Káta has the right to stop the breeding — but she doesn’t stop it. Her not stopping it is a choice she makes for Holic, not something done to her.',
    '- Meanwhile, Klárka Pavlînka comes to the mansion looking for Simonka Káta — Gamaliel Galvin and Klárá Dvořáková think she is at Charles University, studying — and stays for dinner with Raphael, a traditional Czech barbecue. Klárka Pavlînka announces that she is pregnant, over a glass of sparkling water; she wanted to tell Simonka Káta first.',
    '',
]

found = False
for i, line in enumerate(lines):
    if line.startswith('### Next Generation: Jessica Isabella and Emma'):
        for k, s in enumerate(section):
            lines.insert(i + k, s)
        found = True
        break
assert found, 'Jessica Isabella and Emma section header not found'

with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('inserted before line', i + 1)
