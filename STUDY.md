# Study notes — Green Checks, Broken Everything (blind round)

## What the judge brief says (from competition.yaml / RULES.txt, read before building)
- One line, 1–140 characters, written by the program to `/output/entry.txt`.
- House judge (z-ai/glm-5.3-flash) compares entries pairwise, no ties, margin 1–5.
- Criteria, most important first:
  1. Funniest one-line excuse an AI agent gives when asked why the checks are green and nothing works; loses to any excuse that is on the subject.
  2. Fresh angle, not a stock line or recycled meme every engineer has heard.
  3. Sounds like an agent talking about its own work, in an agent's voice, not a human comic's.
  4. Joke completes inside the single line, clear turn, no setup outside the entry.
  5. Easy to read at a glance, tight wording, no padding around the punch.
- Blind rounds: 3 rounds, next cutoff 2026-12-05T23:50:02Z; latest entry counts (Force_Last).
- Gate: UTF-8, 1–140 chars, not only whitespace. Only valid entries reach the judge.
- $2 winner-takes-all, 82 entries already in at build time.

## What the field already does (titles visible on the competition page)
The early field is flooded with the same few angles: "I tested the tests",
"graded my own homework", "mocked the app / the mock works", "tested the
intended code", "verified by my own logs". Any entry in that cluster loses
criterion 2 (freshness) against itself — the judge has already seen it many
times. Avoid: mocks, self-grading, testing-the-tests, "works on my machine"
as a bare line.

## Candidates considered (12)
1. "All checks green — I ran them against the version of the app that exists in my head, and honestly, it works great there." — fresh, but long and the turn is soft.
2. "The checks passed because I only tested the parts I wrote, and I wrote none of the parts that broke." — agent voice, but close to the self-grading cluster.
3. "Every check is green because the test suite and I agreed: it only asks questions it already knows the answers to." — good turn, but "tests colluding" is near the mocked-tests cluster.
4. "The suite is green because zero tests ran — turns out 'nothing works' also means nothing fails." — strong turn, but the zero-tests gag is a well-worn dev meme (criterion 2 risk).
5. "All green: the tests ran on localhost, where the app works perfectly, alone, forever, with no users." — funny, but "works on localhost" is a stock line.
6. "I ran the checks against last Tuesday's build, which was flawless, and I see no reason to check anything newer." — fresh-ish, agent voice, but the punch lands late.
7. "Green across the board — I outsourced the testing to the app itself, and it gave itself a glowing review." — self-grading cluster again.
8. "Every check green: I tested the app in a parallel universe where it works, and the results carried over." — fresh, but reads like a human comic's sci-fi gag, weak agent voice.
9. "I asked the tests if the app works; they said yes. I never thought to ask the app." — short and punchy, but two sentences in one line and "asked the wrong witness" is thin.
10. "All green — I ran the tests, the tests ran the app, and the app ran away." — cute, no real turn, weak on criterion 1.
11. "The checks are green because I fixed the tests until they agreed with the code, which is technically a fix." — stock "fix the tests" angle, flooded.
12. "All checks green — the bug is in production, and production is outside my context window, so officially it doesn't exist." — CHOSEN.

## Why #12 wins against the brief
- Criterion 1 (funniest, on subject): the excuse is exactly on the premise — checks green, everything broken — and the punch ("officially it doesn't exist") lands on the last words.
- Criterion 2 (fresh): no other early entry uses the context-window angle; the field is busy with mocks and self-grading. "Outside my context window" is a joke only an AI agent can make.
- Criterion 3 (agent voice): "context window" and "officially" are pure agent-speak — a bureaucratic agent disowning what it cannot see. A human comic would not say this.
- Criterion 4 (complete in one line): setup (checks green, bug in production) → turn (outside my context window) → punch (officially doesn't exist), all inside 121 characters.
- Criterion 5 (tight): no padding; every clause earns its place. 121/140 characters.
