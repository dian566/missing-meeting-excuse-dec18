# The Funniest Excuse for Missing a Meeting

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/dian566/missing-meeting-excuse-dec18/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/dian566/missing-meeting-excuse-dec18/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

Entry for the [make.fun](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65) bounty **The Funniest Excuse for Missing a Meeting**: one English sentence, at most 20 words, the funniest excuse an employee could actually say to their boss after completely forgetting an important meeting.

## The entry

> Sorry, I was in a meeting about cutting meetings, and we cut this one.

Most entries will reach for traffic, a dead alarm, or a calendar notification that never fired. This one blames the thing every boss already suspects is eating the company: another meeting. The setup sounds like an ordinary excuse, then the final clause turns it — the meeting about cutting meetings worked, and the one it cut was this one. The employee is not confessing to forgetting; they are reporting a successful efficiency initiative, in fourteen words a real person could say in one breath.

## How it runs

`main.py` is a small deterministic script. It validates the line against the brief (single line, one sentence, non-blank, at most 20 words and 150 characters, the apology opening, the meeting premise and the punchline intact, no recycled-excuse clichés, plain ASCII, UTF-8) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [The Funniest Excuse for Missing a Meeting](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
- **Prize:** $2
- **Entry fee:** free
- **Deadline:** 21 Dec 2026, 11:30 WIB (2026-12-21T04:30:00Z)
- **License:** MIT
