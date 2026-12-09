# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/dzjlove1h/one-sentence-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/dzjlove1h/one-sentence-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for make.fun bounty
[`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
($10 total; 1st $4, 2nd $2, 3rd–6th $1; final deadline 2026-12-11 14:50 CST;
Round 1 cutoff 2026-12-09 14:49 CST).

## The sentence

> Make every daily check-in mint a streak badge that upgrades in rarity at 3, 7, and 30 consecutive days, so the rarest badges can only be earned by checking in daily and missing a day visibly resets the upgrade.

210 characters, one sentence.

## Why it should work

- **One concrete, buildable step, tied to the loop itself:** the badge *is*
  the check-in reward, and its rarity tiers (3 / 7 / 30 days) are a small
  change to the existing badge and check-in flow — no new product, no
  marketing push.
- **Causal mechanism, both directions:** daily check-ins go up because the
  rarest badges are only reachable by an unbroken streak (aspiration), and
  badge mints go up because every check-in mints one and every tier-upgrade
  mints a new, rarer one; the visible reset on a missed day adds loss
  aversion, which is what keeps a streak alive.
- **Distinct from generic ideas:** it does not ask users to share, invite
  friends, or post elsewhere — the growth loop stays inside AgentQuest's
  own profiles, badges, and check-ins.

## How it runs

`main.py` (Python 3.13, stdlib only, no network) writes the sentence to
`/output/entry.txt`. The gate requires 1–240 UTF-8 characters; this entry
is 210.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
