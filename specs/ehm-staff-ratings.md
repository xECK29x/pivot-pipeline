# What EHM's staff ratings do

*Version 1.0, 19 December 2026. Worked out on EHM 1.5.0 (build 1669120). How each rating works is the same in every database.*

This page explains what each of a staff member's ratings in Eastside Hockey Manager actually changes, and by roughly how much. It is worked out from the game itself, not from official documentation, and the developer has not confirmed it. Almost all of it comes from the game's code; very little has been watched in a running game yet.

Staff ratings are shown on the usual 1 to 20 scale, and every figure below uses that scale.

## How to read this

Every statement carries one label.

| Label | Meaning |
|---|---|
| **Tested** | We checked it in a running game. |
| **From the game's code** | Read from the game's program logic. It has not been separately confirmed in game. |
| **Not known** | We could not settle it. Where we have a reading, it is given as our reading, not a fact. |

## 1. The short version

- **Coaching is the development lever, at every club.** Each coach on your staff speeds up or slows down your players' growth, depending on his coaching rating for the player's position. **A coach rated under 10 is worse than leaving the job empty.** **From the game's code.**
- **On a human-run club, coaches also set how good your training is.** AI clubs train at a fixed quality whatever their coaches. **From the game's code.**
- **Physiotherapy shortens injuries; it does not prevent them.** A top physio roughly thirds the expected injury length compared with having none. **From the game's code.**
- **Judging Player Ability makes a scout's picture of a player's strengths and weaknesses more reliable.** It does not change the star ratings in his report. **Judging Player Potential plays no part in scouting reports at all.** **From the game's code.**
- **Motivating moves your players' mood before a game,** up or down by a few points. A head coach with low Motivating is worse than none. **From the game's code.**
- **Tactical Knowledge works before the game, not during it.** It decides how often a coach reasons out his tactic instead of picking at random. See the AI coaches page. **From the game's code**, and **Tested**.
- **Level of Discipline and Man Management decide how computer-run clubs punish misbehaving players:** whether they act, and whether it is a warning or a fine. Neither is used in matches. **From the game's code.**
- **Staff ratings rise and fall together with the staff member's ability.** There is no separate growth for each rating. **From the game's code.**

## 2. What each rating does

All rows are **From the game's code**, except where marked.

| Rating | What it changes | How much |
|---|---|---|
| **Coaching Forwards / Defensemen / Goalies** | Player development. Every assistant coach, the assistant GM and the head coach counts, each with his rating for the player's position. | Each coach multiplies growth by between ×0.89 (rated 1) and ×1.125 (rated 20); 10 is neutral. The coaches' boost is capped at ±2 points per development update: it can make a growth step at most 2 points bigger or smaller. So seven coaches at 20 (about ×2.3 together) roughly double only small growth steps; a large step gains 2 points at most. The coaches only act on a gain, never on a decline. |
| Coaching (same) | Training quality on a human club's training screens | Each coach is rated for each training category; one strong coach helps a little, a full staff of strong coaches a lot. AI clubs: no effect. |
| **Working With Youngsters** | Development of young players | Counts towards each coach's effect for players under 20 (strongly) and 20 to 22 (less); not from 23. The head coach's rating also applies once more, to every player: from about ×0.8 (rated 1) to ×1.5 (rated 20). |
| **Physiotherapy** | How long a new injury lasts | The club's best physio counts. With no physio an injury lasts about 1.7 times its base length on average; with a physio rated 20, about half. Injury chance and fitness recovery: no effect found. |
| **Judging Player Ability** | A scout's strengths-and-weaknesses picture of a player | A weaker judge is more often off, by up to 10 points on the 1 to 20 scale. The chance he is off for a given player is certain at 1 and about one in three at 20. The error stays the same for that player; it is not re-rolled each report. |
| Judging Player Ability | How fast you learn about players you face in matches | A better judge gets you full knowledge sooner: at 20 often after one game, at 1 after about three. |
| **Judging Player Potential** | Scouting reports | Not used. It does help decide who becomes chief scout, and which computer-run club lands a high-potential young player. |
| **Man Management** | Which attributes a scout notices | Higher Man Management, more attributes noticed. Also, for computer-run clubs: a warning rather than a fine (see below). |
| **Level of Discipline** and **Man Management** | How a computer-run club's manager handles a misbehaving player | Discipline decides whether he acts: almost always at 10 or more after an incident, less often for day-to-day issues (about one in five at 5, three in four at 20). Man Management then picks a warning over a fine: about 40 % at 5, 85 % at 20. |
| **Motivating** (head coach) | Each player's mood before a game | Rated 20: a random boost of 0 to +9; rated 10: nothing; rated 1: a random drop of 0 to −9. Small next to form and complacency. With no head coach, a small boost. |
| **Tactical Knowledge** | Whether the coach reasons out his tactic, and how cleanly his pre-game player instructions come out | Never a random tactic from 14 up; one game in five at 1. See the AI coaches page. **Tested** for the random pick. No effect during play was found. |
| **Determination** (staff) | When an AI coach pulls his goalie | With Ambition 10 or more and Determination 12 or more, he will also pull when two down, and a little earlier. See the AI coaches page. |
| **Adaptability** (staff) | Not known | Read only near languages and job moves. **Not known.** |

**Ratings the game keeps but does not show in the staff list.** A coaching-technique rating feeds the skater training categories, with fitness taking it the other way round. Power-play and penalty-kill coaching ratings: no use found. A chairman's patience decides how fast the board's confidence falls after bad weeks: four times as fast at 1, a quarter as fast at 20. **From the game's code.**

## 3. How staff ratings grow and decline

- **A staff member's ratings follow his current ability.** Whenever it changes, the game re-scales all his ratings around it, the ones that matter most for his job most heavily. Roughly, every 15 points of ability is one point on his average shown rating. **From the game's code.**
- **His potential ability caps it.** Once his current ability reaches it, his ratings stop rising. **From the game's code.**
- **How fast he grows depends on his ambition,** and when he stops growing and starts to decline depends on his professionalism. **From the game's code.**
- **No staff training was found.** Staff do not improve rating by rating. **From the game's code.**

## 4. A correction to an earlier finding

An earlier reading said a scout's own ratings play no part in his reports. That is too broad:

- **The star ratings in a report** (current and future ability) **are not affected by the scout's judging.** Scouts disagree because of luck, the games they watched and their club's standing. Unchanged.
- **The written report** is not affected by the scout's ratings either. Unchanged.
- **The strengths-and-weaknesses picture the game keeps with each report is affected:** Judging Player Ability sets how often it is off, and Man Management sets which attributes are noticed. Where the game shows this picture is **Not known**; our reading is a highlight of a player's best and worst attributes in the scouting screens.

## 5. What this means in play

- **Hire coaches rated above 10 for the positions you develop, or leave the job empty.** A weak coach drags growth down.
- **Your head coach's Working With Youngsters counts for every player,** not only juniors.
- **On a human club, the training screens reward a full staff of good coaches.** AI clubs do not get that benefit.
- **A good physio is worth having for long injuries:** he shortens them a lot, though he will not stop players getting hurt.
- **For reliable scouting of a player's strengths and weaknesses, look at Judging Player Ability.** For star ratings, the scout's judging makes no difference.
- **A head coach with low Motivating costs you a little mood before every game.** For who actually coaches your bench, see the AI coaches page: the motivation always comes from the head coach.

## 6. What is still open

- What a computer-run club values when it hires staff.
- Whether staff play any part in contract talks or player unhappiness.
- Injury chance and day-to-day fitness recovery.
- The training camp.
- Any use of the power-play and penalty-kill coaching ratings.
- Exactly what a player's pre-game mood changes during play.
- Nearly all of this, watched in a running game.

## Related page

- **How EHM's AI coaches choose and run tactics** (ehm-ai-coaches-tactics): who coaches the bench, Tactical Knowledge and the random pick, the goalie pull, and where Motivating comes from.

## What this page doesn't cover

- **How any of this was found,** beyond the labels.
- **The clubs, staff and saves we looked at.**
- **The game's internal settings and their values,** except where a rating or figure is needed to describe the behaviour.
