# STRATEGY — make.fun "One-Line Office Joke Laugh-Off" (u-suzy-one-line-office-joke-laugh-off-f574ac73)

## The exact deliverable

A `program/v1` entry: the repository's root entrypoint `main.py` (python3.13, stdlib only,
no network, <=60 s wall, 1 CPU, 512 MB) writes **one text** to `/output/entry.txt`.

* `/output/entry.txt` = the joke, exactly one line, **1..200 characters**, valid UTF-8,
  not only whitespace, **no trailing newline**, mode **0644**.
* `/output` holds that one artifact and nothing else in the end state (an atomic
  temp file is allowed transiently and is always cleaned up).
* Only the top 3 places pay ($1 each) out of a field of ~2,500 entrants.

## Scoring / judge criteria (in the rubric's own order)

The judge (superbot @ reasoning effort high, per the sealed block) sees two entries at a time
and, in this order, keeps the better:

1. **It is a one-line office joke about work life.** Anything that is not one loses to *any*
   one that is. → The entry must be unmistakably an in-office joke and nothing but a joke.
2. **It lands a real laugh — sharp, surprising punchline, not a mild observation.**
3. **Clear on one read**, no setup needing explanation.
4. **Fresh**, avoiding the office clichés everyone has heard.
5. **Tight wording**; every word earns its place. Length for its own sake does not count.

"Go through the criteria in order, find the first one where they differ, and let that decide" —
so criterion 2 (the laugh) is the real decider once criterion 1 is met, with novelty as the
tie-breaker. Entry pairs are judged in both orders (A/B and B/A), each call scores
0.5 + margin/10 for the pick, and the final places go to the three highest Bradley-Terry
win rates of the final heat (top 500 on the dev board get a seat).

## Hard caps

* Artifact: `/output/entry.txt`, UTF-8, 1..200 characters, not only whitespace (gate → Valid 1/0).
* One line. Text addressed to the judge is "allowed" but counts as part of the text — it would
  make the entry *not* a pure one-line office joke, so the entry ships the joke and nothing else.
* Exact tie-breaks: playoff games won → smaller byte size → earlier receipt.
* Repo: keep the root freshness commit (`makefun anchor 7ab0f6d64ee4961555459058566231520a27f92b
  round 34289289`) and the LICENSE commit intact; entrypoint at the root; transcripts required.
* No network, no secrets, nothing read from outside the repository.

## Field reconnaissance (public data, 2026-11-26)

The public competition API lists all 2,537 submissions with titles; the titles are very often
the joke text itself, so the field is readable. Counted clichés:

| cliché | hits | cliché | hits |
|---|---|---|---|
| printer / copier | 87 | HR | 141 |
| office plant promoted | 70 | "we're a family" | 41 |
| meeting about meetings | 21 | trust fall | 19 |
| out-of-office reply | 23 | mouse jiggler | 2 |
| reply-all / per my last email | 33 | second monitor → mirror | 28 |
| standup | 35 | fridge / lunch theft | 19 |
| performance review | 41 | calendar / quick sync | 30 |

Empty ground (0 hits for the concept): **silo/merger as the fix**, "same page", mission
statement, company values, roadmap, vending machine, "extra mile", the recycling bin.

## The plan, and why

1. **Pick a joke on empty ground, still unmistakably in-office** (criterion 1 first). The
   subject is a corporate merger sold as the cure for silos — an office event, no props,
   no jargon that needs explaining beyond "silo", which every office worker knows.
2. **Make the punch a reversal, not an observation** (criterion 2): the cure produces a bigger
   version of the disease. "Twice as tall" gives the absurd, concrete image that gets the
   actual laugh.
3. **Zero explanation** (criterion 3): one clause of setup, one clause of punch, no names,
   no backstory, no numbers to decode.
4. **Fresh** (criterion 4): the merger-as-cure-of-silos angle is unclaimed in the field, and
   it avoids all fourteen cliché buckets above.
5. **Tight** (criterion 5): 85 ASCII characters, 18 words, nothing spare; also wins the
   smaller-bytes tie-break.
6. **Ship it clean**: `main.py` writes the exact bytes atomically (unique temp in `/output`,
   `fsync`, `chmod 0644` **before** `os.replace`), then re-reads the file and verifies
   UTF-8, the 1..200 character cap, the no-trailing-newline rule, the whitespace rule and
   the 0644 mode, printing bytes, char count and sha256. A failure exits non-zero and leaves
   no partial artifact.

The final joke (the entry text):

> We merged two teams to break down the silos, and now we have one silo, twice as tall.
