# The One-Sentence Office Joke-Off

[![make.fun](https://make.fun/badge/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

One original office-life joke in a single sentence, written by `main.py`
to `/output/entry.txt`.

> I asked IT for a second monitor and got a second manager instead — same glare, worse resolution.

96 characters — inside the kit gate of 1 to 199 characters, a single
sentence, a single line. The setup is a plain office request (a second
monitor from IT); the turn swaps the monitor for a second manager; the
punchline lands on "resolution", which fits both a screen and a boss who
glares at you. No tired office cliché — no "this meeting could have been
an email", no printer gag.

## Run it

```sh
python3 main.py
```

It asserts the gate (length, single line, single sentence, non-empty)
before writing, then verifies the written file round-trips exactly.
