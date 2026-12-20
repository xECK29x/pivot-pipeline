# How scouting works in EHM

*Version 1.0, 20 December 2026. Worked out on EHM 1.5.0 (build 1669120). How scouting works is the same in every database; which nations, leagues and drafts you can send scouts to depends on the database and the leagues you enable.*

This page explains what happens when you send a scout out in Eastside Hockey Manager: who ends up in his reports, what his stars mean, what his own ratings change, and why scouts keep coming back with the same names. It is worked out from the game itself, not from official documentation, and the developer has not confirmed it. Most of it comes from the game's code; some has been checked in running games and saved games.

## How to read this

Every statement carries one label.

| Label | Meaning |
|---|---|
| **Tested** | We checked it in a running game or in saved games. |
| **From the game's code** | Read from the game's program logic. It has not been separately confirmed in game. |
| **Not known** | We could not settle it. Where we have a reading, it is given as our reading, not a fact. |

Staff ratings use the usual 1 to 20 scale. Player reputation uses the game's 0 to 10,000 scale.

## 1. The short version

- **A scout's list is built the same way every time.** He collects every player who fits the assignment, ranks them by how good he thinks they will become, and cuts the list to size. **The cut only ever removes players from the lower half of his ranking**, so the players he rates highest come back on every trip. **From the game's code.**
- **A scout sees each player the same way every time.** His reading of a player comes from a fixed calculation for that scout and that player, not a fresh roll. A weak judge keeps misjudging the same player in the same direction, and more reports do not average it out. **From the game's code.**
- **Stars are measured against your own club.** The same player can be a 3-star for a strong club and a 4-star for a weaker one. **From the game's code.**
- **"Ignore Well Known" mostly drops famous players of your own nationality.** For clubs outside the NHL it also drops players far above your club's level. **From the game's code.**
- **Light scouting watches the most players, Intensive the fewest.** The list starts at 200 players for Light, 150 for Normal and 100 for Intensive. **From the game's code.** In one test, Intensive also made the trip longer (3 months instead of 2). **Tested.**
- **The written report and the report card do not depend on the scout's ratings.** Two scouts can still word the same player differently, because of a small fixed difference for each scout and player pair. **From the game's code; tested.**
- **Only human-run clubs keep scouting reports.** Computer-run clubs judge players through their staff in the moment and store nothing. **From the game's code; tested.**

## 2. Assignments

A scout can be sent to a **nation**, a **region**, a **club**, a **league**, a **draft**, to look at **youth players**, to work through your **shortlist**, or to watch your **next opponent**. Assignments belong to your club's manager, not to the scout's own record. **From the game's code; tested** (the scouting screen matched for every scout we checked).

**Regions** are groups of nations, set in the database's nation list. "North America", for example, is exactly Canada and the USA. **Tested.**

Each assignment has these settings. **Tested** (the settings) and **From the game's code** (what they do, where stated).

| Setting | Choices | What it does |
|---|---|---|
| **Duration** | Temporary or Permanent | A permanent scout stays and keeps updating his reports. |
| **Intensity** | Light, Normal, Intensive | Sets the starting size of the scout's list (200, 150 or 100 players; see section 3). In one test, Normal to Intensive moved the trip estimate from 2 months to 3. **This is the opposite of the game manual's description,** which has Intensive giving reports on a large number of players. The starting sizes are from the game's code; what Intensive does for each player watched is still **Not known**. |
| **Recommendation Updates** | Six choices, from "2 stars and better" down to "recaps only" and "no updates" | Decides which finds interrupt you. **Not known** whether it changes the scout's work; our reading is that it only filters the messages. |
| **Age** | Any, or a range | A player outside the range is left out. Preset ranges: youth assignments 12 to 20, drafts 12 to 22. |
| **Position** | Any, goalie, defence (any, left or right), forward (any, left wing, centre, right wing) | A player outside the chosen position is left out. |
| **Ignore Well Known** | Yes or No | See section 3. The reset button turns it on for some kinds of assignment. |

Changing the age band (17 to 19 against 25 to 27) did not change the trip estimate in our test. **Tested.** What the number of players and the size of the region do to the trip length is **Not known**.

## 3. Who gets on the scout's list

**Step 1, collect.** The scout goes through every player in the game and keeps those who fit the assignment: the right nation, region, league or draft class, age and position, and the "Ignore Well Known" tests below. For some kinds of assignment, a player the scout values at less than 40 % of your club's benchmark (see section 5) is also left out. Club, league, competition and shortlist assignments skip this test. **From the game's code.**

**Step 2, rank.** The list is sorted, highest first, by the scout's estimate of each player's **future** value. **From the game's code.**

**Step 3, size.** The scout keeps a set number of players:
- The starting number is 200 for Light, 150 for Normal and 100 for Intensive.
- A random amount is added. Its range grows with two of the scout's own values, which we have not identified.
- A **draft** assignment adds another 200.
- A **shortlist** keeps up to 250, with no random part.

**From the game's code.**

**Step 4, cut.** While the list is too long, the game removes one player at random, **always from the lower half of the ranking**. For a draft, players in the draft class are spared during the first rounds of the cut. **From the game's code.**

**What this means:** the top half of the final list is kept every time. The only fresh randomness from one trip to the next is:
- a small random nudge on each player's value;
- the random part of the list size;
- which lower-half players are cut.

So a scout sent back to the same draft class returns mostly the same players: the ones he rates highest, plus a changing tail. **From the game's code.** How big that repeated core is in play is **Not known**.

### Ignore Well Known

With the option on, the game applies three tests. **From the game's code.**

| Test | Who is dropped | When it applies |
|---|---|---|
| **Famous compatriots** | A player of **your club's nationality** with a reputation of 4,000 or more. The game uses his home or world reputation, or a mix, depending on the case. | Every kind of assignment, drafts included |
| **Out of reach** | A player the scout values at more than **1.3 times your club's benchmark**, on either current or future value | Only clubs **outside the NHL**; a few other leagues are also exempt |
| **News messages** | A well-known player (reputation 4,000 or more) from your league's nation | The scout's news about his finds |

So "well known" means famous at home, and for clubs outside the NHL it also means beyond your means. **For an NHL club, the option only removes well-known players of the club's own nationality.** A Canadian NHL club scouting a draft with this option on will not see the best-known Canadian prospects. **From the game's code.**

## 4. How reports build up

- **Reports start early.** A player can carry a dated opinion with "0 games seen". **Tested.**
- **Each scout keeps his own reports on each player.** A new opinion is added; it does not replace the old one. **Tested.** The club keeps up to nine report occasions per player. **Tested.** Whether the oldest is dropped when a tenth arrives is **Not known**; our reading is that it is.
- **Most reports come at the start.** An assignment sweeps the world first and then adds smaller numbers. In one test world, the first month added about 54,700 reports and the second about 9,300. **Tested.**
- **Two scouts' reports on the same player are often months apart.** In one save the typical gap was about 111 days, and only about a third came within a month of each other. **Tested.**
- **Scouting news comes as a recap** that sorts the players found into quality bands. **Tested.**
- **A scout at a match sees the player play.** For a scout watching a game, the player's showing in that game replaces a fixed deduction in the value he records. **From the game's code.**
- **Only human-run clubs keep reports.** A long test world with no human managers stored none. In a world with many human managers, each club's scouting was kept apart. **From the game's code; tested.**

## 5. What the stars mean

Each report gives a player two star ratings: **current** ability and **future** ability. **From the game's code.**

- **They are measured against a benchmark built from your club** (its reputation and standing). The same player can rate differently for different clubs. **From the game's code.**
- **The two values behind them are built by the game's general player valuation, with the scout as the observer.** The current value includes his view of the player's current ability; the future value his view of the player's potential. **From the game's code.**
- **Each value carries random noise:** two random draws, plus how the player looked in the games the scout watched. That is the main reason two good scouts disagree. **From the game's code.** Even so, in one save about half of all players seen by two or more scouts got exactly the same stars from every scout. **Tested.**
- **Bonuses and penalties:** a player gets a bonus for speed and work rate, a 15 % cut past 34, and a smaller future value when his current level is low. **From the game's code.**
- **No future stars after 27.** The future value is zero for players over 27, and the stars show no growth expected. In a live check, almost every report on a player over 28 sat in the no-growth band. **From the game's code; tested.**

**The stars on a player's profile** come from your club:
- If your scouts have reported on him, the profile shows the stars of the **most recent** report, whichever scout you pick to read. **From the game's code; tested.**
- If not, it shows your chief scout's view of the player's place in your squad, or your head coach's or assistant manager's if you have no chief scout. **From the game's code.**

## 6. What the scout's own ratings change

The full list is on our staff ratings page. For scouting:

| Rating | What it changes |
|---|---|
| **Judging Player Ability** | How often the scout sees a player's **true** current ability, and how far off he is when he doesn't (about ±1 to ±3 at 20, about ±20 at 1, on the game's internal ability scale; the size in stars is not known). It feeds his current stars and his player comparison. |
| **Judging Player Potential** | How far off his read of a young player's potential can be (25 and under). Reports always use his estimate, so this always applies. It feeds his future stars and his player comparison. |
| **Man Management** | Which of a player's attributes the scout notices. |
| **Both judging ratings and reputation** | Who becomes chief scout. The general manager's Man Management sets how much judging counts against reputation. |

**From the game's code.**

**The error is fixed for each scout and player.** About one pair in ten is judged as if by a top-rated scout, whatever his rating. Otherwise his rating is scaled up or down a little for that pair. **From the game's code.**

**At good ratings it hardly shows.** In a test world where every scout rated 15 or more, accuracy did not vary with either judging rating, and two scouts rated 20 and 17 gave the same stars. **Tested.** Weak judges have not been tested in play.

**Judging Player Ability also speeds up how fast you learn about players you face in matches:** at 20, often after one game; at 1, after about three. **From the game's code.**

## 7. Inside a report

- **The written report is written when you open it** and never stored. **From the game's code; tested.** It covers:
  - the player's build, his draft standing and international games;
  - his playing style and character;
  - his strong and weak attribute groups, judged against age-based standards that are stricter for older players;
  - a list of up to seven weaknesses.

  The scout's ratings do not change it. Two scouts can still word it differently, because of a small fixed difference for each scout and player pair. **From the game's code; tested.**
- **The report card grades** are also worked out when you open them. Each grade comes from the player's attributes, plus a bonus for young players (from +7 at 14 down to +2 at 19), plus a ±1 nudge for that scout and player. Size, for example, uses strength, height and weight. **From the game's code; tested** (the grades we checked matched).
- **The player comparison** ("Like ...", "A poor man's ...", "A more talented version of ...") is chosen through the scout you pick:
  - It is an established player in the same position group and of similar height and weight.
  - Both players are judged through that scout's eyes, so his judging ratings count.
  - "More talented" or "poor man's" means more than 10 points apart on the game's ability scale.
  - "Bigger" or "smaller frame" compares height and weight.

  **From the game's code.**
- **The season projection line** (wins, goals-against, save percentage and so on) uses no scout rating: every scout shows the same one. **From the game's code; tested.**
- **A fuller report.** Some reports carry more character detail. What decides that is **Not known**. Repeated visits alone did not unlock it in one case we saw. **Tested.**

## 8. Scouting your next opponent

A next-opposition report gives the opposing coach's preferred style (how attacking, how direct, how physical) and how much he matches lines. It arrives the day before the game. It does **not** reveal the tactic his team will pick, and the scout's ratings do not change it. **From the game's code.** How computer-run coaches actually pick and run their tactics is on our AI coaches page: https://xeck29x.github.io/pivot-pipeline/ehm-ai-coaches-tactics.html

## 9. What this means in play

- **To see different players, change the search, not just the scout's next trip.** Narrow the age band or position, or pick a league instead of a whole region. A different set then gets ranked. **Not known, our reading,** from how the list is built.
- **A different scout gives a different top of the list,** because each scout's estimates of each player are his own. **Not known, our reading.**
- **Light casts the widest net.** Light keeps the most players and Intensive the fewest. A draft assignment adds 200. **From the game's code.**
- **If you run an NHL club and scout a draft, consider turning Ignore Well Known off.** With it on, the best-known prospects of your own nationality are left out. **From the game's code.**
- **For young prospects, look at Judging Player Potential; for established players, Judging Player Ability.** At good ratings the difference is small. A weak judge stays wrong about the same players. **From the game's code.**
- **Profile stars show your latest report, not your best scout's.** To see a particular scout's view, read his report. **From the game's code; tested.**

## 10. What is still open

- What Intensive does for each player, beyond keeping fewer of them and taking longer.
- What the number of players and the size of the region do to trip length.
- Whether Recommendation Updates changes the scout's work or only the messages.
- Which leagues are exempt from the "out of reach" test.
- Which of the scout's own values widen the random part of his list size.
- The exact cases that choose home, world or mixed reputation.
- Whether a scout's fixed view of a player changes when a saved game is reloaded.
- How large the random nudge on a player's value is against the gaps between players. This decides how big the repeated core of a scout's list is in play.
- Where the game shows the attributes a scout has noticed.
- What decides the fuller written report.
- Weak judges, watched in a running game.

## Related pages

- **What EHM's staff ratings do:** https://xeck29x.github.io/pivot-pipeline/ehm-staff-ratings.html
- **How EHM's AI coaches choose and run tactics:** https://xeck29x.github.io/pivot-pipeline/ehm-ai-coaches-tactics.html

## What this page doesn't cover

- **How any of this was found,** beyond the labels.
- **The clubs, staff and saves we looked at.**
- **The game's internal settings and their values,** except where a figure is needed to describe the behaviour.
