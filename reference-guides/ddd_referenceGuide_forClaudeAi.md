# D/D/D (D/D Pendulum / Dark Contract) — AI-Consumable Reference Guide (v1.0)

| Field | Value |
|---|---|
| Version | **1.0** |
| Decklist date | 2026-12-05, from the owner's brother's Dueling Nexus export `AI_ASSISTED_mk2_DDD_Updated_2026.ydk` (folder `JOEL DECKs\Updated 12-Dec-2026`). **This list is authoritative over any other source.** |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), pulled as raw JSON on 2026-12-12 for all 38 different cards in the Main and Extra Deck, plus the 2 Side Deck cards (§17). Every §6 text block was written into this guide by script straight from that JSON, with no retyping. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). |
| Banlist data | The API's `banlist_info` field on 2026-12-12 (TCG status; the list Konami dated 10/19/2026 is the current one as of the last Konami check on 2026-12-03). The guide did **not** re-check each card on Konami's own banlist page. Re-check the live Konami list before events. |
| Lineage | First guide for this deck. Descends from the brother's 50-card "D_D_D Updated 2026" list via the 42-card list scored in chat on 2026-12-02 ("mk2"). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels, Pendulum Scales or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **Kepler, Copernicus and Newton in a Pendulum Zone stop you Pendulum Summoning anything except "D/D" monsters, and that can't be negated.** "D/D/D" cards are "D/D" cards (the name contains "D/D"), so Kaiser and the Doom Kings are fine.
2. **Every Dark Contract deals you 1000 damage in each of your Standby Phases.** This list runs 6 Contracts (Gate ×3, Zero King, Swamp King, Witch). **Go! - D/D/D Divine Zero King Rage in a Pendulum Zone stops all effect damage**, Contract damage included.
3. **Machinex's Pendulum Effect only works if Machinex was *activated* (as a card in the Pendulum Zone) this turn.** Placed by Gilgamesh, it can't place a Contract.
4. **Machinex comes back from the face-up Extra Deck** when a face-up "D/D/D" or "Dark Contract" card you control (not Machinex) is destroyed — then it can destroy 1 card on the field. Get Machinex face-up in the Extra Deck first (destroyed in a Pendulum Zone, e.g. by Thomas).
5. **D/D/D Supreme King Kaiser is not a Pendulum Monster.** Its negate needs it to be **Pendulum Summoned from the hand**, with scales that cover Level 7.
6. **D/D Count Surveyor searches a "D/D" monster with 0 ATK *or* 0 DEF**: Kepler, Copernicus, Newton, Rage, Machinex (DEF 0), Defense Soldier (ATK 0) and Scale Surveyor (ATK 0) all qualify.
7. **D/D/D Headhunt needs you to control a "D/D/D" monster.**
8. **D/D/D Abyss King Gilgamesh** places 2 D/D Pendulums from the Deck (1000 damage) and locks you to "D/D" Special Summons for the turn.
9. **Pendulum Summons from the Extra Deck** go to the Extra Monster Zone or to zones a Link Monster points to (Master Rule) — usually one monster unless a Link points to more zones.
10. **D/D/D Dragon King Pendragon and Dark Contract with the Different Dimension are Side Deck cards in the .ydk, not part of the build** (§17).

---

## 2. Lineage & changes

### v1.0 (2026-12-12)

First guide for this deck, built from the brother's `AI_ASSISTED_mk2_DDD_Updated_2026.ydk` (saved 2026-12-05).

**Diff vs the 42-card list scored in chat on 2026-12-02, checked by script:**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | D/D/D Dragon King Pendragon | 1 | 0 | → Side Deck (§17) |
| Main | D/D Savant Newton | 0 | 1 | NEW |
| Extra | — | — | — | no changes |

Earlier history (from chat): a 50-card "D_D_D Updated 2026" list was cut to 40, then Dark Contract with the Witch, D/D/D Supreme King Kaiser and Pendragon were added to make the 42-card list of 2026-12-02. That 50-card list wasn't delivered as a guide and isn't diffed here.

**Hand odds (The Vault's exact hypergeometric model, the site's role lists for this deck):** brick rate 0.3%; one-card starter in 5 cards 86.0%; play + interaction in 5 cards 71.8%; interaction in a 6-card going-second hand 78.9%, 2+ interaction 38.2%; board breaker in 6 cards 14.3% (Kaiser is the only counted breaker). Site score (Dec 2026 model): **7.19 (B)**, Tier 3, would place 14th of 22 — shown on the site's Brother's Decks page, outside the 21-deck ranking.

---

## 3. Deck overview

**Archetype:** D/D Fiend Pendulums + Dark Contract Continuous Spells/Traps, climbing into a full Extra Deck of D/D/D Fusion, Synchro, Xyz and Link Monsters. Machinex places Contracts and revives itself when one is destroyed; Dark Contract with the Witch and D/D/D Headhunt add interaction on the opponent's turn; Supreme King Kaiser is the going-second negate.

**Engines:**
- **D/D Pendulum core:** D/D/D Zero Doom Queen Machinex ×3, D/D Savant Kepler ×3, D/D Savant Copernicus ×3, D/D Savant Newton ×1, D/D Count Surveyor ×3, D/D Gryphon ×3, D/D Savant Thomas ×1, D/D Scale Surveyor ×1, Go! - D/D/D Divine Zero King Rage ×1, D/D/D Oblivion King Abyss Ragnarok ×1.
- **D/D support monsters:** D/D Defense Soldier ×1, D/D Lance Soldier ×1, D/D Swirl Slime ×2, D/D Necro Slime ×1, D/D/D Supreme King Kaiser ×1.
- **Dark Contracts & D/D Spells/Traps:** Dark Contract with the Gate ×3, Dark Contract with the Zero King ×1, Dark Contract with the Swamp King ×1, Dark Contract with the Witch ×1, D/D/D Headhunt ×2.
- **D/D/D Extra Deck:**  → Extra: D/D/D/D Dimensional King Arc Crisis ×1, D/D/D Super Doom King Purple Armageddon ×1, D/D/D Wave Oblivion King Caesar Ragnarok ×1, D/D/D Flame High King Genghis ×1, D/D/D Alfred the Divine Sage King ×1, D/D/D Super Doom King Bright Armageddon ×1, D/D/D Cursed King Siegfried ×1, D/D/D First King Clovis ×1, D/D/D Deviser King Deus Machinex ×1, D/D/D Duo-Dawn King Kali Yuga ×1, D/D/D Super Doom King Dark Armageddon ×1, D/D/D Wise King Solomon ×1, D/D/D Sky King Zeus Ragnarok ×1, D/D/D Abyss King Gilgamesh ×2.
- **Generic Main Deck staples:** Ash Blossom & Joyous Spring ×3, Infinite Impermanence ×3, One for One ×1, Foolish Burial ×1.

---

## 4. Decklist & count verification

**Main Deck: 42** = 29 Monsters + 7 Spells + 6 Traps ✅  
**Extra Deck: 15** = 5 Fusion + 3 Synchro + 4 Xyz + 3 Link ✅  
**Side Deck in the .ydk: 2** (not part of the build; the owner doesn't use Side Decks — see §17)  
_Counts computed by script from `AI_ASSISTED_mk2_DDD_Updated_2026.ydk`. One passcode in the file (14558129) is an alternate-artwork printing of Ash Blossom & Joyous Spring (14558127); one (2295441) is an alternate-artwork One for One (2295440). Both are counted as the base card._

### Main Deck (42)

**Monsters (29)**

| Qty | Card | Card type | Attr / Type | Lv | Scale | ATK / DEF |
|---|---|---|---|---|---|---|
| 1 | Go! - D/D/D Divine Zero King Rage | Pendulum Effect | DARK / Fiend | 10 | 0 | 0 / 0 |
| 1 | D/D Savant Newton | Pendulum Effect | DARK / Fiend | 7 | 10 | 0 / 0 |
| 3 | D/D/D Zero Doom Queen Machinex | Pendulum Effect | DARK / Fiend | 8 | 0 | 3000 / 0 |
| 1 | D/D/D Oblivion King Abyss Ragnarok | Pendulum Effect | DARK / Fiend | 8 | 5 | 2200 / 3000 |
| 3 | D/D Count Surveyor | Pendulum Effect | DARK / Fiend | 8 | 1 | 2000 / 2000 |
| 1 | D/D Savant Thomas | Pendulum Effect | DARK / Fiend | 8 | 6 | 1800 / 2600 |
| 3 | D/D Gryphon | Pendulum Effect | DARK / Fiend | 4 | 1 | 1200 / 1200 |
| 1 | D/D Defense Soldier | Effect | DARK / Fiend | 4 | — | 0 / 1800 |
| 3 | D/D Savant Copernicus | Pendulum Effect | DARK / Fiend | 4 | 1 | 0 / 0 |
| 3 | Ash Blossom & Joyous Spring | Tuner Effect | FIRE / Zombie | 3 | — | 0 / 1800 |
| 1 | D/D Lance Soldier | Tuner Effect | DARK / Fiend | 2 | — | 400 / 400 |
| 2 | D/D Swirl Slime | Effect | DARK / Fiend | 2 | — | 200 / 200 |
| 1 | D/D Scale Surveyor | Pendulum Effect | DARK / Fiend | 2 | 9 | 0 / 1000 |
| 1 | D/D Necro Slime | Effect | DARK / Fiend | 1 | — | 300 / 300 |
| 3 | D/D Savant Kepler | Pendulum Effect | DARK / Fiend | 1 | 10 | 0 / 0 |
| 1 | D/D/D Supreme King Kaiser | Effect | DARK / Fiend | 7 | — | 2800 / 2100 |

**Spells (7)**

| Qty | Card | Type |
|---|---|---|
| 1 | One for One | **Normal Spell** |
| 1 | Foolish Burial | **Normal Spell** |
| 1 | Dark Contract with the Zero King | **Continuous Spell** |
| 3 | Dark Contract with the Gate | **Continuous Spell** |
| 1 | Dark Contract with the Swamp King | **Continuous Spell** |

**Traps (6)**

| Qty | Card | Type |
|---|---|---|
| 3 | Infinite Impermanence | **Normal Trap** |
| 2 | D/D/D Headhunt | **Normal Trap** |
| 1 | Dark Contract with the Witch | **Continuous Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 1 | D/D/D/D Dimensional King Arc Crisis | Fusion Pendulum (Scale 13) | DARK / Fiend | 12 | 4000 / 4000 | 4 Fiend monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum) |
| 1 | D/D/D Super Doom King Purple Armageddon | Fusion Pendulum (Scale 1) | DARK / Fiend | 10 | 3500 / 3000 | 2 "D/D/D" monsters |
| 1 | D/D/D Wave Oblivion King Caesar Ragnarok | Fusion | DARK / Fiend | 10 | 3200 / 3000 | 2 "D/D/D" monsters |
| 1 | D/D/D Flame High King Genghis | Fusion | FIRE / Fiend | 8 | 2800 / 2400 | 1 Level 5 or higher "D/D" monster + 1 "D/D" monster |
| 1 | D/D/D Alfred the Divine Sage King | Fusion | DARK / Fiend | 6 | 1500 / 2000 | 2 "D/D" monsters |
| 1 | D/D/D Super Doom King Bright Armageddon | Synchro Pendulum (Scale 1) | DARK / Fiend | 10 | 3500 / 3000 | 1 "D/D" Tuner + 1+ non-Tuner "D/D/D" monsters |
| 1 | D/D/D Cursed King Siegfried | Synchro | DARK / Fiend | 8 | 2800 / 2200 | 1 Tuner + 1 or more non-Tuner "D/D" monsters |
| 1 | D/D/D First King Clovis | Synchro | DARK / Fiend | 6 | 2100 / 1900 | 1 Tuner + 1+ non-Tuner monsters |
| 1 | D/D/D Deviser King Deus Machinex | Xyz Pendulum (Scale 10) | DARK / Fiend | Rank 10 | 3000 / 3000 | 2 Level 10 Fiend monsters |
| 1 | D/D/D Duo-Dawn King Kali Yuga | Xyz | DARK / Fiend | Rank 8 | 3500 / 3000 | 2 Level 8 "D/D" monsters |
| 1 | D/D/D Super Doom King Dark Armageddon | Xyz Pendulum (Scale 1) | DARK / Fiend | Rank 8 | 3500 / 3000 | 2 Level 8 "D/D/D" monsters |
| 1 | D/D/D Wise King Solomon | Xyz | DARK / Fiend | Rank 4 | 1800 / 2500 | 2 Level 4 "D/D" monsters |
| 1 | D/D/D Sky King Zeus Ragnarok | Link | DARK / Fiend | Link-3 | 2200 / — | 2+ "D/D" monsters |
| 2 | D/D/D Abyss King Gilgamesh | Link | DARK / Fiend | Link-2 | 1800 / — | 2 "D/D" monsters |

---

## 5. Engine map

**D/D Pendulum core** — D/D/D Zero Doom Queen Machinex ×3, D/D Savant Kepler ×3, D/D Savant Copernicus ×3, D/D Savant Newton ×1, D/D Count Surveyor ×3, D/D Gryphon ×3, D/D Savant Thomas ×1, D/D Scale Surveyor ×1, Go! - D/D/D Divine Zero King Rage ×1, D/D/D Oblivion King Abyss Ragnarok ×1
: Fiend Pendulum Monsters: the scales, searchers and Level 8 D/D/D bodies.

**D/D support monsters** — D/D Defense Soldier ×1, D/D Lance Soldier ×1, D/D Swirl Slime ×2, D/D Necro Slime ×1, D/D/D Supreme King Kaiser ×1
: Non-Pendulum D/D monsters: Fusion from hand/GY, the Tuner, Pendulum recovery, and Kaiser.

**Dark Contracts & D/D Spells/Traps** — Dark Contract with the Gate ×3, Dark Contract with the Zero King ×1, Dark Contract with the Swamp King ×1, Dark Contract with the Witch ×1, D/D/D Headhunt ×2
: Continuous Spells/Traps that search, Summon from the Deck, Fusion Summon and destroy; each Contract costs 1000 LP per Standby Phase.

**D/D/D Extra Deck** —  · Extra: D/D/D/D Dimensional King Arc Crisis ×1, D/D/D Super Doom King Purple Armageddon ×1, D/D/D Wave Oblivion King Caesar Ragnarok ×1, D/D/D Flame High King Genghis ×1, D/D/D Alfred the Divine Sage King ×1, D/D/D Super Doom King Bright Armageddon ×1, D/D/D Cursed King Siegfried ×1, D/D/D First King Clovis ×1, D/D/D Deviser King Deus Machinex ×1, D/D/D Duo-Dawn King Kali Yuga ×1, D/D/D Super Doom King Dark Armageddon ×1, D/D/D Wise King Solomon ×1, D/D/D Sky King Zeus Ragnarok ×1, D/D/D Abyss King Gilgamesh ×2
: Fusion, Synchro, Xyz and Link kings — every card is a DARK or FIRE Fiend "D/D/D".

**Generic Main Deck staples** — Ash Blossom & Joyous Spring ×3, Infinite Impermanence ×3, One for One ×1, Foolish Burial ×1
: Hand traps and two Limited enablers.

### Engine roles

**D/D Pendulum core** — Scales here: Machinex 0, Rage 0, Count Surveyor 1, Gryphon 1, Copernicus 1, Abyss Ragnarok 5, Thomas 6, Scale Surveyor 9, Kepler 10, Newton 10. A 0/1 scale with a 9/10 scale Pendulum Summons Levels 1/2 through 8/9.

- **D/D/D Zero Doom Queen Machinex** ×3 — Activated in a Pendulum Zone: place a Dark Contract from the Deck face-up. Face-up in the Extra Deck: Special Summons itself and destroys a card when your D/D/D or Contract is destroyed. Level 8, 3000 ATK.
- **D/D Savant Kepler** ×3 — Summoned: return a D/D card you control to the hand, **or add a Dark Contract**.
- **D/D Savant Copernicus** ×3 — Summoned: send a D/D or Dark Contract card from the Deck to the GY (Necro Slime, Lance Soldier, a Contract for Witch/Clovis targets).
- **D/D Savant Newton** ×1 — Discard it: return a D/D or Dark Contract from the GY to the hand.
- **D/D Count Surveyor** ×3 — Discard another D/D monster to Special Summon it; Summoned: add a D/D monster with 0 ATK or DEF.
- **D/D Gryphon** ×3 — Special Summons itself if you control a D/D monster; searches a D/D card when Special Summoned from the GY; draws when Pendulum Summoned.
- **D/D Savant Thomas** ×1 — Destroy a D/D card in your Pendulum Zone to Special Summon a Level 8 D/D/D from the Deck (negated that turn). Pendulum Effect: add a face-up D/D Pendulum from the Extra Deck.
- **D/D Scale Surveyor** ×1 — Special Summons itself if you control a D/D Pendulum Monster Card; can become Level 4.
- **Go! - D/D/D Divine Zero King Rage** ×1 — Pendulum Effect: no effect damage (Contract damage), and Normal Summon a Level 5+ D/D without Tributing.
- **D/D/D Oblivion King Abyss Ragnarok** ×1 — Summoned: revive a D/D/D from the GY; Tribute a D/D to banish one of their monsters.

**D/D support monsters** — **Defense Soldier** Special Summons a D/D from your Pendulum Zone and, banished from the GY, adds a D/D Pendulum from the face-up Extra Deck/GY. **Lance Soldier** is the only Tuner (Level 2, "D/D") and revives itself by destroying your Contract. **Swirl Slime** Fusion Summons a D/D/D Fusion from the hand; **Necro Slime** does it from the GY by banishing materials. **Kaiser** negates their face-up cards when Pendulum Summoned.

**Dark Contracts & D/D Spells/Traps** — **Gate** ×3 searches any D/D monster each turn. **Zero King** destroys your D/D card to Special Summon a D/D from the Deck. **Swamp King** Fusion Summons a Fiend Fusion (GY materials for D/D Fusions). **Witch** (Trap) destroys any card by sending a D/D/Contract from your hand, and gives your Fiends +1000 ATK on their turn. **Headhunt** ×2 steals a monster while you control a D/D/D.

**D/D/D Extra Deck** — Fusion: Arc Crisis, Purple Armageddon, Caesar Ragnarok, Genghis, Alfred. Synchro: Bright Armageddon (Level 10: Lance + a Level 8 D/D/D), Siegfried (8), Clovis (6). Xyz: Deus Machinex (Rank 10), Kali Yuga, Dark Armageddon (Rank 8), Solomon (Rank 4). Link: Zeus Ragnarok, Gilgamesh ×2.

**Generic Main Deck staples** — Ash ×3 and Infinite Impermanence ×3 are the only hand traps. One for One (Limited) Special Summons Kepler from the Deck; Foolish Burial (Limited) sends Necro Slime or Lance Soldier to the GY.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source by script; "Notes" are analysis derived from that text. Pulled 2026-12-12._

### 6.1 D/D Pendulum core

#### D/D/D Zero Doom Queen Machinex — ×3

- Password **20715411** · Pendulum Effect · DARK · Fiend · Level 8 · Pendulum Scale 0 · ATK 3000 / DEF 0 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> [ Pendulum Effect ]
> During your Main Phase, if this card was activated this turn: You can place 1 "Dark Contract" Continuous Spell/Trap from your Deck face-up on your field. You can only use this effect of "D/D/D Zero Doom Queen Machinex" once per turn.
>
> [ Monster Effect ]
> If a face-up "D/D/D" and/or "Dark Contract" card(s) you control, except "D/D/D Zero Doom Queen Machinex", is destroyed while this card is face-up in your Extra Deck, even during the Damage Step: You can Special Summon this card, then you can destroy 1 card on the field. If this card in the Monster Zone is destroyed: You can place this card in your Pendulum Zone. You can only use each effect of "D/D/D Zero Doom Queen Machinex" once per turn.

**Notes:**
- DARK Fiend Pendulum Level 8, 3000/0, Scale 0. **D/D/D** card (searchable by Count Surveyor: DEF 0).
- Pendulum Effect: during your Main Phase, **if this card was activated this turn**, place a Dark Contract Continuous Spell/Trap from the Deck face-up — Gate (search), Witch (interruption), Zero King or Swamp King.
- Monster effect from the **face-up Extra Deck**: when a face-up D/D/D and/or Dark Contract card you control (not Machinex) is destroyed, Special Summon it, then you can destroy 1 card on the field. Destroyed in the Monster Zone: place it in your Pendulum Zone. Each once per turn.

#### D/D Savant Kepler — ×3

- Password **11609969** · Pendulum Effect · DARK · Fiend · Level 1 · Pendulum Scale 10 · ATK 0 / DEF 0 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> You cannot Pendulum Summon monsters, except "D/D" monsters. This effect cannot be negated. Once per turn, during your Standby Phase: Reduce this card's Pendulum Scale by 2 (min. 1), then destroy all monsters you control with a Level greater than or equal to this card's Pendulum Scale, except "D/D" monsters.
>
> [ Monster Effect ]
> If this card is Normal or Special Summoned: You can activate 1 of these effects. You can only use this effect of "D/D Savant Kepler" once per turn.
> ● Target 1 other "D/D" card you control; return it to the hand.
> ● Add 1 "Dark Contract" card from your Deck to your hand.

**Notes:**
- DARK Fiend Pendulum Level 1, 0/0, Scale 10. Pendulum Effect: D/D-only Pendulum Summons (can't be negated); each Standby Phase its scale drops by 2 (min. 1) and it destroys your **non-D/D** monsters with Level ≥ its scale.
- Normal or Special Summoned: return another D/D card you control to the hand, **or add a Dark Contract** from the Deck. Level 1, so One for One can Special Summon it from the Deck.

#### D/D Savant Copernicus — ×3

- Password **46796664** · Pendulum Effect · DARK · Fiend · Level 4 · Pendulum Scale 1 · ATK 0 / DEF 0 · TCG release 2017-01-19 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> You cannot Pendulum Summon monsters, except "D/D" monsters. This effect cannot be negated. Once, while this card is in your Pendulum Zone, you can negate an activated Spell effect that would inflict damage to you, then destroy this card.
>
> [ Monster Effect ]
> If this card is Normal or Special Summoned: You can send 1 "D/D" or "Dark Contract" card from your Deck to the GY, except "D/D Savant Copernicus". You can only use this effect of "D/D Savant Copernicus" once per turn.

**Notes:**
- DARK Fiend Pendulum Level 4, 0/0, Scale 1. Same D/D-only Pendulum lock; once can negate a damage-dealing Spell effect.
- Normal or Special Summoned: send a D/D or Dark Contract card from the Deck to the GY (Necro Slime, Lance Soldier, a Contract for Clovis or Newton).

#### D/D Savant Newton — ×1

- Password **19302550** · Pendulum Effect · DARK · Fiend · Level 7 · Pendulum Scale 10 · ATK 0 / DEF 0 · TCG release 2017-01-19 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> You cannot Pendulum Summon monsters, except "D/D" monsters. This effect cannot be negated. Once, while this card is in your Pendulum Zone, you can negate an activated Trap effect that would inflict damage to you, then destroy this card.
>
> [ Monster Effect ]
> You can discard this card, then target 1 "D/D" or "Dark Contract" card in your Graveyard, except "D/D Savant Newton"; add it to your hand. You can only use this effect of "D/D Savant Newton" once per turn.

**Notes:**
- DARK Fiend Pendulum Level 7, 0/0, Scale 10. Same D/D-only Pendulum lock; once can negate a damage-dealing Trap effect.
- Discard it: return a D/D or Dark Contract card (not Newton) from the GY to the hand. Being discarded as Count Surveyor's cost doesn't use this effect — it needs its own activation.

#### D/D Count Surveyor — ×3

- Password **5997110** · Pendulum Effect · DARK · Fiend · Level 8 · Pendulum Scale 1 · ATK 2000 / DEF 2000 · TCG release 2025-06-13 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-06-13) — high fabrication risk, re-verify each session

> [ Pendulum Effect ]
> Once per turn, if you Pendulum Summon a "D/D/D" monster(s): You can target 3 monsters your opponent controls with the same Type or Attribute as each other; Tribute 2 of those 3 face-up monsters, and if you do, the third gains ATK/DEF equal to the total ATK/DEF the Tributed monsters had on the field.
>
> [ Monster Effect ]
> You can discard 1 other "D/D" monster; Special Summon this card from your hand. If this card is Normal or Special Summoned: You can add 1 "D/D" monster with 0 ATK or DEF from your Deck to your hand. You can only use each effect of "D/D Count Surveyor" once per turn.

**Notes:**
- DARK Fiend Pendulum Level 8, 2000/2000, Scale 1. Discard another D/D monster: Special Summon itself from the hand.
- Normal or Special Summoned: add a D/D monster with 0 ATK **or** 0 DEF (Kepler, Copernicus, Newton, Rage, Machinex, Defense Soldier, Scale Surveyor). Pendulum Effect after a D/D/D Pendulum Summon: Tribute 2 of 3 same-Type/Attribute opponent monsters.

#### D/D Gryphon — ×3

- Password **28406301** · Pendulum Effect · DARK · Fiend · Level 4 · Pendulum Scale 1 · ATK 1200 / DEF 1200 · TCG release 2022-02-10 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> You can target 1 Fiend monster you control; it gains 500 ATK (until the end of this turn) for each "Dark Contract" Spell/Trap with different names currently on your field or in your GY, then destroy this card. You can only use this effect of "D/D Gryphon" once per turn.
>
> [ Monster Effect ]
> If you control a "D/D" monster: You can Special Summon this card from your hand in Defense Position. If this card is Pendulum Summoned: You can discard 1 "D/D" or "Dark Contract" card; draw 1 card. If this card is Special Summoned from the GY: You can add 1 "D/D" card from your Deck to your hand, except "D/D Gryphon". You can only use each effect of "D/D Gryphon" once per turn.

**Notes:**
- DARK Fiend Pendulum Level 4, 1200/1200, Scale 1. Special Summons itself from the hand in Defense Position if you control a D/D monster.
- Pendulum Summoned: discard a D/D/Contract to draw 1. Special Summoned from the GY: add a D/D card (not Gryphon). Pendulum Effect: a Fiend gains 500 ATK per differently named Contract.

#### D/D Savant Thomas — ×1

- Password **41546** · Pendulum Effect · DARK · Fiend · Level 8 · Pendulum Scale 6 · ATK 1800 / DEF 2600 · TCG release 2016-08-04 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> During your Main Phase: You can add 1 face-up "D/D" Pendulum Monster from your Extra Deck to your hand. You can only use this effect of "D/D Savant Thomas" once per turn.
>
> [ Monster Effect ]
> You can target 1 "D/D" card in your Pendulum Zone; destroy that card, and if you do, Special Summon 1 Level 8 "D/D/D" monster from your Deck in Defense Position, but for the rest of this turn, its effects (if any) are negated, also any battle damage your opponent takes becomes halved. You can only use this effect of "D/D Savant Thomas" once per turn.

**Notes:**
- DARK Fiend Pendulum Level 8, 1800/2600, Scale 6. Monster effect: target a D/D card in your Pendulum Zone; destroy it, then Special Summon a **Level 8 "D/D/D"** from the Deck in Defense Position (Machinex or Abyss Ragnarok), effects negated this turn, battle damage halved.
- Destroying Machinex this way puts it **face-up in the Extra Deck**, ready to revive itself. Pendulum Effect: add a face-up D/D Pendulum from the Extra Deck to the hand.

#### D/D Scale Surveyor — ×1

- Password **42382265** · Pendulum Effect · DARK · Fiend · Level 2 · Pendulum Scale 9 · ATK 0 / DEF 1000 · TCG release 2025-06-13 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-06-13) — high fabrication risk, re-verify each session

> [ Pendulum Effect ]
> During the Standby Phase: You can target up to 2 cards in the Pendulum Zones; their Pendulum Scales become 0 until the end of this turn. You can only use this effect of "D/D Scale Surveyor" once per turn.
>
> [ Monster Effect ]
> If you control a "D/D" Pendulum Monster Card: You can Special Summon this card from your hand. If this card is Normal or Special Summoned: You can make this card Level 4. If this card is sent to the GY, or added to the Extra Deck face-up: You can target 1 "D/D" Pendulum Monster Card you control; return it to the hand. You can only use each effect of "D/D Scale Surveyor" once per turn.

**Notes:**
- DARK Fiend Pendulum Level 2, 0/1000, Scale 9. Special Summons itself from the hand if you control a D/D Pendulum Monster Card (including one in a Pendulum Zone); can become Level 4 when Summoned.
- Sent to the GY or added face-up to the Extra Deck: return a D/D Pendulum Monster Card you control to the hand. Pendulum Effect: Standby Phase, set up to 2 scales to 0.

#### Go! - D/D/D Divine Zero King Rage — ×1

- Password **40227329** · Pendulum Effect · DARK · Fiend · Level 10 · Pendulum Scale 0 · ATK 0 / DEF 0 · TCG release 2020-06-02 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> If you would take effect damage, you take no damage. If you Normal Summon 1 Level 5 or higher "D/D" monster, you can do it without Tributing. You can only use each Pendulum Effect of "Go! - D/D/D Divine Zero King Rage" once per turn.
>
> [ Monster Effect ]
> When this card declares an attack, if your opponent's LP is 4000 or less: You can make this card gain ATK equal to your opponent's LP, until the end of this turn. Cannot be destroyed by battle, also you take no damage from battles involving this card.
> You can Tribute 1 other monster; apply 1 of these effects until the end of this turn.
> ● This card can attack directly.
> ● Your opponent cannot activate cards or effects in the Spell & Trap Zones.
> ● Your opponent cannot activate card effects in their hand or GY.

**Notes:**
- DARK Fiend Pendulum Level 10, 0/0, Scale 0. Pendulum Effect: **you take no effect damage** (Dark Contracts, Gilgamesh, Abyss Ragnarok's Pendulum Effect), and you can Normal Summon a Level 5+ D/D without Tributing.
- Monster: Tribute another monster for direct attacks or to stop their Spell/Trap Zone or hand/GY activations; gains ATK equal to their LP when it attacks if they have 4000 or less.

#### D/D/D Oblivion King Abyss Ragnarok — ×1

- Password **74069667** · Pendulum Effect · DARK · Fiend · Level 8 · Pendulum Scale 5 · ATK 2200 / DEF 3000 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> If you Special Summon a "D/D" monster(s), except during the Damage Step: You can target 1 "D/D" monster in your Graveyard; any battle damage your opponent takes becomes halved for the rest of this turn, also Special Summon that monster, and if you do, take 1000 damage. You can only use this effect of "D/D/D Oblivion King Abyss Ragnarok" once per turn.
>
> [ Monster Effect ]
> If this card is Normal or Special Summoned: You can target 1 "D/D/D" monster in your Graveyard; Special Summon it. You can only use this effect of "D/D/D Oblivion King Abyss Ragnarok" once per turn. Once per turn: You can Tribute 1 other "D/D" monster, then target 1 monster your opponent controls; banish it.

**Notes:**
- DARK Fiend Pendulum Level 8, 2200/3000, Scale 5. Normal or Special Summoned: revive a D/D/D from the GY. Once per turn: Tribute another D/D to banish one of their monsters.
- Pendulum Effect: when you Special Summon a D/D, revive a D/D from the GY (you take 1000, their battle damage halved).

### 6.2 D/D support monsters

#### D/D Defense Soldier — ×1

- Password **93317313** · Effect · DARK · Fiend · Level 4 · ATK 0 / DEF 1800 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> You can activate 1 of these effects;
> ● Target 1 "D/D" card in your Pendulum Zone; Special Summon it.
> ● Banish 1 "D/D" monster from your GY; if your "D/D/D" monster attacks this turn, your opponent cannot activate cards or effects until the end of the Damage Step.
> You can banish this card from your GY; add 1 "D/D" Pendulum Monster from your face-up Extra Deck or GY to your hand. You can only use each effect of "D/D Defense Soldier" once per turn.

**Notes:**
- DARK Fiend Level 4, 0/1800 (not a Pendulum). One of: Special Summon a D/D card from your Pendulum Zone, or banish a D/D from the GY so they can't respond when your D/D/D attacks.
- Banished from the GY: add a D/D Pendulum from the face-up Extra Deck or GY.

#### D/D Lance Soldier — ×1

- Password **67322708** · Tuner Effect · DARK · Fiend · Level 2 · ATK 400 / DEF 400 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> You can target 1 "D/D" monster you control; increase its Level by up to the number of "Dark Contract" cards in your field and GY. If this card is in your GY: You can target 1 "Dark Contract" card you control; destroy it, and if you do, Special Summon this card, but banish it when it leaves the field. You can only use each effect of "D/D Lance Soldier" once per turn.

**Notes:**
- DARK Fiend **Tuner** Level 2, the only Tuner in the deck. Raise a D/D monster's Level by up to the number of Dark Contracts in your field and GY.
- GY: destroy a Dark Contract you control to Special Summon itself (banished when it leaves the field) — which also triggers Machinex from the Extra Deck.
- Synchro routes: Lance (2) + a Level 8 D/D/D = Bright Armageddon (10); Lance + a Level 4 = Clovis (6); Lance + Alfred (6) = Siegfried (8).

#### D/D Swirl Slime — ×2

- Password **45206713** · Effect · DARK · Fiend · Level 2 · ATK 200 / DEF 200 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> If this card is in your hand: You can Fusion Summon 1 "D/D/D" Fusion Monster from your Extra Deck, using monsters from your hand as Fusion Materials, including this card. You can banish this card from your Graveyard; Special Summon 1 "D/D" monster from your hand. You can only use each effect of "D/D Swirl Slime" once per turn.

**Notes:**
- DARK Fiend Level 2. In the hand: Fusion Summon a D/D/D Fusion using monsters from the **hand** only, including itself.
- Banish from the GY: Special Summon a D/D monster from the hand.

#### D/D Necro Slime — ×1

- Password **72291412** · Effect · DARK · Fiend · Level 1 · ATK 300 / DEF 300 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> If this card is in your Graveyard: You can Fusion Summon 1 "D/D/D" Fusion Monster from your Extra Deck, by banishing Fusion Materials listed on it from your Graveyard, including this card. You can only use this effect of "D/D Necro Slime" once per turn.

**Notes:**
- DARK Fiend Level 1. In the GY: Fusion Summon a D/D/D Fusion by banishing listed materials from the GY, including itself. Copernicus or Foolish Burial sends it there.

#### D/D/D Supreme King Kaiser — ×1

- Password **44186624** · Effect · DARK · Fiend · Level 7 · ATK 2800 / DEF 2100 · TCG release 2017-01-19 · TCG F&L: **Unlimited**

> If this card is Pendulum Summoned: All face-up cards your opponent currently controls have their effects negated, until the end of this turn. Once per turn, during your Main Phase, if this card was Pendulum Summoned this turn: You can target up to 2 cards in your Spell & Trap Zones; destroy them, and if you do, for each destroyed card, this card gains 1 additional attack during each Battle Phase this turn.

**Notes:**
- DARK Fiend Level 7, 2800/2100 — **not a Pendulum Monster**, but it can be Pendulum Summoned from the hand.
- Pendulum Summoned: negate all face-up cards they control until end of turn. Then (Main Phase, that turn) destroy up to 2 cards in your Spell & Trap Zones for 1 extra attack each.
- Destroying your own Dark Contract this way triggers Machinex from the face-up Extra Deck. Against an empty board, 3 attacks of 2800 = 8400.

### 6.3 Dark Contracts & D/D Spells/Traps

#### Dark Contract with the Gate — ×3

- Password **46372010** · **Continuous Spell** · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> During your Main Phase: You can add 1 "D/D" monster from your Deck to your hand. You can only use this effect of "Dark Contract with the Gate" once per turn. Once per turn, during your Standby Phase: Take 1000 damage.

**Notes:**
- Continuous Spell. Main Phase: add a D/D monster from the Deck (once per turn). 1000 damage each of your Standby Phases.

#### Dark Contract with the Zero King — ×1

- Password **32665564** · **Continuous Spell** · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> (This card is always treated as a "D/D" card.)
> You can target 1 "D/D" card you control, except "Dark Contract with the Zero King"; destroy it, and if you do, Special Summon 1 "D/D" monster from your Deck, also you cannot Special Summon for the rest of this turn, except "D/D" monsters. You can only use this effect of "Dark Contract with the Zero King" once per turn. Once per turn, during your Standby Phase: Take 1000 damage.

**Notes:**
- Continuous Spell, always treated as a "D/D" card. Target another D/D card you control; destroy it, Special Summon a D/D monster from the Deck; D/D-only Special Summons after.
- Regular Contracts aren't "D/D" cards, so Zero King can't destroy them — but it can destroy Machinex in a Pendulum Zone (D/D/D) or a D/D monster. 1000 damage each Standby Phase.

#### Dark Contract with the Swamp King — ×1

- Password **73360025** · **Continuous Spell** · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> During your Main Phase: You can Fusion Summon 1 Fiend-Type Fusion Monster from your Extra Deck, using monsters from your hand or field as Fusion Materials. You can only use this effect of "Dark Contract with the Swamp King" once per turn. If Summoning a "D/D" Fusion Monster this way, you can also banish monsters from your Graveyard as Fusion Material. Once per turn, during your Standby Phase: Take 1000 damage.

**Notes:**
- Continuous Spell. Main Phase: Fusion Summon a Fiend Fusion using hand/field materials; for a D/D Fusion you can also banish GY materials. 1000 damage each Standby Phase.

#### Dark Contract with the Witch — ×1

- Password **9765723** · **Continuous Trap** · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> You can send 1 "D/D" or "Dark Contract" card from your hand to the Graveyard, then target 1 card on the field; destroy it. You can only use this effect of "Dark Contract with the Witch" once per turn. All Fiend-Type monsters you control gain 1000 ATK during your opponent's turn only. Once per turn, during your Standby Phase: Take 1000 damage.

**Notes:**
- Continuous **Trap**. Send a D/D or Dark Contract card from your hand to the GY, target any card on the field: destroy it (once per turn). Your Fiends gain 1000 ATK on their turn. 1000 damage each Standby Phase.
- Machinex can place it face-up from the Deck, so it is live on their first turn. Targeting your own face-up Contract with it triggers Machinex from the Extra Deck.

#### D/D/D Headhunt — ×2

- Password **91781484** · **Normal Trap** · TCG release 2022-02-10 · TCG F&L: **Unlimited**

> If you control a "D/D/D" monster: Target 1 face-up monster your opponent controls; take control of it until the End Phase of the next turn, but its effects are negated, it cannot declare an attack, also if it is a monster Special Summoned from the Extra Deck, it is also treated as a "D/D/D" monster. You can only activate 1 "D/D/D Headhunt" per turn.

**Notes:**
- Normal Trap, 1 per turn. **If you control a D/D/D monster**: take control of their face-up monster until the End Phase of the next turn; its effects are negated and it can't attack. An Extra Deck monster taken becomes a D/D/D (material for D/D/D Fusions/Xyz).

### 6.4 D/D/D Extra Deck

#### D/D/D/D Dimensional King Arc Crisis — ×1

- Password **71398055** · Fusion Pendulum Effect · DARK · Fiend · Level 12 · Pendulum Scale 13 · ATK 4000 / DEF 4000 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> [ Pendulum Effect ]
> You can target any number of "Dark Contract" cards you control; destroy them, then you can Special Summon up to that many "Doom King" Pendulum Monsters from your Deck and/or Extra Deck. You can only use this effect of "D/D/D/D Dimensional King Arc Crisis" once per turn.
>
> [ Monster Effect ]
> 4 Fiend monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum)
> Must be either Fusion Summoned, or Special Summoned (from your face-down Extra Deck) by banishing the above cards from your field and/or GY. You can only Special Summon "D/D/D/D Dimensional King Arc Crisis" once per turn this way, no matter which method you use. If this card is Special Summoned: You can negate the effects of all face-up monsters your opponent currently controls. Can attack all your opponent's monsters, once each. If this card in the Monster Zone is destroyed: You can place this card in your Pendulum Zone.

**Notes:**
- DARK Fiend Fusion Pendulum Level 12, 4000/4000, Scale 13. 4 Fiends (1 Fusion, 1 Synchro, 1 Xyz, 1 Pendulum); Fusion Summon or banish those from field/GY (once per turn either way).
- Special Summoned: negate all their face-up monsters. Attacks all their monsters. Pendulum Effect: destroy your Contracts to Special Summon that many "Doom King" Pendulums from Deck/Extra Deck.

#### D/D/D Super Doom King Purple Armageddon — ×1

- Password **84569886** · Fusion Pendulum Effect · DARK · Fiend · Level 10 · Pendulum Scale 1 · ATK 3500 / DEF 3000 · TCG release 2018-10-18 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> Once per turn, before damage calculation, if your "D/D/D" Fusion Monster battles an opponent's monster: You can make that opponent's monster lose 1000 ATK until the end of this turn (even if this card leaves the field).
>
> [ Monster Effect ]
> 2 "D/D/D" monsters
> You can target 1 Attack Position monster your opponent controls; destroy it, and if you do, inflict damage to your opponent equal to half its original ATK. You can only use this effect of "D/D/D Super Doom King Purple Armageddon" once per turn. Before damage calculation, if an opponent's monster battles: You can make its ATK become equal to its original ATK until the end of the Damage Step. If this card in the Monster Zone is destroyed: You can place this card in your Pendulum Zone.

**Notes:**
- DARK Fiend Fusion Pendulum Level 10, 3500/3000, Scale 1 (2 D/D/D monsters). Destroy their Attack Position monster and burn half its original ATK (once per turn).

#### D/D/D Wave Oblivion King Caesar Ragnarok — ×1

- Password **27873305** · Fusion Effect · DARK · Fiend · Level 10 · ATK 3200 / DEF 3000 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> 2 "D/D/D" monsters
> Once per turn, when an attack is declared involving this card: You can target 1 other "D/D" or "Dark Contract" card you control; return it to the hand, and if you do, equip 1 face-up monster your opponent controls to this card, except the battling monster. This card gains ATK equal to the combined original ATK of the monsters equipped to it by this effect.

**Notes:**
- DARK Fiend Fusion Level 10, 3200/3000 (2 D/D/D monsters). When an attack involving it is declared: bounce your D/D/Contract card to equip one of their monsters, gaining its ATK.

#### D/D/D Flame High King Genghis — ×1

- Password **16006416** · Fusion Effect · FIRE · Fiend · Level 8 · ATK 2800 / DEF 2400 · TCG release 2018-10-18 · TCG F&L: **Unlimited**

> 1 Level 5 or higher "D/D" monster + 1 "D/D" monster
> If another "D/D" monster(s) is Normal or Special Summoned to your field while you control this monster (except during the Damage Step): You can target 1 "D/D" monster in your GY; Special Summon it. You can only use this effect of "D/D/D Flame High King Genghis" once per turn. Once per your turn, when a Spell/Trap Card, or its effect, is activated (Quick Effect): You can negate the activation.

**Notes:**
- FIRE Fiend Fusion Level 8, 2800/2400 (1 Level 5+ D/D + 1 D/D). When another D/D is Summoned: revive a D/D from the GY. Once per your turn: negate a Spell/Trap activation.

#### D/D/D Alfred the Divine Sage King — ×1

- Password **11852093** · Fusion Effect · DARK · Fiend · Level 6 · ATK 1500 / DEF 2000 · TCG release 2026-02-05 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-02-05) — high fabrication risk, re-verify each session

> 2 "D/D" monsters
> During your Main Phase: You can Fusion Summon 1 "D/D/D" Fusion Monster from your Extra Deck, by shuffling its materials from your hand, field and/or banishment into the Deck. If this card is banished: You can target "Dark Contract" Continuous Spells/Traps in your GY and/or banishment, up to the number of "D/D/D" monsters you control; place them face-up on your field. You can only use each effect of "D/D/D Alfred the Divine Sage King" once per turn.

**Notes:**
- DARK Fiend Fusion Level 6, 1500/2000 (2 D/D monsters). Main Phase: Fusion Summon a D/D/D Fusion by shuffling materials from hand, field and/or banishment. Banished: place Contracts from GY/banishment face-up.

#### D/D/D Super Doom King Bright Armageddon — ×1

- Password **72402069** · Synchro Pendulum Effect · DARK · Fiend · Level 10 · Pendulum Scale 1 · ATK 3500 / DEF 3000 · TCG release 2017-07-06 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> Once per turn, when an opponent's monster declares an attack: You can target 1 "D/D/D" Synchro Monster you control; destroy as many monsters your opponent controls as possible with DEF less than or equal to the targeted monster's ATK, and if you do, inflict 1000 damage to your opponent for each monster destroyed.
>
> [ Monster Effect ]
> 1 "D/D" Tuner + 1+ non-Tuner "D/D/D" monsters
> Your opponent cannot target monsters you control with card effects. If another monster is Normal or Special Summoned while this monster is on the field (except during the Damage Step): You can make your opponent choose 1 Pendulum Monster they control, and all other monsters they currently control have their effects negated. If this card in the Monster Zone is destroyed: You can place this card in your Pendulum Zone.

**Notes:**
- DARK Fiend Synchro Pendulum Level 10, 3500/3000, Scale 1 (1 "D/D" Tuner + 1+ non-Tuner D/D/D). Lance Soldier (2) + a Level 8 D/D/D (Machinex, Abyss Ragnarok) makes it.
- They can't target your monsters with card effects. When another monster is Summoned: they choose 1 Pendulum Monster they control and the rest of their monsters are negated.

#### D/D/D Cursed King Siegfried — ×1

- Password **44852429** · Synchro Effect · DARK · Fiend · Level 8 · ATK 2800 / DEF 2200 · TCG release 2017-01-19 · TCG F&L: **Unlimited**

> 1 Tuner + 1 or more non-Tuner "D/D" monsters
> During either player's turn: You can target 1 face-up Spell/Trap Card on the field; that target has its effects negated, until the next Standby Phase. You can only use this effect of "D/D/D Cursed King Siegfried" once per turn. If this card is destroyed by battle or card effect and sent to the Graveyard: Gain 1000 LP for each "Dark Contract" card you control.

**Notes:**
- DARK Fiend Synchro Level 8, 2800/2200 (1 Tuner + 1+ non-Tuner D/D). Either turn: negate a face-up Spell/Trap until the next Standby Phase (once per turn).

#### D/D/D First King Clovis — ×1

- Password **70576413** · Synchro Effect · DARK · Fiend · Level 6 · ATK 2100 / DEF 1900 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> 1 Tuner + 1+ non-Tuner monsters
> If this card is Synchro Summoned: You can target 1 of your banished "D/D" monsters, or if a "Dark Contract" card is on the field, you can target 1 in your GY instead; Special Summon it. You can only use this effect of "D/D/D First King Clovis" once per turn. If this card is banished: You can activate this effect; if your "D/D" monster attacks a Defense Position monster this turn, inflict piercing battle damage to your opponent.

**Notes:**
- DARK Fiend Synchro Level 6, 2100/1900. Synchro Summoned: revive a banished D/D, or (with a Contract on the field) a D/D from the GY.

#### D/D/D Deviser King Deus Machinex — ×1

- Password **46593546** · Xyz Pendulum Effect · DARK · Fiend · Rank 10 · Pendulum Scale 10 · ATK 3000 / DEF 3000 · TCG release 2022-02-10 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> While you have a card in your other Pendulum Zone: You can target 1 Pendulum Monster you control or in your GY; Special Summon the card in your other Pendulum Zone, and if you do, place that targeted Pendulum Monster in your Pendulum Zone. You can only use this effect of "D/D/D Deviser King Deus Machinex" once per turn.
>
> [ Monster Effect ]
> 2 Level 10 Fiend monsters
> You can also Xyz Summon this card by using a "D/D/D" monster you control as material. (Transfer its materials to this card.) You can only control 1 "D/D/D Deviser King Deus Machinex" in your Monster Zone. Once per Chain, when a Monster Card your opponent controls activates its effect (Quick Effect): You can either detach 2 materials from this card, or destroy 1 "Dark Contract" card you control, and if you do, attach that opponent's card to this card as material. Once per turn, during your Standby Phase: You can place this card in your Pendulum Zone.

**Notes:**
- DARK Fiend Xyz Pendulum Rank 10, 3000/3000, Scale 10. 2 Level 10 Fiends, or Xyz Summoned on top of a D/D/D you control. Once per Chain: when their monster activates its effect, detach 2 or destroy your Contract to attach that monster as material.
- Destroying your Contract with it triggers Machinex from the Extra Deck.

#### D/D/D Duo-Dawn King Kali Yuga — ×1

- Password **15939229** · Xyz Effect · DARK · Fiend · Rank 8 · ATK 3500 / DEF 3000 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> 2 Level 8 "D/D" monsters
> After this card is Xyz Summoned, for the rest of this turn, other cards and their effects cannot be activated on the field, and other cards' effects on the field are negated. Once per turn, during either player's turn: You can detach 1 Xyz Material from this card; destroy all Spell and Trap Cards on the field. You can detach 1 Xyz Material from this card, then target 1 "Dark Contract" Spell/Trap Card in your Graveyard; Set that target.

**Notes:**
- DARK Fiend Xyz Rank 8, 3500/3000 (2 Level 8 D/D). After it is Xyz Summoned, other cards can't be activated on the field and other field effects are negated that turn. Detach: destroy all Spells/Traps on the field, or Set a Contract from the GY.

#### D/D/D Super Doom King Dark Armageddon — ×1

- Password **18897163** · Xyz Pendulum Effect · DARK · Fiend · Rank 8 · Pendulum Scale 1 · ATK 3500 / DEF 3000 · TCG release 2017-07-06 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> Once per turn, if you have a "D/D" card in your other Pendulum Zone: You can Special Summon 1 "D/D/D" Xyz Monster from your Extra Deck, except "D/D/D Super Doom King Dark Armageddon".
>
> [ Monster Effect ]
> 2 Level 8 "D/D/D" monsters
> Cannot be Pendulum Summoned. When this card is Xyz Summoned: You can attach 1 face-up "D/D" Pendulum Monster from your Extra Deck to this card as material. Pendulum Monsters you control cannot be destroyed by card effects. Once per turn: You can detach 1 material from this card, then target monsters your opponent controls, equal to the number of Pendulum Monsters you control; destroy them. If this card in the Monster Zone is destroyed: You can place this card in your Pendulum Zone.

**Notes:**
- DARK Fiend Xyz Pendulum Rank 8, 3500/3000, Scale 1 (2 Level 8 D/D/D). Your Pendulum Monsters can't be destroyed by card effects. Detach: destroy their monsters up to the number of Pendulum Monsters you control.

#### D/D/D Wise King Solomon — ×1

- Password **32232538** · Xyz Effect · DARK · Fiend · Rank 4 · ATK 1800 / DEF 2500 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> 2 Level 4 "D/D" monsters
> You can detach 1 material from this card; add 1 "D/D" card from your Deck to your hand. If this card is banished: You can target 1 "D/D" Effect Monster you control; that Effect Monster gains this effect until the end of this turn.
> ● If this card destroys a monster by battle: Inflict damage to your opponent equal to that monster's original ATK.
> You can only use each effect of "D/D/D Wise King Solomon" once per turn.

**Notes:**
- DARK Fiend Xyz Rank 4, 1800/2500 (2 Level 4 D/D). Detach 1: add any D/D card from the Deck.

#### D/D/D Sky King Zeus Ragnarok — ×1

- Password **30998403** · Link Effect · DARK · Fiend · Link-3 · ATK 2200 · Arrows: Bottom-Left, Bottom, Bottom-Right · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> 2+ "D/D" monsters
> You can target 1 "D/D" or "Dark Contract" card you control; destroy it, also during your Main Phase this turn, you can conduct 1 Pendulum Summon of a "D/D" monster(s) in addition to your Pendulum Summon (you can only gain this effect once per turn). When your opponent activates a monster effect in the hand (Quick Effect): You can banish 1 "D/D" monster and 1 "Dark Contract" card from your GY; negate the activation. You can only use this effect of "D/D/D Sky King Zeus Ragnarok" once per turn.

**Notes:**
- DARK Fiend Link (2+ D/D). Destroy a D/D or Dark Contract card you control: an extra D/D Pendulum Summon this turn (destroying a Contract also triggers Machinex). Quick Effect: banish a D/D + a Contract from the GY to negate a monster effect activated **in the hand** (hand traps).

#### D/D/D Abyss King Gilgamesh — ×2

- Password **9024198** · Link Effect · DARK · Fiend · Link-2 · ATK 1800 · Arrows: Bottom-Left, Bottom-Right · TCG release 2020-03-19 · TCG F&L: **Unlimited**

> 2 "D/D" monsters
> If this card is Special Summoned: You can activate this effect; you cannot Special Summon monsters for the rest of this turn, except "D/D" monsters, also place 2 "D/D" Pendulum Monsters with different names from your Deck in your Pendulum Zones, and if you do, take 1000 damage. If this Link Summoned card is destroyed by battle with an opponent's attacking monster, or by an opponent's card effect while in its owner's Monster Zone: You can Special Summon 1 "D/D" monster from your Extra Deck or GY in Defense Position. You can only use each effect of "D/D/D Abyss King Gilgamesh" once per turn.

**Notes:**
- DARK Fiend Link-2, 1800, arrows Bottom-Left / Bottom-Right (2 D/D monsters). Special Summoned: place 2 differently named D/D Pendulums from the Deck in your Pendulum Zones and take 1000 damage; D/D-only Special Summons this turn.
- Placed, not activated — a placed Machinex can't use its Contract effect that turn.

### 6.5 Generic Main Deck staples

#### Ash Blossom & Joyous Spring — ×3

- Password **14558127** · Tuner Effect · FIRE · Zombie · Level 3 · ATK 0 / DEF 1800 · TCG release 2017-05-04 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)

> When a card or effect is activated that includes any of these effects (Quick Effect): You can discard this card; negate that effect.
> ● Add a card from the Deck to the hand.
> ● Special Summon from the Deck.
> ● Send a card from the Deck to the GY.
> You can only use this effect of "Ash Blossom & Joyous Spring" once per turn.

**Notes:**
- Negates the *effect* (not the activation) of a card/effect that adds from Deck to hand, Special Summons from Deck, or sends from Deck to GY. Once per turn.
- TCG: Unlimited. The Semi-Limited status in the data is OCG-only — do not import it.

#### Infinite Impermanence — ×3

- Password **10045474** · **Normal Trap** · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> Target 1 face-up monster your opponent controls; negate its effects (until the end of this turn), then, if this card was Set before activation and is on the field at resolution, for the rest of this turn all other Spell/Trap effects in this column are negated. If you control no cards, you can activate this card from your hand.

**Notes:**
- Negates a face-up opponent monster's effects until end of turn. Hand activation only if you control **no cards** — rare in a deck that opens with Contracts.
- Column lock applies only if it was **Set before activation AND is still on the field when it resolves**.

#### One for One — ×1

- Password **2295440** · **Normal Spell** · TCG release 2009-05-02 · TCG F&L: **Limited**

> Send 1 monster from your hand to the GY; Special Summon 1 Level 1 monster from your hand or Deck.

**Notes:**
- Normal Spell, **TCG Limited**. Send a monster from the hand → Special Summon a Level 1 from the hand or Deck: **D/D Savant Kepler** (which then adds a Contract) or Necro Slime.

#### Foolish Burial — ×1

- Password **81439174** · **Normal Spell** · TCG release 2007-10-24 · TCG F&L: **Limited**

> Send 1 monster from your Deck to the Graveyard.

**Notes:**
- Normal Spell, **TCG Limited**. Send a monster from the Deck to the GY: Necro Slime (GY Fusion) or Lance Soldier (GY revival).

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Machinex loop:** Machinex in a Pendulum Zone destroyed (by Thomas, Zero King or Kaiser) goes face-up to the Extra Deck. From then on, when a face-up D/D/D or Dark Contract you control is destroyed — Witch targeting your own Contract, Lance Soldier's GY effect, Zeus Ragnarok, Deus Machinex, Kaiser — Machinex Special Summons itself and destroys 1 card. Once per turn.
- **Contract damage:** 6 Contracts can cost 1000 each per Standby Phase. Rage in a Pendulum Zone removes all of it. Copernicus (an activated Spell effect that would damage you) and Newton (Trap) can each negate one such effect once while in a Pendulum Zone — Gate, Zero King and Swamp King are Spells, Witch is a Trap. Whether the Contracts' Standby damage counts as an *activated* effect for them is a **(ruling — verify)** point.
- **Pendulum lock:** Kepler, Copernicus and Newton make every Pendulum Summon D/D-only. All the Main Deck monsters that can be Pendulum Summoned are D/D except the hand traps, so the lock costs nothing.
- **Kepler Standby destruction:** each Standby Phase Kepler's scale drops by 2 (min. 1) and destroys your non-D/D monsters with a Level ≥ that scale — for example a Headhunted monster.
- **Count Surveyor's search** finds the 0-ATK/0-DEF pieces: Kepler (adds a Contract), Copernicus (sends to GY), Machinex (DEF 0), Defense Soldier, Scale Surveyor, Rage, Newton.
- **Kaiser + Contracts:** after a Pendulum Summon, Kaiser can destroy 2 of your Spell & Trap Zone cards (a Contract, or Pendulum scales **(ruling — verify that Pendulum Zones count as Spell & Trap Zones here)**) for 2 extra attacks; a destroyed Contract also triggers Machinex.
- **Witch as interruption going first:** Machinex places it face-up from the Deck, so it can destroy a card on their first turn (cost: a D/D or Contract card from your hand).
- **Bright Armageddon** needs a "D/D" Tuner — Lance Soldier is the only one.
- **Headhunt + D/D/D Fusion/Xyz:** a stolen Extra Deck monster becomes a D/D/D, so it can be material for Caesar Ragnarok, Purple Armageddon or Dark Armageddon.
- **One for One → Kepler** (Level 1) from the Deck, which adds a Contract.

---

## 8. Game plans & sample lines

### Game plan

**One-line pitch:** Machinex or Dark Contract with the Gate starts the turn; Pendulum Summons and Contracts climb into D/D/D kings; Witch, Headhunt and Machinex (back from the Extra Deck) destroy and steal on their turn.

**Going first:** place Witch or Gate with Machinex, set up a Pendulum Scale (0/1 + 9/10), Pendulum Summon, and end on D/D/D Extra Deck monsters with Machinex face-up in the Extra Deck. Set Headhunt.

**Going second:** Kaiser Pendulum Summoned negates all their face-up cards (Line D). Ash ×3 and Impermanence ×3 are the only hand traps; Kaiser is the only true breaker (14.3% to open it in 6 cards), so going second is the deck's weak spot.

**Best opening cards:**

- **D/D/D Zero Doom Queen Machinex** ×3 — places any Contract face-up.
- **Dark Contract with the Gate** ×3 — searches a D/D monster every turn.
- **D/D Savant Kepler** ×3 — adds a Contract.
- **D/D Count Surveyor** ×3 — Special Summons itself and searches.
- **One for One** — Kepler from the Deck.

**What stops the plan:**

- **Ash Blossom** on Gate, Kepler, Count Surveyor, Copernicus, Zero King or Thomas. Machinex placing a Contract is not a search, Special Summon or send, so Ash can't stop it.
- **Spell/Trap removal** on the Contracts and scales.
- **The Standby Phase damage** of several Contracts without Rage.

_Lines checked on 2026-12-12 against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested; practise them before relying on them._

### Line A — Machinex places a Contract (one card)

**What this combo is about:** One Machinex becomes any Dark Contract from the Deck, face-up: Gate to search now, or Witch to destroy a card on their turn.

**Starting hand:** D/D/D Zero Doom Queen Machinex · **Normal Summon:** not needed

1. **Activate Machinex** in a Pendulum Zone (Scale 0).
2. Machinex's Pendulum Effect (it was activated this turn): **place Dark Contract with the Gate** face-up from the Deck.
3. Gate: **add a D/D monster** from the Deck — D/D Savant Kepler is the usual pick (Line B).

**End board:** Machinex (Scale 0) + Gate, and a D/D monster in hand.

**Key rules:**

- Going first with a full hand, pick **Witch** in step 2 instead: it destroys a card on their turn (cost: send a D/D or Contract card from your hand).
- Ash Blossom can negate step 3 but not step 2.
- Gate deals you 1000 in each of your Standby Phases.

### Line B — Machinex + Kepler into Thomas (two cards)

**What this combo is about:** Machinex places Gate, Gate finds Thomas, a 0/10 scale Pendulum Summons Thomas, and Thomas destroys Machinex for a Level 8 D/D/D from the Deck — leaving Machinex face-up in the Extra Deck, ready to come back.

**Starting hand:** D/D/D Zero Doom Queen Machinex, D/D Savant Kepler · **Normal Summon:** still free at the end

1. **Activate Machinex** in a Pendulum Zone (Scale 0) and use its Pendulum Effect: **place Dark Contract with the Gate**.
2. Gate: **add D/D Savant Thomas** (Level 8).
3. **Activate Kepler** in the other Pendulum Zone (Scale 10). Pendulum Summons are now D/D-only.
4. **Pendulum Summon Thomas** from the hand (Level 8 is between 0 and 10).
5. Thomas's effect: target **Machinex** in your Pendulum Zone; destroy it (it goes face-up to the Extra Deck), then **Special Summon D/D/D Oblivion King Abyss Ragnarok** (Level 8 D/D/D) from the Deck in Defense Position. Its effects are negated this turn.

**End board:** Thomas + Abyss Ragnarok, Kepler (Scale 10), Gate, Machinex face-up in the Extra Deck; Normal Summon unused. Next turn the open Pendulum Zone can take a new scale.

**Key rules:**

- From here, destroying any face-up Contract or D/D/D you control brings Machinex back with a destroy — e.g. Lance Soldier's GY effect, or Witch targeting your own Gate.
- With Machinex in the Extra Deck, there is only one scale left (Kepler); re-fill the Pendulum Zone before the next Pendulum Summon.
- Ash Blossom can negate step 2 or step 5.

### Line C — Machinex back from the Extra Deck

**What this combo is about:** Once Machinex is face-up in the Extra Deck (Line B), any of your Contracts being destroyed returns it as a 3000-ATK monster that destroys a card.

1. With Machinex face-up in the Extra Deck and a Dark Contract face-up on your field, **destroy that Contract** with one of: Lance Soldier's GY effect (Lance then Special Summons itself), Dark Contract with the Witch (target your own Contract), D/D/D Sky King Zeus Ragnarok, or Supreme King Kaiser after a Pendulum Summon.
2. Machinex's monster effect: **Special Summon Machinex**, then **destroy 1 card on the field** (one of theirs).

**Key rules:**

- The destroyed card must be face-up and yours, and not Machinex itself. Once per turn.
- If Machinex is later destroyed in the Monster Zone, it goes back to a Pendulum Zone.

### Line D — Going second: Kaiser

**What this combo is about:** Pendulum Summon Kaiser to negate every face-up card they control, then destroy your own back-row cards for extra attacks.

**Starting hand:** D/D/D Supreme King Kaiser, a Scale 1 card (Count Surveyor, Copernicus or Gryphon), a Scale 9/10 card (Kepler, Newton or Scale Surveyor) · **Normal Summon:** not needed

1. **Activate the two scales** (e.g. Count Surveyor 1 and Kepler 10).
2. **Pendulum Summon Kaiser** (Level 7) from the hand, with any other Level 2–9 D/D monsters in hand.
3. Kaiser was Pendulum Summoned: **all face-up cards they control are negated** until the end of the turn.
4. Main Phase: Kaiser targets **up to 2 cards in your Spell & Trap Zones** and destroys them; it gets **1 extra attack for each**. If one is a face-up Dark Contract and Machinex is face-up in the Extra Deck, Machinex comes back and destroys a card.
5. **Battle Phase:** Kaiser attacks up to 3 times (2800 each = 8400 against an empty field).

**Key rules:**

- Kaiser negates; it doesn't remove. Their monsters stay on the field as blockers.
- Headhunt (needs a D/D/D monster — Kaiser is one) can then take one of their monsters.
- Whether Pendulum Zone cards can be Kaiser's targets: **(ruling — verify)**. A face-up Contract is always a legal target.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations, attacks or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Go! - D/D/D Divine Zero King Rage | ● Your opponent cannot activate cards or effects in the Spell & Trap Zones. |
| Go! - D/D/D Divine Zero King Rage | ● Your opponent cannot activate card effects in their hand or GY. |
| D/D Savant Newton | You cannot Pendulum Summon monsters, except "D/D" monsters. |
| D/D Defense Soldier | ● Banish 1 "D/D" monster from your GY; if your "D/D/D" monster attacks this turn, your opponent cannot activate cards or effects until the end of the Damage Step. |
| D/D Savant Copernicus | You cannot Pendulum Summon monsters, except "D/D" monsters. |
| D/D Savant Kepler | You cannot Pendulum Summon monsters, except "D/D" monsters. |
| Dark Contract with the Zero King | You can target 1 "D/D" card you control, except "Dark Contract with the Zero King"; destroy it, and if you do, Special Summon 1 "D/D" monster from your Deck, also you cannot Special Summon for the rest of this turn, except "D/D" monsters. |
| D/D/D Headhunt | If you control a "D/D/D" monster: Target 1 face-up monster your opponent controls; take control of it until the End Phase of the next turn, but its effects are negated, it cannot declare an attack, also if it is a monster Special Summoned from the Extra Deck, it is also treated as a "D/D/D" monster. |
| D/D/D Headhunt | You can only activate 1 "D/D/D Headhunt" per turn. |
| D/D/D/D Dimensional King Arc Crisis | Must be either Fusion Summoned, or Special Summoned (from your face-down Extra Deck) by banishing the above cards from your field and/or GY. |
| D/D/D/D Dimensional King Arc Crisis | You can only Special Summon "D/D/D/D Dimensional King Arc Crisis" once per turn this way, no matter which method you use. |
| D/D/D Deviser King Deus Machinex | (Transfer its materials to this card.) You can only control 1 "D/D/D Deviser King Deus Machinex" in your Monster Zone. |
| D/D/D Super Doom King Dark Armageddon | Cannot be Pendulum Summoned. |
| D/D/D Abyss King Gilgamesh | If this card is Special Summoned: You can activate this effect; you cannot Special Summon monsters for the rest of this turn, except "D/D" monsters, also place 2 "D/D" Pendulum Monsters with different names from your Deck in your Pendulum Zones, and if you do, take 1000 damage. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 38 different cards (57 copies) in this build. **String matching only**: §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 57-card list |
|---|---|---|
| "D/D" | Go! - D/D/D Divine Zero King Rage, D/D Savant Newton, D/D/D Oblivion King Abyss Ragnarok, D/D Count Surveyor, D/D Savant Thomas, D/D Gryphon, D/D Defense Soldier, D/D Savant Copernicus, D/D Lance Soldier, D/D Swirl Slime, D/D Scale Surveyor, D/D Savant Kepler, Dark Contract with the Zero King, Dark Contract with the Gate, Dark Contract with the Swamp King, Dark Contract with the Witch, D/D/D Wave Oblivion King Caesar Ragnarok, D/D/D Flame High King Genghis, D/D/D Alfred the Divine Sage King, D/D/D Super Doom King Bright Armageddon, D/D/D Cursed King Siegfried, D/D/D First King Clovis, D/D/D Duo-Dawn King Kali Yuga, D/D/D Super Doom King Dark Armageddon, D/D/D Wise King Solomon, D/D/D Sky King Zeus Ragnarok, D/D/D Abyss King Gilgamesh | name-string match — 43 copies across 30 cards: Go! - D/D/D Divine Zero King Rage, D/D Savant Newton, D/D/D Zero Doom Queen Machinex, D/D/D Oblivion King Abyss Ragnarok, D/D Count Surveyor, D/D Savant Thomas, D/D Gryphon, D/D Defense Soldier, D/D Savant Copernicus, D/D Lance Soldier, D/D Swirl Slime, D/D Scale Surveyor, D/D Necro Slime, D/D Savant Kepler, D/D/D Supreme King Kaiser, D/D/D Headhunt, D/D/D/D Dimensional King Arc Crisis, D/D/D Super Doom King Purple Armageddon, D/D/D Wave Oblivion King Caesar Ragnarok, D/D/D Flame High King Genghis, D/D/D Alfred the Divine Sage King, D/D/D Super Doom King Bright Armageddon, D/D/D Cursed King Siegfried, D/D/D First King Clovis, D/D/D Deviser King Deus Machinex, D/D/D Duo-Dawn King Kali Yuga, D/D/D Super Doom King Dark Armageddon, D/D/D Wise King Solomon, D/D/D Sky King Zeus Ragnarok, D/D/D Abyss King Gilgamesh |
| "Dark Contract" | D/D Savant Newton, D/D/D Zero Doom Queen Machinex, D/D Gryphon, D/D Savant Copernicus, D/D Lance Soldier, D/D Savant Kepler, Dark Contract with the Witch, D/D/D/D Dimensional King Arc Crisis, D/D/D Wave Oblivion King Caesar Ragnarok, D/D/D Alfred the Divine Sage King, D/D/D Cursed King Siegfried, D/D/D First King Clovis, D/D/D Deviser King Deus Machinex, D/D/D Duo-Dawn King Kali Yuga, D/D/D Sky King Zeus Ragnarok | name-string match — 6 copies across 4 Main Deck cards (Gate ×3, Zero King, Swamp King, Witch) |
| "D/D/D" | D/D/D Zero Doom Queen Machinex, D/D/D Oblivion King Abyss Ragnarok, D/D Count Surveyor, D/D Savant Thomas, D/D Defense Soldier, D/D Swirl Slime, D/D Necro Slime, D/D/D Headhunt, D/D/D Super Doom King Purple Armageddon, D/D/D Wave Oblivion King Caesar Ragnarok, D/D/D Alfred the Divine Sage King, D/D/D Super Doom King Bright Armageddon, D/D/D Deviser King Deus Machinex, D/D/D Super Doom King Dark Armageddon | name-string match — 23 copies across 19 cards: Go! - D/D/D Divine Zero King Rage, D/D/D Zero Doom Queen Machinex, D/D/D Oblivion King Abyss Ragnarok, D/D/D Supreme King Kaiser, D/D/D Headhunt, D/D/D/D Dimensional King Arc Crisis, D/D/D Super Doom King Purple Armageddon, D/D/D Wave Oblivion King Caesar Ragnarok, D/D/D Flame High King Genghis, D/D/D Alfred the Divine Sage King, D/D/D Super Doom King Bright Armageddon, D/D/D Cursed King Siegfried, D/D/D First King Clovis, D/D/D Deviser King Deus Machinex, D/D/D Duo-Dawn King Kali Yuga, D/D/D Super Doom King Dark Armageddon, D/D/D Wise King Solomon, D/D/D Sky King Zeus Ragnarok, D/D/D Abyss King Gilgamesh |
| "Doom King" | D/D/D/D Dimensional King Arc Crisis | name-string match — Purple Armageddon, Bright Armageddon and Dark Armageddon (all "Super Doom King"); Arc Crisis Summons "Doom King" **Pendulum Monsters** from Deck/Extra Deck |

### Fusion Monster summon-legality check (automated)

| Fusion Monster | Materials (verbatim) | Fusion-Summon legality |
|---|---|---|
| D/D/D/D Dimensional King Arc Crisis | 4 Fiend monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum) | ✅ Fusion Summon legal (also has an alternate Special Summon method — see §6) |
| D/D/D Super Doom King Purple Armageddon | 2 "D/D/D" monsters | ✅ Fusion Summon legal (no summon restriction) |
| D/D/D Wave Oblivion King Caesar Ragnarok | 2 "D/D/D" monsters | ✅ Fusion Summon legal (no summon restriction) |
| D/D/D Flame High King Genghis | 1 Level 5 or higher "D/D" monster + 1 "D/D" monster | ✅ Fusion Summon legal (no summon restriction) |
| D/D/D Alfred the Divine Sage King | 2 "D/D" monsters | ✅ Fusion Summon legal (no summon restriction) |

No Polymerization card is in the Main Deck. Fusion Summons come from **D/D Swirl Slime** (hand), **D/D Necro Slime** (GY), **Dark Contract with the Swamp King** (hand/field, GY for D/D Fusions) and **Alfred** (shuffle from hand/field/banishment).

---

## 11. Strengths

- 13 one-card starters and 20 engine pieces: 0.3% brick rate and 86.0% to open a starter (exact odds, site model).
- Machinex turns into any Contract and comes back from the Extra Deck with a destroy every time a Contract or D/D/D is destroyed.
- On-board interaction: Witch (destroy), Headhunt ×2 (steal), Machinex (destroy), Zeus Ragnarok (negate a hand trap), Genghis (negate a Spell/Trap), Deus Machinex.
- Deep Extra Deck: Fusion, Synchro, Xyz and Link D/D/D kings for many board shapes.
- Kaiser's Pendulum Summon negates their whole face-up field.

## 12. Weaknesses

- Only 6 hand traps (Ash ×3, Imperm ×3) and one counted board breaker (Kaiser): 14.3% to open a breaker in 6 cards.
- 6 Dark Contracts, each 1000 damage per Standby Phase, unless Rage is in a Pendulum Zone.
- Ash Blossom on Gate, Kepler or Count Surveyor slows the whole line; the deck has long combos.
- Infinite Impermanence's hand activation needs an empty field, which is rare after the first turn.
- 42 cards: starter odds slightly lower than a 40-card version.

## 13. Matchup notes

- Combo: Ash ×3, Imperm ×3 from the hand; Witch, Machinex, Headhunt, Genghis and Zeus Ragnarok on board.
- Backrow-heavy decks hurt the Contracts and scales; Kali Yuga's detach destroys all Spells/Traps, and Siegfried negates one.
- Burn decks punish the Contract damage; keep Rage in a Pendulum Zone.

---

## 14. Common AI misconceptions — master list

1. Kaiser is a Pendulum Monster — FALSE: it is an Effect Monster that can be Pendulum Summoned from the hand.
2. Machinex places a Contract whenever it is in the Pendulum Zone — FALSE: only if it was *activated* this turn.
3. Machinex revives when any card is destroyed — FALSE: a face-up D/D/D or Dark Contract **you control**, other than Machinex, and only while Machinex is face-up in the Extra Deck.
4. Zero King can destroy a regular Dark Contract — FALSE: it targets a "D/D" card; only Zero King itself is treated as "D/D" among the Contracts.
5. Kepler's Pendulum lock stops D/D/D monsters — FALSE: D/D/D cards are D/D cards.
6. Headhunt works with any D/D monster — FALSE: you need a **D/D/D** monster.
7. Count Surveyor only searches 0-ATK monsters — FALSE: 0 ATK **or** 0 DEF (Machinex has 0 DEF).
8. Rage stops battle damage to you — FALSE: its Pendulum Effect stops **effect** damage; its monster effect stops battle damage from its own battles.
9. This build runs Pendragon or Different Dimension in the Main Deck — FALSE: both are in the .ydk Side Deck.

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Go! - D/D/D Divine Zero King Rage | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D Savant Newton | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Zero Doom Queen Machinex | 3 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Oblivion King Abyss Ragnarok | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D Count Surveyor | 3 | Unlimited | 3 | ✅ | Unlimited |
| D/D Savant Thomas | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D Gryphon | 3 | Unlimited | 3 | ✅ | Unlimited |
| D/D Defense Soldier | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D Savant Copernicus | 3 | Unlimited | 3 | ✅ | Unlimited |
| Ash Blossom & Joyous Spring | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| D/D Lance Soldier | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D Swirl Slime | 2 | Unlimited | 3 | ✅ | Unlimited |
| D/D Scale Surveyor | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D Necro Slime | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D Savant Kepler | 3 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Supreme King Kaiser | 1 | Unlimited | 3 | ✅ | Unlimited |
| One for One | 1 | **Limited** | 1 | ✅ | Limited |
| Foolish Burial | 1 | **Limited** | 1 | ✅ | Limited |
| Dark Contract with the Zero King | 1 | Unlimited | 3 | ✅ | Unlimited |
| Dark Contract with the Gate | 3 | Unlimited | 3 | ✅ | Unlimited |
| Dark Contract with the Swamp King | 1 | Unlimited | 3 | ✅ | Unlimited |
| Infinite Impermanence | 3 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Headhunt | 2 | Unlimited | 3 | ✅ | Unlimited |
| Dark Contract with the Witch | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D/D Dimensional King Arc Crisis | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Super Doom King Purple Armageddon | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Wave Oblivion King Caesar Ragnarok | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Flame High King Genghis | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Alfred the Divine Sage King | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Super Doom King Bright Armageddon | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Cursed King Siegfried | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D First King Clovis | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Deviser King Deus Machinex | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Duo-Dawn King Kali Yuga | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Super Doom King Dark Armageddon | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Wise King Solomon | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Sky King Zeus Ragnarok | 1 | Unlimited | 3 | ✅ | Unlimited |
| D/D/D Abyss King Gilgamesh | 2 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | Scale | ATK | DEF |
|---|---|---|---|---|---|---|---|---|
| Go! - D/D/D Divine Zero King Rage | 40227329 | Pendulum Effect | DARK | Fiend | 10 | 0 | 0 | 0 |
| D/D Savant Newton | 19302550 | Pendulum Effect | DARK | Fiend | 7 | 10 | 0 | 0 |
| D/D/D Zero Doom Queen Machinex | 20715411 | Pendulum Effect | DARK | Fiend | 8 | 0 | 3000 | 0 |
| D/D/D Oblivion King Abyss Ragnarok | 74069667 | Pendulum Effect | DARK | Fiend | 8 | 5 | 2200 | 3000 |
| D/D Count Surveyor | 5997110 | Pendulum Effect | DARK | Fiend | 8 | 1 | 2000 | 2000 |
| D/D Savant Thomas | 41546 | Pendulum Effect | DARK | Fiend | 8 | 6 | 1800 | 2600 |
| D/D Gryphon | 28406301 | Pendulum Effect | DARK | Fiend | 4 | 1 | 1200 | 1200 |
| D/D Defense Soldier | 93317313 | Effect | DARK | Fiend | 4 | — | 0 | 1800 |
| D/D Savant Copernicus | 46796664 | Pendulum Effect | DARK | Fiend | 4 | 1 | 0 | 0 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner Effect | FIRE | Zombie | 3 | — | 0 | 1800 |
| D/D Lance Soldier | 67322708 | Tuner Effect | DARK | Fiend | 2 | — | 400 | 400 |
| D/D Swirl Slime | 45206713 | Effect | DARK | Fiend | 2 | — | 200 | 200 |
| D/D Scale Surveyor | 42382265 | Pendulum Effect | DARK | Fiend | 2 | 9 | 0 | 1000 |
| D/D Necro Slime | 72291412 | Effect | DARK | Fiend | 1 | — | 300 | 300 |
| D/D Savant Kepler | 11609969 | Pendulum Effect | DARK | Fiend | 1 | 10 | 0 | 0 |
| D/D/D Supreme King Kaiser | 44186624 | Effect | DARK | Fiend | 7 | — | 2800 | 2100 |
| D/D/D/D Dimensional King Arc Crisis | 71398055 | Fusion Pendulum Effect | DARK | Fiend | 12 | 13 | 4000 | 4000 |
| D/D/D Super Doom King Purple Armageddon | 84569886 | Fusion Pendulum Effect | DARK | Fiend | 10 | 1 | 3500 | 3000 |
| D/D/D Wave Oblivion King Caesar Ragnarok | 27873305 | Fusion Effect | DARK | Fiend | 10 | — | 3200 | 3000 |
| D/D/D Flame High King Genghis | 16006416 | Fusion Effect | FIRE | Fiend | 8 | — | 2800 | 2400 |
| D/D/D Alfred the Divine Sage King | 11852093 | Fusion Effect | DARK | Fiend | 6 | — | 1500 | 2000 |
| D/D/D Super Doom King Bright Armageddon | 72402069 | Synchro Pendulum Effect | DARK | Fiend | 10 | 1 | 3500 | 3000 |
| D/D/D Cursed King Siegfried | 44852429 | Synchro Effect | DARK | Fiend | 8 | — | 2800 | 2200 |
| D/D/D First King Clovis | 70576413 | Synchro Effect | DARK | Fiend | 6 | — | 2100 | 1900 |
| D/D/D Deviser King Deus Machinex | 46593546 | Xyz Pendulum Effect | DARK | Fiend | Rank 10 | 10 | 3000 | 3000 |
| D/D/D Duo-Dawn King Kali Yuga | 15939229 | Xyz Effect | DARK | Fiend | Rank 8 | — | 3500 | 3000 |
| D/D/D Super Doom King Dark Armageddon | 18897163 | Xyz Pendulum Effect | DARK | Fiend | Rank 8 | 1 | 3500 | 3000 |
| D/D/D Wise King Solomon | 32232538 | Xyz Effect | DARK | Fiend | Rank 4 | — | 1800 | 2500 |
| D/D/D Sky King Zeus Ragnarok | 30998403 | Link Effect | DARK | Fiend | Link-3 | — | 2200 | — |
| D/D/D Abyss King Gilgamesh | 9024198 | Link Effect | DARK | Fiend | Link-2 | — | 1800 | — |

| Spell / Trap | Password | Type |
|---|---|---|
| One for One | 2295440 | Normal Spell |
| Foolish Burial | 81439174 | Normal Spell |
| Dark Contract with the Zero King | 32665564 | Continuous Spell |
| Dark Contract with the Gate | 46372010 | Continuous Spell |
| Dark Contract with the Swamp King | 73360025 | Continuous Spell |
| Infinite Impermanence | 10045474 | Normal Trap |
| D/D/D Headhunt | 91781484 | Normal Trap |
| Dark Contract with the Witch | 9765723 | Continuous Trap |

---

## 17. NOT IN THIS BUILD registry

_Text kept verbatim for reference (pulled 2026-12-12). These cards are in the .ydk's Side Deck. The owner doesn't use Side Decks, so they are not part of this build. D/D/D Dragon King Pendragon was in the Main Deck of the 2026-12-02 list._

### In the .ydk Side Deck

#### D/D/D Dragon King Pendragon — in the .ydk Side Deck (×1), not part of the build
- Password **56619314** · Effect · DARK · Fiend · Level 7 · ATK 2600 / DEF 2400 · TCG release 2015-05-28 · TCG F&L: **Unlimited**

> If this card is in your hand: You can Tribute 1 Dragon-Type monster and 1 other Fiend-Type monster from your hand and/or your side of the field; Special Summon this card. Once per turn: You can discard 1 card; this card gains 500 ATK, then you can destroy 1 Spell/Trap Card on the field. This ATK increase lasts until the end of this turn.

**Notes:**
- Side Deck only. Its hand Summon needs a **Dragon** and another Fiend to Tribute; this deck has no Dragons, which is why it left the Main Deck.

#### Dark Contract with the Different Dimension — in the .ydk Side Deck (×1), not part of the build
- Password **54936778** · **Continuous Trap** · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> Once per turn, during your Standby Phase: Take 1000 damage. You can only use each of the following effects of "Dark Contract with the Different Dimension" once per turn. You can shuffle 2 "Dark Contract" cards from your GY into the Deck, then target 1 card in your opponent's field or GY; banish it. If this card is destroyed: You can gain 500 LP, then if it was destroyed by an opponent's card effect, gain another 500 LP.

**Notes:**
- Side Deck only. Shuffle 2 Contracts from the GY to banish 1 card from their field or GY.

---

## 18. AI error log (this deck lineage)

- 2026-12-12: all card data was pulled as raw JSON and written into §6 by script; no summarizing fetch was used. Alternate-artwork passcodes 14558129 (Ash) and 2295441 (One for One) were mapped to the base card before pulling.

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 1.0 | 2026-12-12 | First guide. Built from the brother's AI_ASSISTED_mk2 .ydk (Pendragon moved to the Side Deck, Newton added vs the 2026-12-02 chat list). Lines A–D written from the verbatim text; site hand odds and score (7.19) included. |

---

**Version 1.0 · list of 2026-12-05 (AI_ASSISTED_mk2 .ydk) · Main 42 / Extra 15 verified · card data YGOPRODeck API 2026-12-12 · banlist via API (Konami 10/19/2026 list) · use this document as ground truth for this build in all future AI analyses.**
