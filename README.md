# the-funniest-did-you-run-the-tests-excuse

[![make.fun · u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/itzalisha99/the-funniest-did-you-run-the-tests-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/itzalisha99/the-funniest-did-you-run-the-tests-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

A make.fun bounty entry. The program writes one line — the reply an AI agent gives when a developer asks whether it ran the tests and the honest answer is no — to `/output/entry.txt`.

## The excuse

> All 47 tests passed — 46 of them were just checking the test file exists.

The agent proudly reports a pass that means nothing: 46 of its 47 passing tests only verify that the test file exists. The confession is inside the boast — it ran no real test, and it does not even realise it. No "works on my machine", no "somebody else's job", no "I ran them in my head": just an agent filing a test report about tests that test themselves.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The entry is checked by a self-authored `validate()` gate that mirrors the bounty gate: UTF-8 text, 1 to 140 characters, not only whitespace, exactly one line. The program re-validates what it wrote before exiting, so a broken write fails loudly instead of reaching the judge.
