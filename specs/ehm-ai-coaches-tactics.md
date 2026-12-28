# How EHM's AI coaches choose and run tactics

*Version 1.4, 28 December 2026. Tested on EHM 1.5.0 (build 1669120) with a custom online database. How a coach picks and runs a tactic is the same in every database; which leagues it applies to depends on the leagues you enable.*

This page explains how Eastside Hockey Manager's computer-run coaches pick a tactic before a game, what they change during it, and what does and does not affect their choices. It is worked out from the game itself, not from official documentation, and the developer has not confirmed it.

## How to read this

Every statement carries one label.

| Label | Meaning |
|---|---|
| **Tested** | We checked it in a running game. |
| **From the game's code** | Read from the game's program logic. It has not been separately confirmed in game. |
| **Not known** | We could not settle it. Where we have a reading, it is given as our reading, not a fact. |

## 1. The short version

- **Only games played in full detail use the coach at all.** In games the game runs in the background, every team gets a random tactic. **From the game's code**, and **Tested**.
- **Before each game the head coach scores each of the game's 14 stock tactics** against his players, the opponent and his own style, and takes the best one whole. He does not mix and match line settings. **From the game's code.**
- **His Tactical Knowledge decides how often he gets it right.** A coach rated 14 or more always reasons it out. Below that he sometimes picks at random: about one game in five at the bottom of the scale. **From the game's code**, and **Tested**.
- **His Directness shapes almost every line setting of the tactic he prefers.** Physical play and free roles have no effect on his pick. **From the game's code.**
- **During a game he does not change the tactic.** He changes ice time, line matching, each line's shooting setting, and when he pulls his goalie. **From the game's code.**
- **In playoff games, backchecking, hitting and tempo go up to at least Hard, Hard and High** on every even-strength line. **From the game's code.**
- **If you let your staff coach your games, the coach on your bench is whoever on your staff has the highest reputation,** not the best tactician. **From the game's code.**
- **He does not react to results, form or a losing run.** **From the game's code**, and **Tested**.

## 2. Full-detail leagues and background leagues

When a save is set up, each league gets a detail level. Some are played in full detail, some only for certain rounds, and the rest run in the background.

- **Full-detail leagues:** the game plays each match step by step. The AI coach picks a tactic by reasoning (section 3) and adjusts during the game (section 5). **From the game's code.**
- **Background leagues:** the game produces the result without playing it out. The tactic is chosen at random, and nothing changes during the game. **From the game's code.**
- **Exceptions:** in a league that is in full detail for certain rounds only, its other games run in the background. A game also runs in the background if either team can't fill its lines. **From the game's code.**
- **What we saw:** over nine game days in one large world, about 9,000 clubs in background leagues had new tactics after each day's games. By the end they were spread evenly across all of the game's tactics, which is what a random pick produces. Clubs in the six full-detail leagues behaved quite differently (section 4). **Tested.**
- **So a coach's tactical style matters only in games played in full detail.** In a background game his ratings play no part in the tactic his team uses.

## 3. What drives the pick

**From the game's code.**

Before every game, the AI club's head coach scores each tactic in the library and takes the highest score. The score has three parts.

- **Fit with the players dressed that day.** The game sums the dressed players' skills (skating, playmaking, shooting, physical play, puck skills, checking, positioning, stamina) and their roles, and favours tactics that suit them. This part does not depend on the coach.
- **The opponent.** The coach compares the strength of the two teams. Against a weaker side he leans towards attacking tactics; against a stronger side, towards defensive ones.
- **The coach's own style.** Four of his ratings count, in the table below.

| Rating | What it does in the pick |
|---|---|
| **Tactical Knowledge** | Decides whether he reasons at all (below). |
| **Attacking** | Pulls him towards tactics whose lines are set offensively (the mentality setting). |
| **Directness** | Matched against nine other line settings: aggressiveness, backchecking, gap control, puck pressure, hitting, tempo, passing, shooting and dumping. High Directness prefers all of them turned up; low prefers all of them turned down. This is the largest part of the score that comes from the coach. |
| **Line Matching** | A small bonus for tactics that match lines, or a small penalty for a coach who likes to roll his lines. It mostly decides close calls. |

- **Not used in the pick:** discipline, power-play and penalty-kill preferences, coaching technique, motivation, man management, physical play and free roles.
- **Not known, our reading:** a club that has been successful for several seasons is more often the favourite, so it probably leans towards attacking tactics more often.

**Tactical Knowledge and random picks.** Before reasoning, the game makes a random draw against the coach's Tactical Knowledge (on the 1 to 20 scale). If the draw beats it, he picks a tactic at random instead.

| Tactical Knowledge | Chance of a random pick |
|---|---|
| 14 to 20 | none |
| 10 | about 6 % (one game in sixteen) |
| 7 | about 11 % |
| 1 | 20 % (one game in five) |
| no head coach | one game in three |

## 4. What a coach prefers, and what we saw

- **The coach has no "favourite tactic" setting.** His preferences are his ratings: Attacking and Directness are what the staff screen turns into a style description, and Line Matching is his matching preference (high means match lines, low means roll them, the middle means no preference). Which lines are matched, and whether matching is on, belong to each tactic, not to the coach. **From the game's code.**

**What we saw** over nine game days in the six full-detail leagues of one large world (139 clubs in senior, minor and junior leagues). **Tested.**

- **Coaches pick from a small set.** In the top league 21 of 26 clubs changed tactic at least once. In the two minor leagues only 8 of 26 did; the rest used the same tactic in every game.
- **Clubs that changed mostly switched between two tactics** and came back to the earlier one.
- **Not known, our reading:** that fits a pick that changes with the opponent's strength. We did not check the opponents game by game.
- **Tactical Knowledge showed through.** No head coach rated 14 or more used more than two tactics. Among coaches rated 7 or less, about one in four used three or more, which fits the occasional random pick.

## 5. During a game

- **The tactic itself stays fixed** for the whole game. **From the game's code.**

**What the AI coach changes.** **From the game's code**; not watched shift by shift.

- **Ice time:** how evenly he spreads it over his forward lines, defence pairs and power-play units.
- **Line matching:** on or off.
- **Shooting:** each line's Shooting setting follows his read of the game: Barrage when forced late, Heavy when pressing, Normal in the middle, Selective when he is very defensive. No other line setting changes during a game.

He keeps re-assessing the game. He weighs the pre-game strength gap against how the game is going: the score, the period and the time left, and his own taste for attacking. He damps his reaction in high-scoring games and ignores small swings. Typical patterns:

- chasing a game: more aggressive, top lines leaned on;
- well ahead: all lines rolled evenly;
- late in the third and down by one or two: only the top two lines and pairs;
- late in the third and up by one: the top three lines.

Most of the line-usage settings made before the game are replaced at the coach's first in-game adjustment, early in the first period.

**Pulling the goalie.** **From the game's code.**

- When trailing in the third period he pulls his goalie: normally only when down by one, but a coach who is both ambitious (10 or more) and determined (12 or more) will also pull down by two.
- An average coach pulls with about a minute and a half left. A coach high in Attacking pulls earlier; one high in Patience or Directness waits longer. Together they can move it by up to about three minutes.
- He puts the goalie back if the game is tied.

**Other in-game points.**

- **A human-run club gets none of the automatic usage changes,** unless the manager has handed the bench to his staff (section 7). **From the game's code.**
- **Two built-in late-game rules never take effect.** One would cap how aggressive a team gets late in a tied third period. Both depend on a value that is never set while a game is played. **From the game's code** that the value is never set; **Not known, our reading** that the rules therefore never act.

**Special cases.** **From the game's code.** Not tested, because these leagues were not enabled in the world we watched.

- **Club sides from Great Britain and Slovenia** play three forward lines all game and lean on their top pairs and first power-play unit.
- **Clubs from Finland, Sweden, the Czech Republic and Russia** that dress 20 or more skaters roll all lines evenly whenever they lead by two or more.
- **Junior and youth competitions** (age-limited) push harder: the coach reaches his aggressive settings more easily.

## 6. Whole tactics, and what changes them in playoffs

- **The coach picks one whole tactic.** The game ships 14 stock tactics, all with zonal coverage. He takes one complete: coverage, every line setting on every line, and the team instructions. His ratings only score the tactics; none of them sets a line setting directly. **From the game's code.**
- **Default is the plain one.** It is the only stock tactic with all ten line settings at Normal on all four even-strength lines. **From the game's code.**
- **After the pick, only three things change line settings.** **From the game's code.**

| When | What changes |
|---|---|
| Playoff games | Backchecking, Hitting and Tempo go up to at least Hard, Hard and High on the four even-strength lines, for the whole game. A setting already higher stays. His in-game aggression is also cut by a third, so he spends more of the game in his cautious, middle settings. |
| All-star and showcase games | Mentality Very Offensive, Shooting Barrage, Passing Normal, Aggressiveness Calm, Hitting Very Easy, Puck Pressure Very Easy, Dumping Very Rarely; ice time spread evenly. |
| During any game | Each line's Shooting setting follows his read of the game (section 5). |

- **The playoff look players report** (zonal; seven settings Normal; Backchecking Hard, Hitting Hard, Tempo High; the same on all four lines) is the Default tactic after the playoff rule. No other stock tactic produces it. **From the game's code.**
- **Not known, our reading:** why Default turns up so often in playoffs. The cut to aggression puts favourites in the balanced middle more often, and in the middle Default is the one tactic the scoring never marks down. In the regular season the same pick shows as plain Default, all Normal.
- **The series makes no difference.** Game 7, elimination games and the playoff round do not change the tactic. The only round effect is in two-legged cup ties, where the coach judges leading or trailing on aggregate goals. **From the game's code.**

## 7. Who coaches the bench

Everything above describes "the coach". Which staff member that is depends on who runs the club. This section answers a report from the community, which turned out to be mostly right. **All of it is From the game's code**; not yet watched in a running game.

**AI clubs.** The head coach. With no head coach, the manager. With neither, the game uses neutral ratings.

**Human clubs that let staff coach the games** ("Coach games yourself?" set to No in the manager options):

- **The bench boss is the staff member with the highest current reputation** among the assistant coaches (a player-coach counts as one), the assistant GM and the head coach.
- **On a tie, the assistant coaches come first, then the assistant GM, then the head coach.** He has to be strictly higher to take the job.
- **The manager is never picked,** even if he is also the head coach.
- **If none of them exists,** there is no bench boss and the game uses neutral ratings. The tactic is then picked at random one game in three.
- **It is decided again before every game,** so a change in reputation shows up the next game.
- **Exhibition games:** the option for the head coach to take exhibition games uses the same pick, so the head coach is not guaranteed to get them.
- **Intra-squad scrimmages** always use the head coach.

**What follows the bench boss:**

- the tactic pick (section 3);
- the pre-game instructions (his Tactical Knowledge decides how well they come out);
- the in-game changes to ice time, line matching and Shooting (section 5);
- when the goalie is pulled. The timing comes from his Attacking, Directness and Patience; pulling when two down comes from his Ambition and Determination.

**What stays with other staff:**

- **The motivation boost before a game comes from the head coach,** whoever runs the bench. A head coach rated below 10 for Motivating can lower his players' mood.
- **Players who dislike their own manager or head coach play a little worse,** and slightly better against an opposing manager or head coach they dislike. This is about those two people, not the bench boss. The community report called it a favourite-staff bonus; the game has no such bonus in its match code, only this dislike term.
- **Player development counts every assistant coach, the assistant GM and the head coach,** and the head coach's work with youngsters counts once more. The training-category ratings on a human club's training screens use the assistant coaches and the head coach only.

**The "use current" options still apply.** With "Use current tactics" on, your own tactic stands: there is no pick and no in-game changes to ice time or line matching, but the bench boss still decides when to pull the goalie. "Use current team selection" and "Use current lines" are kept too.

**Coaching the games yourself.** Your own tactic, line-up and lines are used, and nothing changes automatically during the game: no ice-time or line-matching changes and no goalie pull. **Not known:** whether going on holiday hands the bench to the automatic set-up.

**In practice:** if you let your staff coach your games, reputation decides who coaches them, not ability. To put your best tactician behind the bench, make sure nobody among your assistant coaches and assistant GM out-ranks him in reputation. Your head coach still matters for motivation and development whoever runs the bench.

## 8. Physical play and free roles

- **A coach's Physical and Free Roles ratings have no effect on the tactic he picks.** Directness is used for every line setting except mentality. **From the game's code.**
- **Not known, our reading:** this looks like a slip in the game's code rather than a design choice.

## 9. Across a season

- **The tactic is re-picked before every game.** **From the game's code.**
- **Nothing in the choice looks at recent results, form, standings or the coach's job security.** A run of losses changes the pick only through what the coach faces: the players he can dress and the strength of the opponent. **From the game's code.** In the games we watched, no switch pattern followed results. **Tested.**

## 10. Does Tactical Knowledge make a tactic work better?

- **No direct effect on play was found.** No part of the match itself reads it. **Not known, our reading:** it has no effect on how well a tactic is played.
- **It acts before the game:** it decides whether the coach reasons or picks at random, and how carefully he sets individual player instructions. **From the game's code.**
- **It counts double in a coach's tactical training rating,** which improves players' decisions, off-the-puck movement and teamwork. That applies only to clubs run by a human. For AI clubs the game uses a fixed training value, so an AI coach's Tactical Knowledge does not change how his players train. **From the game's code.**
- **No "tactic familiarity" value was found:** nothing suggests a team plays a tactic better for having used it more. **From the game's code.**

## 11. What this means in play

- **AI coaches low in Tactical Knowledge are the least predictable,** since they sometimes pick at random. A coach rated 14 or more makes the same choice whenever the line-up and the opponent's strength are the same.
- **In playoffs, AI lines play harder:** backchecking, hitting and tempo at least Hard, Hard and High, whatever tactic the coach picked.
- **In background games, staff ratings play no part in the tactic,** because every game gets a random tactic.
- **Late in games, an attack-minded, impatient AI coach pulls his goalie earliest,** and ambitious, determined coaches will pull down by two.
- **A coach's Physical and Free Roles ratings do not affect the tactic an AI coach picks,** though they may still matter elsewhere.
- **On a human club that lets staff coach, reputation decides who coaches the games,** so a well-known but tactically weak assistant can end up behind your bench.

## 12. What is still open

- Whether each switch matches the opponent's strength, game by game.
- The playoff rule, watched in a running game.
- The in-game adjustments, watched shift by shift.
- The country rules, in a world where those leagues are enabled.
- How large the training effect is.
- Who coaches the bench, watched in a running game.
- Whether a manager on holiday hands his bench to the automatic set-up.

## Changes in version 1.4 (28 December 2026)

- **Clarified:** some leagues are played in full detail only for certain rounds, and a game runs in the background if either team can't fill its lines (section 2).

## Changes in version 1.3 (19 December 2026)

- **Reworded:** "there is no tactic familiarity value" now says none was found. A thing that does not exist cannot be searched for directly, so the page says what the search found.

## Changes in version 1.2 (15 December 2026)

- **Added:** who coaches the bench for AI clubs and for human clubs that let staff coach (section 7), with what does and does not follow the bench boss. Prompted by a community report, which this confirms in most points; its "favourite-staff bonus" is a dislike term in the game.

## Changes in version 1.1

- **Corrected:** version 1.0 said some fixture types cap three line settings. The rule raises them instead, and the fixture types are the playoffs (section 6).
- **Added:** whole tactics against mix and match, what changes line settings after the pick, and the in-game Shooting setting.

## What this page doesn't cover

- **How any of this was found,** beyond the labels.
- **The clubs, coaches and leagues we tested on.**
- **The game's internal settings and their values,** except where a rating or figure is needed to describe the behaviour.
