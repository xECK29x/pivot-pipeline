# Release 2: NHL and AHL ratings (December 2026)

*Released 1 December 2026 with the Pivot database update. For EHM 1.5.0 (build 1669120).*

Release 2 brings new ratings for the NHL and AHL. Every NHL player the pipeline rates is in it. The junior and
European pipelines are unchanged since May and are being re-onboarded for 2026-27.

## Before you start a new game

**Tick both of these when you create your game:**

| Setting | Tick it | Why |
|---|---|---|
| **Disable Starting Wage Adjustments** | Yes | Without it, the game re-prices any player salary it judges out of range when the game is created. In this database over 1,000 contracts are exposed to that check, so the salaries you see may not be the ones in the database. |
| **Disable Starting Financial Adjustments** | Yes | Without it, the game rewrites club budgets at the start. Most European top leagues end up with a quarter to three-quarters of their real budget, and many clubs start below their own payroll. |

**With both ticked, 591 of the 601 club budgets set in the database survive day one.** The 10 exceptions are Swiss
clubs whose budgets the game raises well above the database's figure. Why it does that is still being looked into.

How budgets and wages work in the game is explained in the
[finance guide](ehm-finances.html).

## What's in Release 2

| | Players |
|---|---:|
| NHL players rated | 774 |
| AHL players rated | 900 |
| Players with updated positions | 1,665 |

- **New ratings for both leagues,** built the same way for every player and checked against the game after import.
- **Positions updated** for NHL and AHL players, from current listings.
- **Players the pipeline does not rate** keep the database's values.

How the ratings are built, and what changed in the method this season, is coming in the updated
[pipeline guide](pipeline-guide.html).

## Known items

- **Pass tendency** is pending. This release does not change it, so players keep their existing values.
- **Some contracts show a wage of 0** in the game. By our reading these are loan contracts, judged through the
  player's parent club. How the game treats them is still being checked.

## Feedback

If a rating looks wrong, or something in a new game doesn't match these notes, file a GitHub issue or post on the EHM
forums. Please say which player, which club and what you expected.
