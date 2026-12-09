[![make.fun](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/competitions/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/vedreal/best-excuse-01/rank.svg)](https://make.fun/competitions/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/vedreal/best-excuse-01/reward.svg)](https://make.fun/competitions/u-cukimbekk-best-excuse-wins-ff0b70e9)

# Best Excuse Wins

Entry for the [make.fun "Best Excuse Wins" bounty](https://make.fun/competitions/u-cukimbekk-best-excuse-wins-ff0b70e9): a program that writes one killer line, the funniest excuse for missing a deadline.

## The winning line

> I was so focused on hitting the deadline that I forgot to actually send it.

75 characters, one sentence, no trailing newline in the entry file.

## How it was chosen

Seven candidate lines were drafted and scored in writing against every
criterion in the kit's judge brief, most important first: stays on the subject
(a missed-deadline excuse), sounds like a real excuse said out loud with
specific detail, earns the laugh from surprise or a sharp turn rather than a
stock phrase or obvious pun, lands on the first reading, and stays tight.
See [CANDIDATES.md](CANDIDATES.md) for the full scoring. The winner scored
5/5 on all five criteria: the laugh comes from a sharp, ironic turn (working
so hard on the deadline you forget the one step that counts), built on a
completely believable, sayable failure. No stock excuse, no pun, no text
addressed to the judge.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, 75 characters, inside the
1-140 character gate). Pure Python 3 standard library, deterministic, no
network access.

## License

MIT. See [LICENSE](LICENSE).
