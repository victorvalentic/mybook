# Grammar Review — Full Corpus

Review date: September 2, 2026
Scope: every active `.md` file in the book (8 master files, 10 daughter profiles, 5 working files in `temp/`). The two `*.backup.md` archives and the Python scripts were excluded as archival/non-prose.
Method: full-corpus pass with LanguageTool (en-US) plus manual verification of every finding category against its context. False positives were removed before writing this list — see the "Rejected" section so you can trust what remains.

Companion files:
- `temp/grammar_fixes.csv` — machine-readable list of the per-location fixes (356 rows: file, line, kind, find, replace)
- `temp/grammar_findings.json` — the complete raw tool output, kept for reference

---

## Section 1 — Definite fixes

These are clear errors. Grouped so you can approve a whole group at once.

### 1.1 Lowercase "i" → "I" — 205 occurrences

The pronoun "i" should be capitalized "I" everywhere. By file:

| File | Count |
|---|---:|
| Daughters/Kiley Rose and Julia/Brandi Jessica and Jamal/profile.md | 45 |
| Daughters/Jessica Isabella and Emma/profile.md | 42 |
| Master/key_story_timeline.md | 32 |
| Master/key_cast_and_family.md | 27 |
| Daughters/Kiley Rose and Julia/profile.md | 24 |
| Daughters/Rachel Darcy and Antoine/profile.md | 16 |
| Master/key_continuity_facts.md | 7 |
| Daughters/Kiley Rose and Julia/Pandora Paige and Bassem/profile.md | 6 |
| Master/key_next_generation.md | 2 |
| Master/key_summary_and_open_questions.md | 2 |
| Master/key_corporate_and_conflicts.md | 1 |
| temp/french_woods_electives_worksheet.md | 1 |

Examples: "Stoicism i imposed on a sixteen-year-old", "the words i recommended", "the question i asked".

One nuance to decide: a handful sit inside quoted speech fragments — e.g. *not "i told you," not "why Didn'T you call sooner."* If the lowercase there is deliberate (casual voice of the quoted line), keep those and fix the rest; otherwise fix all 205.

### 1.2 Broken contractions — 24 occurrences

Contractions with a capitalized T after the apostrophe: **Don'T, Didn'T, Isn'T, Wasn'T, Hadn'T, Won'T** → **don't, didn't, isn't, wasn't, hadn't, won't**.

| File | Count | Lines |
|---|---:|---|
| Master/key_cast_and_family.md | 7 | 83 |
| Master/key_story_timeline.md | 7 | 558 |
| Daughters/…/Brandi Jessica and Jamal/profile.md | 5 | 62, 99, 360, 435 |
| Daughters/Kiley Rose and Julia/profile.md | 2 | 102, 403 |
| Daughters/Jessica Isabella and Emma/profile.md | 1 | 474 |
| Daughters/…/Pandora Paige and Bassem/profile.md | 1 | 178 |
| Daughters/Rachel Darcy and Antoine/profile.md | 1 | 293 |

Example: *in the summer holidays because she Wasn'T in school* → *because she wasn't in school*.

### 1.3 Acronyms — 42 occurrences

| Find | Fix | Count | Where |
|---|---|---:|---|
| Ob-Gyn | OB-GYN | 28 | continuity (6), corporate (5), timeline (5), cast (4), outline (3), editorial review (2), daughter profiles (3) |
| it department | IT department | 9 | cast (3), corporate (2), continuity, timeline, outline, editorial review |
| Gp | GP | 1 | Master/key_cast_and_family.md:404 ("they take the triplets to the Gp") |
| Bmi | BMI | 1 | Daughters/Rachel Darcy and Antoine/profile.md:109 |
| Tias | TIAS | 1 | Daughters/Rachel Darcy and Antoine/profile.md:175 ("signed 1983, Tias 91-517") |
| Sti / Hiv / Sus | STI / HIV / SUS | 3 | Daughters/Jessica Isabella and Emma/profile.md:76 (the Lei do Minuto Seguinte line; "Sus" = Brazil's Sistema Único de Saúde) |
| Afp-led | AFP-led | 1 | Daughters/Rachel Darcy and Antoine/profile.md:352 (Australian Federal Police) |
| Unesco | UNESCO | 1 | temp/vacation_concepts.md:398 |

### 1.4 Proper-noun capitalization — 83 occurrences

| Find | Fix | Count |
|---|---|---:|
| Cn Tower | CN Tower | 16 |
| thunder Bay | Thunder Bay | 13 |
| saint Petersburg | Saint Petersburg | 13 |
| western Australia | Western Australia | 9 |
| glacier Bay | Glacier Bay | 6 |
| upper east side / Upper east Side | Upper East Side | 6 |
| lake superior | Lake Superior | 4 |
| new England | New England | 3 |
| central park | Central Park | 2 |
| new Brunswick | New Brunswick | 1 |

Borderline — your call: *southern hemisphere* (4; lowercase is acceptable), *Catholic church* (4; capitalize "Church" when naming the institution), *mountain view* (1; fix only if it's the city).

Also in the resort section: *castaway Family Beach* → **Castaway Family Beach**, *serenity Bay* → **Serenity Bay** (they're proper names of beaches).

### 1.5 Holidays — 56 occurrences

**father's day → Father's Day**, **mother's day → Mother's Day** (Jessica Isabella profile 22, cast 17, timeline 17). This includes the section header "### Father's day — Samira Chaka and Sahara Hannan…" and mid-sentence uses like "every mother's day Emma Celebrates her mother" — where "Celebrates" should also lose its capital (see 1.7).

### 1.6 One-off corrections

| File:line | Find | Fix |
|---|---|---|
| Daughters/Jessica Isabella and Emma/profile.md:1010 | "the granddaughter of a us billionaire" | "a **US** billionaire" |
| Master/key_cast_and_family.md:83 + timeline:558 | "Nothing in the 2051 scene **May** anticipate that" | "…scene **may** anticipate that" (the verb is correct; the stray capital M is the error) |
| Daughters/Patti Anne and Aleksander/profile.md:35 | "she was dressed and wearing a **bip** when she was turning her clay wheel" | likely "**bib**" — please confirm the intended word |
| Daughters/…/Brandi Jessica and Jamal/profile.md:312 (+cast:83, timeline:558) | "the book should not stretch them**..**" | single period |

### 1.7 Random mid-word capitals (editing artifacts)

Scattered words are capitalized mid-sentence where they shouldn't be: "every mother's day Emma **Celebrates** her mother" (Jessica profile:736, cast, timeline), "He points before he **Celebrates**" (Rachel Darcy:844), "i am not **Fixing** it", "a coincidence in a lobby Isn'T **Engineering**", "staying inside at **Recess**", "the Australian centre to **Counter** child exploitation" (the real name is the Australian **C**entre to **C**ounter **C**hild **E**xploitation — so here the *other* words need capitals, not this one), "**Busiest** Alaska Homeport". A full inventory needs a human eye; these are the confirmed examples.

### 1.8 Spelling standardization within a word

**post-partum → postpartum** — 7 occurrences (continuity 1, cast 2, timeline 2, Jessica profile 2, including "four-months-post-partum"). Standard medical spelling is unhyphenated.

---

## Section 2 — Consistency decisions (not errors — pick a standard)

### 2.1 British vs American spelling — the corpus mixes both

- **-ise verbs**: apologise, summarise, editorialise, Pathologise, Generalising, scandalised, sexualise/sexualising, Materialises, characterisation, Hospitalisation, incentivise, analyse/analysed, authorise, revictimisation/revictimised — alongside **-ize** forms (238 occurrences: recognize, organized, …)
- **-our nouns**: favourite, honour, behaviour, colour (140) alongside **-or** forms (58: honor, color, favor, …)

Both standards are valid in Canada, but one book should use one. Recommended for a Canadian setting (Canadian Press style): **-ize verbs** (organize, apologize, analyse→analyze is the exception many Canadian style guides keep as -yze) and **-our nouns** (favourite, honour). Whichever you pick, I can normalize mechanically.

### 2.2 Apostrophe style

3,183 curly apostrophes (') vs 906 straight ('). Recommend standardizing on curly in prose.

### 2.3 Compound-word variants

mid-term → **midterm** · good-bye → **goodbye** · song writing → **songwriting** (3) · home-schooled → **homeschooled** · half back → **halfback** · mid-day → **midday**

### 2.4 Diacritics on loanwords

crepe → **crêpe** (9) and Glace → **Glacé** (1) — optional, but be consistent; the corpus already uses full diacritics in Czech and Thai names.

### 2.5 Grammar-adjacent phrasing

- "Key Porn Studios runs a **lesbians website**" (corporate:167, twice) → "a **lesbian** website" reads as standard English — unless "Lesbians" is the site's actual name, in which case quote or capitalize it.
- **Comma after the year** when a full date continues the sentence (34): "between July 1, 2037 and June 29, 2038, based on…" → "between July 1, 2037**,** and June 29, 2038, based on…". By file: continuity 7, cast 5, timeline 5, summary 5, Jessica 4, corporate 2, next-generation 2, outline 2, editorial 2.
- **Comma after an introductory adverb** (20): "Instead she sits beside her daughter" → "Instead**,** she sits…". Same for "Consequently the Key family becomes…" (15 more introductory-phrase cases in the same category).

---

## Section 3 — Checked and rejected as false positives

So you know the list above is trustworthy, these flagged items were reviewed and are **correct as written**:

- Compound subjects: "Terri Anne and he think…", "Gamaliel Galvin and she share a hotel room", "Gamaliel Galvin and she have become a couple", "Are Tom, Cooper, and Victoria the principal…" — plural subjects, correct verbs.
- "Jessica Isabella has **burn scars**" (6) — noun phrase, not a verb.
- "who **had had** neither gender-affirming surgery nor…" (2) — correct past perfect.
- "The port goes **in in** February" (3) — phrasal verb "goes in" + "in February".
- "she also does **not not** do those things" (3) — deliberate double negative; the meaning needs it.
- "she **dies not knowing**. Mike **dies knowing** neither…" — deliberate parallel construction.
- "which was the **worse** error" (3) — comparing two things, so "worse" is right.
- "bedwetting is already a loaded **sign**" — a sign, not a song.
- "He never once goes in **there**" — place, not possession.
- "how the principal **responds**" — verb, correct.
- "Emma joins the **homeschool**" — valid modern noun.
- All 15 "missing apostrophe" hits ("his **daughters** priority", "both **parents** nineteen", "the **admissions** obstacle", "Financial **Investments** division") — plurals and attributive nouns, correctly unapostrophized.
- "The port… (See ../Pandora Paige and Bassem/profile.md.)" — the ".." hits are relative file paths, correct.
- "one of the most documented **sequelae**" — correct plural; "satisfiable", "lawyered", "pointe" — all correct/intentional.
- Foreign words and names: vrbičko, Valašský frgál, sekaná, mamãe, Xochitl, garae-tteok, aeb pla nin, Eau-là-là, Saint-Viateur, levonorgestrel, thoracopagus, periareolar, JACETs, Lei do Minuto Seguinte, Zooey Deschanel, Natasha Lyonne, Kaniesia, Nela — all fine.

## Section 4 — Deliberately not flagged

- **958 "add a comma before *and*" suggestions** (COMMA_COMPOUND_SENTENCE). Your prose style is long comma-chained flowing sentences; inserting a comma before every conjunction joining clauses would rewrite the voice of the book. This is style, not error — left alone on purpose.
- Passive-voice notes (87), collocation and repetition style hints — stylistic preferences, not grammar.

---

## How to apply

Tell me which groups to apply and I'll make the changes file by file, e.g.:
- "apply 1.1 through 1.8" (all definite fixes)
- "apply everything except the quoted-speech i's"
- "2.1: Canadian standard" / "2.2: curly" / etc.

The CSV (`temp/grammar_fixes.csv`) contains the per-location rows for groups 1.1, 1.4 and 1.5; the other groups are global find-and-replace patterns applied the same way.
