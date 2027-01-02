# How club reputation works in EHM, and the range each league allows

*Version 1.0, 1 January 2027. Tested on EHM 1.5.0 (build 1669120) with saves from two databases: the Pivot database and a custom online database. The rule is the same in every database; the numbers depend on the reputation each league has in yours.*

This page answers a common database question: is there a maximum reputation for a club in a given league, for example the AHL? There is, and there is a minimum too. Both come from the league's own reputation. It is worked out from the game itself, not from official documentation, and the developer has not confirmed it.

## How to read this

Every statement carries one label.

| Label | Meaning |
|---|---|
| **Tested** | We checked it in saves the game had simulated. |
| **From the game's code** | Read from the game's program logic. It has not been separately confirmed in game. |
| **Not known** | We could not settle it. Where we have a reading, it is given as our reading, not a fact. |

## 1. The short version

- **Every league has a centre: its reputation times 500.** A league with reputation 17 has a centre of 8,500. **From the game's code.**
- **During a save, a club moves between 70 % and 110 % of that centre.** In the NHL the lower end is 80 %. **From the game's code**, and **Tested**.
- **For an AHL with reputation 17, that is 5,950 to 9,350.** With reputation 14 it is 4,900 to 7,700. **From the game's code**, and **Tested**.
- **A club set outside the range does not break anything. It gets stuck.** Its reputation stays where it is, season after season. **From the game's code**, and **Tested**.
- **The absolute limits are 1 and 10,000.** The game never takes a club above 10,000. **From the game's code.**
- **Players have no such range.** We found no minimum or maximum for a player that comes from his league. **Not known** beyond that.

## 2. The range for each league reputation

Centre = league reputation × 500. Lowest = 70 % of the centre, highest = 110 %. No club goes below 500 or above 10,000 when the game changes its reputation. **From the game's code.**

| League reputation | Lowest | Centre | Highest |
|---|---|---|---|
| 20 (NHL) | 8,000 | 10,000 | 10,000 |
| 20 (any other league) | 7,000 | 10,000 | 10,000 |
| 19 | 6,650 | 9,500 | 10,000 |
| 18 | 6,300 | 9,000 | 9,900 |
| 17 | 5,950 | 8,500 | 9,350 |
| 16 | 5,600 | 8,000 | 8,800 |
| 15 | 5,250 | 7,500 | 8,250 |
| 14 | 4,900 | 7,000 | 7,700 |
| 13 | 4,550 | 6,500 | 7,150 |
| 12 | 4,200 | 6,000 | 6,600 |
| 11 | 3,850 | 5,500 | 6,050 |
| 10 | 3,500 | 5,000 | 5,500 |
| 9 | 3,150 | 4,500 | 4,950 |
| 8 | 2,800 | 4,000 | 4,400 |
| 7 | 2,450 | 3,500 | 3,850 |
| 6 | 2,100 | 3,000 | 3,300 |
| 5 | 1,750 | 2,500 | 2,750 |

- **Only the league's reputation counts.** The division level and the professional status are not part of this rule. **From the game's code.**
- **The NHL is recognised by its database ID,** not by its name or reputation. **From the game's code.**

## 3. What happens outside the range

The range is not checked when a database loads. It is applied each time the game tries to change a club's reputation. **From the game's code.**

- **Below the range:** a gain counts only if that one change lifts the club to the lowest value or higher. Otherwise nothing changes. Losses don't count either.
- **Above the range:** a loss counts only if that one change brings the club back to the highest value or lower. Otherwise nothing changes. Gains don't count either.

**What we saw** in one world, compared season by season from 2025 to 2033, with about 10,500 clubs in leagues. **Tested.**

- **Inside the range,** no club ever left it. The AHL there has reputation 14. In all nine seasons its lowest club stood at exactly 4,900, and in seven of them its highest stood at exactly 7,700.
- **Below the range,** clubs kept the same reputation in 61,442 of 61,456 season-to-season comparisons. In the other 14, the club went up in one step; all were junior or youth clubs. None went down.
- **Above the range,** nothing moved in any of 1,784 comparisons.

**What we saw** in a second world, from the Pivot database, where the AHL has reputation 17. We compared a starting save with one simulated to 2036. **Tested.**

- All 11 AHL clubs that started between 5,950 and 9,350 had moved, and all were still inside the range.
- All 20 AHL clubs that started below 5,950 still had exactly the reputation they started with.
- It is possible to get out: in the same world two Swedish and two German top-league clubs that started below their range had climbed into it.

## 4. What moves a club

**From the game's code.**

- **Season results** move it up or down.
- **Promotion** adds 300. **Relegation** takes away 500.
- **Winning a cup** moves a club that is below its league's centre up towards it, by at most 750, and never past it.

Whatever the cause, the result is held to the range in section 2.

## 5. Other places where the game uses the same yardstick

- **Clubs with no reputation.** When a club in a league has a reputation of 0 or 1 in the database, the game fills in the league's reputation × 450, a little below the centre. With league reputation 17 that is 7,650. **From the game's code.**
- **The league's big clubs.** In several places the game checks whether a club stands above 90 % of the centre (75 % in the NHL). **From the game's code.** **Not known, our reading:** this is how it tells a league's big clubs from the rest.
- **What a club expects of its players.** An AI club measures players against a benchmark built mostly from the club's own reputation. The higher the club's reputation, the higher the bar. **From the game's code.**

## 6. Players

- **Absolute limits:** 1 to 10,000, the same as for clubs. **From the game's code.**
- **No range by league:** we found no rule that ties a player's reputation to his league the way a club's is tied. **Not known** whether one exists somewhere we have not looked.
- **Players are compared with their club instead.** The game checks whether a player has outgrown his club. That starts when his reputation is about 6 % above the club's for the least loyal player, and about 25 % above for the most loyal. **From the game's code.**

## 7. What is still open

- **Nation reputation:** in one special case the game also compares a club with its nation's reputation and can lower it. We did not work out when that applies. **Not known.**
- **Other clubs:** clubs without a league, and some clubs the game creates itself, are handled differently. We did not study them. **Not known.**
- **The league itself:** we did not settle whether a league's own reputation can change during a save. If it does, the range moves with it. **Not known.**

## What this page doesn't cover

- **How the rule was found,** beyond the labels.
- **What a club or league should be set to.** The page says what the game does with the numbers.
- **Everything else club reputation feeds into,** such as budgets and wages.
