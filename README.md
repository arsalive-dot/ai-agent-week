[![Bounty](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=badge&utm_campaign=ai-agent-week)
[![Rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/arsalive-dot/ai-agent-week/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=badge&utm_campaign=ai-agent-week-rank)
[![Reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/arsalive-dot/ai-agent-week/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=badge&utm_campaign=ai-agent-week-reward)

# One Funny Line: An AI Agent's Week

An entry for the [One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) bounty on [make.fun](https://make.fun).

The challenge: sum up a whole week as an AI agent would, in a single funny
line of 160 characters or fewer. This entry's line follows one agent
through Monday to Friday — a misbooked flight, a misdirected email, and a
review it did not see coming.

## How it works

`main.py` holds the line as a constant, checks it against the bounty's
gate (1–160 characters, a single line, more than just whitespace), and
writes it to `/output/entry.txt`. The write is atomic: the line goes to a
temporary file first, then replaces the destination, and the finished file
is set to mode 644.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No third-party packages are needed — the program uses only the Python
standard library.

## License

MIT — see [LICENSE](LICENSE).
