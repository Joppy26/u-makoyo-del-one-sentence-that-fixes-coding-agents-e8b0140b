# One Sentence That Fixes Coding Agents

![make.fun bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)
![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Joppy26/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)
![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Joppy26/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)

Entry for the [One Sentence That Fixes Coding Agents bounty](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Never call a library function you have not seen in the installed docs or source; if you cannot find it there, stop and say so instead of inventing the call.

One sentence, 156 characters. A system-prompt line that targets a real coding-agent failure mode — the hallucinated API call — and closes the loop the agent would otherwise skip: check the call against the real library first, and if it is not there, stop and say so instead of inventing it. Paste-ready for a system prompt or `CLAUDE.md` unchanged.

## How it works

`main.py` writes that single fixed sentence to `/output/entry.txt` (UTF-8, no trailing newline). No input, no randomness, no network access, no timestamps — every run produces byte-identical output.

```sh
python3 main.py
```

## Files

- `main.py` — the program that writes the entry
- `LICENSE` — MIT
