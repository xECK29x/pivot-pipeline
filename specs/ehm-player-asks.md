# How EHM prices players: wage asks and contract demands

*Version 1.2, 19 December 2026. Read from the game's own code for EHM 1.5.0 (build 1669120). Not estimated from play,
and not checked against the game's screens.*

This page explains how Eastside Hockey Manager works out what a player wants to be paid: his wage ask, the contract he
demands when you negotiate, the terms of that contract, and which personality traits change it.

## How to read this

Every statement here was **read from the game's own code**, not estimated from watching seasons play out, and it has
not been checked against the game's screens. Two labels are used:

| Label | Meaning |
|---|---|
| **From the game's code** | Read from the game's program logic. This is the default for everything on this page. |
| **Not known** | We could not settle it. Where we have a reading, it is given as a reading. |

**Settings and examples:** the wage figures (minimums, maximums, spread) come from your database's finance settings,
so your numbers may differ. Example figures are from the database we tested.

## 1. The short version

- **A player's wage ask is a curve.** It runs from the league's minimum full-time wage up to the maximum wage for his
  natural position. Where he sits on it is set by a **reputation score** (1–10,000).
- **The reputation score** is built mostly from his current ability and his three reputations (home, current, world).
  Age and two personality traits, **Loyalty** and **Pressure**, then move it.
- **The top of the range is squeezed several times**, most of all by a **soft cap**: a forward keeps only 20 % of any
  ask above 11,500,000 (10,000,000 for other positions). These are fixed rules in the game, not league settings.
- **What a player demands in a negotiation is not his wage ask.** The game starts from the ask and adjusts it in five
  stages: it caps his raise, applies floors, multiplies by his **willingness** to sign with your club, and re-prices an
  unwilling renewal. It then sets the contract's length, salary ladder, clauses and bonuses.
- **A demand of exactly 35,000,000 is a refusal.** It is the game's way of saying he will not negotiate.

## 2. The wage ask

The game prices a player's wage ask like this:

> ask = minimum full-time wage + (position maximum − minimum full-time wage) × (reputation score ÷ 10,000) ^ wage spread

- **The minimum full-time wage, the three position maximums (forward, defence, goalie) and the wage spread** come
  from a club's finance settings in the database.
- **Whose settings set the scale:** usually the club asking. But an ambitious or established player asked by a lesser
  club in another league asks at **his own league's scale**. The asking club's settings are used when he is already
  there, when his own club is no more reputable or is in the same league, when he has Ambition under 15 and is modest,
  young or little known, or when he is a free agent long out of work with a low reputation.
- **His natural position** (the one rated 20) picks the maximum: centre or wing → forward, defence → defence, goal →
  goalie.
- **Which finance settings a club uses:** the first set listed for its league; otherwise a nation-wide set for that
  league's nation; otherwise one for the club's own nation; otherwise the first set in the table.
- **A foreign player's ask** is multiplied by the finance settings' foreign-player boost. He counts as foreign when
  neither of his nationalities is the club's nation. Some groups count as one: Canada and the USA; England, Scotland,
  Wales, Northern Ireland and Ireland; Australia and New Zealand; Belarus at a Russian club; Hong Kong and Macau at a
  Chinese club.
- **Some players skip the curve altogether:** a player at an Amateur club asks 0, and a player in a league with an
  upper age limit, the CHL, US college or Canadian university hockey asks a flat 1,500.
- **After the curve:** a free agent's ask falls, down to a quarter, the longer he is out of work; it is cut to 0.9×
  when his age minus a quarter of his Ambition is over 35; and to 0.65× for a player under 19 at an affiliate.
- **An example from the database we tested** (its NHL settings): minimum full-time wage 175,000; maximums 21.0M,
  18.9M and 17.85M (forward, defence, goalie); spread 3.2.

## 3. The reputation score

The score behind the curve is built in steps:

1. **Start** from the highest of his home, current and world reputation (each 0–10,000).
2. **Little known worldwide:** with world reputation under 1,750 and that highest value over 3,250, he keeps only a
   fifth of the part above 3,250.
3. **Young, with little record:** aged 21 or under, with a small count of (probably) games, the value is cut to 0.8×.
4. **The club lift:** his current and home reputation are raised to at least 0.35× the club's reputation in the usual
   case, and world reputation to 0.75× that.
5. **The score** is (2 × (25 × current ability + 2 × the highest value + world + current) + home) ÷ 10.
6. A small tie-break of at most ±4.
7. **The first top-end squeeze** (section 4).
8. **A player from another region than the club's:** a score under 1,500 is raised to 1,500. Otherwise it is raised
   1.05× at most clubs.
9. **The second top-end squeeze** (section 4), then the score is held between 1 and 10,000.

## 4. How the top end is squeezed

All of these use fixed values in the game, not league settings.

- **A boost for established players:** a player aged 23 or older with world reputation of 7,150 or more has his score
  raised 1.05× if his Loyalty is under 6, or 1.025× if it is 6 or more.
- **A compression above 8,750:** the part of the score above 8,750 is cut to (0.75 − 0.0225 × Loyalty) of itself. He
  keeps about 73 % of it at Loyalty 1 and 30 % at Loyalty 20. **Higher Loyalty means a smaller top-end ask.**
- **The 750,000 cut** (explained below): a discount on a well-paid, non-key player's wage ask from the club that
  holds his rights, bigger for loyal players and depth roles; a contracted player still never asks below his current
  wage.
- **At his own club,** every player's ask is cut by Loyalty ÷ 300 (Loyalty ÷ 600 for a key player).
- **The soft cap, the largest squeeze:** above 11,500,000 for a forward (10,000,000 for other positions), only 20 % of
  the excess is kept.
- **The club's own wage figure:** when the club's budget-based figure for his role is higher, the ask is pulled toward
  it, weighted by Loyalty. A disloyal player asked by another club takes the club's figure in full.
- **A star forward's raise:** with Ambition 11 or more, Loyalty 5 or less and a high reputation, his ask is raised
  1.05–1.2×.
- **The league's maximum** is applied last and wins over the league's minimum.

### The 750,000 cut, explained

**What it is:** a discount the game applies to a player's **wage ask** when the club asking already **holds his
rights** (our reading), typically his own club. It only touches players who are **not key players** and whose ask is
**over 750,000**. This is a step in pricing the wage ask. What he demands in a negotiation starts from that ask and is
built afterwards (section 5), so this is not his final negotiation figure.

**When it applies** (all four must hold):
- the asking club holds his rights (our reading);
- his ask is over 750,000;
- he is not a key player (squad status 1) in the manager's estimate of his ability against the club's level;
- a further check on the club and date passes.

**How big it is.** Two Loyalty cuts multiply: one by age, one by his role. Together:

| his squad status | over 26, Loyalty 1 → 20 | up to 26, Loyalty 1 → 20 |
|---|---|---|
| 1 (key player) | no cut | no cut |
| 2 | 0.8 % → 7.2 % off | 2.9 % → 10.5 % off |
| 3 | 11.7 % → 35.0 % off | 13.6 % → 37.3 % off |
| 4 to 7 | 12.7 % → 53.6 % off | 14.5 % → 55.3 % off |

- **Up to 26, with current ability under 170,** any part of the ask above 6,000,000 also keeps only a quarter.
- **The result is capped** at 1.1× his current contract's annual wage.

**But a player under contract never ends below his current wage.** Later in the same pricing, his ask is floored at
his current annual wage (from 34, slightly below it, by Loyalty). So where the cut runs, **a contracted player's wage
ask ends between his current wage and 1.1× it.** The cut bites fully only for a player with no current contract.

**An example** (arithmetic on the rules): a 28-year-old with Loyalty 10, squad status 4, asking 2,000,000, on a
current wage of 1,500,000.
- The two cuts together take about 33 %, giving about 1,350,000.
- The 1.1× cap (1,650,000) does not bite.
- **The floor then lifts it back to his current wage, 1,500,000.**
- So the cut holds his ask at his current wage, where without it he would have asked 2,000,000.

**So a top player can fall short of his position's maximum.** The curve only reaches it at a score of 10,000, and the
soft cap does most of the rest. In the database we tested, a fresh ask for an NHL forward tops out near 13.4M. That is a limit on the ask the game
builds from his reputation, not on what he can be paid. In negotiation, four things can take him higher: his current
contract, the club's top salary (section 5.3) where his club already pays that much, a "pay me like the top players"
grievance, and his reluctance to sign. Beyond the limits in section 5.3, only the league's maximum stops them (20.8M in
the database we tested, a share of the salary cap set in the database). The 13.4M figure is arithmetic on the game's
rules, not a measured ask.

**Try it:** the web version of this page has a wage-ask calculator that follows a player's ask through these steps, with a chart of the curve and the soft cap.

## 5. The contract demand

What a player asks for in a negotiation is built in five stages from his wage ask.

### 5.1 The starting point

- The game first works out his **squad status** (1–7), from his current contract, his age, Ambition, Loyalty and
  reputation.
- It then prices his wage ask (section 2) with an extra boost: **1.025×** when Ambition + Loyalty is 34 or more; for an
  NHL player with current reputation of 8,250 or more, **1.05×**, or **1.10×** when Loyalty is under 15 and Pressure
  over 15.
- **At a renewal**, the ask may also be capped at the club's own valuation of him.

### 5.2 The cap on a raise (a player under contract)

His demand is at most a cap over his current annual wage:

| NHL player | cap |
|---|---|
| earning under 1M, aged 22 or under | the greater of 5× his wage or his wage + 5M |
| earning under 1M, older | the greater of 2× his wage or his wage + 1M |
| earning 1M–2.5M | the greater of 1.5× his wage or his wage + 1M |
| earning above 2.5M | the greater of 1.2× his wage or his wage + 1M |

- **Other leagues:** the greater of 1.75× his wage or his wage + 100,000.
- **A star** (current reputation over 6,000) whose ask far exceeds the cap may go higher, toward 4× his wage.
- **At the same club, a qualifying-offer floor** (our reading of what it is): 110 % of his wage up to 660,000, 105 %
  up to 1,000,000, 100 % above.
- The league's maximum, or the entry-level maximum, caps the demand.

### 5.3 The star floor

- A star aged 25–33 who passes reputation and status checks has his demand lifted toward **the highest salary his club
  already pays** (players and key staff). That can be his own salary.
- He can be lifted to as much as 105 % of it. Loyalty limits the lift to 2× his own demand (Loyalty under 5), 1.5×
  (5–11) or 1.25× (12 and up). A goalie's benchmark is capped at 5.5M.
- **Personality sets the share: high Ambition, low Loyalty and low Professionalism push it up.** Goalies and defencemen
  get a lower share.
- It applies to new signings as well as renewals, using the signing club's top salary.
- **So high salaries spread within a club.** A club that already pays a star a lot will see its next star ask for nearly
  as much. So top salaries ratchet upward over seasons, by up to 5 % per renewal for a club's top earner, until they
  reach the league's maximum.
- **The top-pay grievance:** an ambitious, well-known player paid under 90 % of his club's top salary may decide he
  should be paid like the top players. He becomes less likely to the more professional and loyal he is. Once he has, he
  asks for at least 95 % of the club's top salary.

### 5.4 Willingness and refusals

- **The demand is multiplied by 3.15 ÷ his willingness** (section 6). A neutral player (willingness 3.15) asks the
  demand itself; a keen one asks less, and an unwilling one more.
- That multiplier has floors: 1.0 at a renewal for a player under 30, and generally 0.85 under 35. At a renewal it is
  also capped: for most players at 2.0 between ages 21 and 31, and at 1.25 for a loyal player near the end of his
  contract.
- **The 35,000,000 refusal ask** is set when:
  - his willingness is under 1.75;
  - he is 39 or older and asks over 5M (41 or older, over 3M);
  - he is offered a minor role and asks big money (squad status 7 over 100,000, 6 over 1.5M, 5 over 3.5M, 4 over 2M).
- **While a contract runs,** a player never asks less than he earns. After it ends, his floor is his old wage ×
  (1.05 − 0.0025 × Loyalty), lower for loyal veterans and for moves down.

### 5.5 Unwilling renewals

At a renewal the game checks whether he is willing to stay.

- **Outright no:** a teenager who has outgrown a small club, some contracts, and a young player at a non-NHL club
  whose NHL rights another club holds.
- **Outright yes:** a club well above him in reputation.
- **Otherwise** he gets a score from his reputation against the club's, his rights, his Loyalty and his age (it peaks
  at 31–35), and he is unwilling when it is over 2.1 − 0.05 × Ambition. **An ambitious player is unwilling sooner; a
  loyal player scores lower and accepts a lower offer.**
- **Too early is a refusal.** With more than 6 × (Loyalty + 25) days left on his deal he is always unwilling, and with
  more than 90 days left that means the 35,000,000 refusal ask. In practice, **a renewal opened more than 5–9 months
  before his deal ends meets a refusal ask.**
- **Closer to the end,** an unwilling player compares the offer with his own ask, more forgivingly the more loyal he
  is (the offer × (1 + 0.02 × Loyalty)).
- **When unwilling,** the ask becomes the ask × (a multiplier + 0.01 × (20 − Loyalty)), at most 35M, or 35M outright
  for a large multiplier. **A low-Loyalty player adds up to 19 %.**

## 6. Willingness: will he sign with your club?

**Willingness is the player's willingness to sign with the club making the offer.** It is not how happy he is where he
is. Zero or less is a refusal, 3.15 is neutral and 3.5 is keen.

### 6.1 Refusals outright

- **A player who arrived recently will not move.** He must have spent at least **12 × Loyalty + 30 days** at his club:
  42 days at Loyalty 1, 270 days at Loyalty 20.
- **A star free agent waits before taking a lesser club:** 15–60 days by world reputation, less for age, plus Ambition.
- **A loyal veteran** (over 30, Loyalty over 18) will not leave his favourite club for one that is not.
- **A role too small for his age:** squad status 1 is refused over age 34, status 2 over 30, lower roles over 25.
- **Pathway and moves abroad:** junior and college pathways, a young North American leaving North America, and some
  clubs abroad all depend on age, Ambition and Adaptability.
- A player tied to the NHL will not join a lesser club.

### 6.2 Where it starts

| case | starting willingness |
|---|---|
| a renewal | 3.5 |
| a move while under contract | 2.75; for some contracts it also falls with the days left on his deal, × (1.1 − 0.002 × days left) |
| a free agent | high: 2.75 (or 3.5) plus at least 12, more the longer he has been without a club |

- **For some contracts, a long deal makes a move unlikely:** the time factor reaches 0 at about 550 days left.
  **Not known:** which contracts. For the rest, the days left on his deal play no part.
- **A free agent is keen.**

### 6.3 At a renewal

- Willingness is 3.5, scaled by his likes and dislikes, his standing at the club and his squad status. Status 7 is in
  effect a refusal.
- **Nothing else acts at a renewal, with one exception.** Close to the end of his deal (between 20 and 54 days left,
  depending on the player), a player below a reputation bar skips the scaling: his willingness is 3.5 whatever his
  likes, standing or status, and he asks his demand itself. The bar is roughly 4,300 to 4,750, rising with his Loyalty,
  20 lower for each point of Ambition, and higher at a club better known than he is. **From the game's code.**

### 6.4 For a move, step by step

1. **The NHL step:** a player tied to the NHL looking at a lesser club is cut hard; a young player joining an NHL club
   is very keen.
2. **Likes and dislikes:** a disliked club or manager cuts it hard; a favourite club or manager raises it; **joining
   his current club's rival divides it by his Loyalty.**
3. **His current role:** a key player is less willing to leave; a player in a minor role is keener.
4. **The role offered:** status 1 doubles it; status 7 all but rules him out (× 0.002).
5. **The club's appeal:** the club's and its league's reputation, the manager and its finances, weighted by Ambition
   and Professionalism, with his language skills there.
6. **A move abroad to a secondary role** lowers it; Ambition and Adaptability soften that.
7. **Small lifts,** for example for a free agent.
8. **The new club against his current one:** a better club raises it, more so with Ambition.
9. **The reputation gap:** **a club far below his reputation drives it to zero, a refusal.**
10. **Nation and continent** changes adjust it.

**Most 35,000,000 refusals come from moves under contract**, where willingness depends mostly on the role offered and the club's
appeal against his current club's, and, for some contracts, on the time left on his deal.

**Not known:** a few inputs inside willingness, among them how the manager is scored and the language check.

## 7. The contract's terms

- **Length, by age at an NHL club:**

  | age | seasons |
  |---|---|
  | under 19 | 2 |
  | 19–24 | 3 |
  | 25–27 | 2.5 |
  | 28–31 | 2.75–3.25, by position |
  | 32–35 | 2.5 |
  | 36 and over | 1 |

  - It is then adjusted by squad status, by Loyalty (up to one more season at ages 26–35) and by the size of the ask.
  - Small asks get short deals: at most 1, 2 or 4 seasons for asks up to 1.25M, 1.75M or 3M.
  - It is held within the league's minimum and maximum lengths.
- **The end date** is the club's season-end day: **30 June for the NHL**.
- **The salary** is rounded to the money step, held between the league's minimum and maximum, and paid weekly at the
  annual figure ÷ 52.
- **The yearly salary ladder is flat at an NHL club.** Elsewhere it rises 1.05–1.15× a year by squad status, pulled
  toward 1.02× by Loyalty, and flat above 6M or after 35.
- **The cap hit** is the average of the yearly wages plus the signing figure ÷ 52.
- **Clauses** (our reading of what they are): an NHL-out at non-NHL clubs; a no-trade clause for NHL veterans over 31
  with high Loyalty; two-way terms for entry-level players.
- **Bonuses:** up to eight performance bonuses, one of them needing Ambition of 15 or more.

## 8. Which traits matter where

| Trait | Where it acts |
|---|---|
| **Loyalty** | The most widely used. A smaller top-end ask, including the cut at his own club and the pull toward the club's wage figure; the minimum stay before a move (12 × Loyalty + 30 days); a rival club divides willingness by Loyalty; the star floor (lower); the floor after a contract ends; up to +19 % on an unwilling renewal (low Loyalty); the no-trade clause; longer deals. |
| **Ambition** | The trait read most in willingness: it blocks moves to lesser clubs, refuses lower roles and weighs the league's reputation. It also raises the star floor, the starting boost and a star forward's wage ask, and one bonus needs it. |
| **Pressure** | The 1.10× starting boost for top NHL players (with low Loyalty); smaller effects on willingness. |
| **Professionalism** | The star floor (higher Professionalism, lower demand); how much the club's reputation counts. |
| **Adaptability** | Moves abroad: who will leave North America, language, and foreign secondary roles. |

## 9. Where the wage ask is used

- **When a new game is created,** a player's database salary is kept only if it is 20–500 % of his default ask and at
  most a quarter of his club's budget figure. Otherwise the game prices the contract itself.
- **A known issue: veterans sitting at the league minimum after a new game.** A player whose database salary is 0
  ("the game sets it") is priced while his contract's own salary is still unset, and a player 28 or older then falls
  to the league minimum. The workaround is in the database: give those players a salary.

## 10. Common questions

**Why does a player ask for 35,000,000?** It is the game's refusal ask: he will not negotiate. It happens when his
willingness is very low (section 6), when he is 39 or older and asks big money, or when he is offered a minor role for
big money. Willingness is lowest for a player who has a long deal left (on some contracts), is offered a minor role, arrived at his club
recently, is looking at a club far below his reputation, or, if he is loyal, would be joining his club's rival.

**Why does a top player not reach his position's maximum wage?** The curve reaches the maximum only at a reputation
score of 10,000, and the top end is squeezed on the way (section 4), most of all by the soft cap: a forward keeps only
20 % of any ask above 11,500,000. His current contract, the club's own wage figure, and in negotiation the club's top salary (the star floor and the
top-pay grievance) and his reluctance to sign can lift him back up, as far as the league's maximum.

## Changes in version 1.2 (19 December 2026)

- **Reworded:** section 6.3, a renewal shortcut close to the end of a deal (it was already in the game's code we read; the
  page had simplified it away).

## Changes in version 1.1 (19 December 2026)

- **Corrected:** the top of a player's ask is a limit on the ask the game builds from his reputation, not on his pay.
  His current contract, the club's top salary, a top-pay grievance and his reluctance to sign can take him higher, up to
  the league's maximum (sections 4 and 5.3).
- **Replaced:** the star floor is set against the highest salary his club already pays, not a benchmark that grows with
  his standing (section 5.3).

## What I left out on purpose

- **How any of this was read.** The page says what the game does, not how we found it.
- **The game's internal names and addresses.**
- **Advice on what to set or offer.** The one exception is the workaround for the known veteran-salary issue.
- **The players and saves we tested on.**
