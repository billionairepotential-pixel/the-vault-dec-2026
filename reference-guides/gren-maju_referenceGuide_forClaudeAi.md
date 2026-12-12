# Macro Cosmos / Gren Maju / Eater — AI-Consumable Reference Guide (v11.0)

| Field | Value |
|---|---|
| Version | **11.0** |
| Decklist date | 2026-12-01 (owner-submitted list — **authoritative over any other source**) |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), which carries Konami's official TCG English text. Bulk pull 2026-10-26; cards added later were pulled 2026-11-11, 2026-11-15 or 2026-11-17. The six cards new in v11.0 (Eater of Millions, Gameciel, Harpie's Feather Duster, Accesscode Talker, I:P Masquerena, Dharc the Dark Charmer, Gloomy) were pulled from the API on 2026-12-01 and cross-checked against their db.yugioh-card.com (Konami) pages the same day. Where the two differed in wording, Konami's text is used (Harpie's Feather Duster, Accesscode Talker — see §6 notes). If anything is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). |
| Banlist data | Checked against Konami's TCG Forbidden & Limited list effective 2026-10-19 (re-checked 2026-12-01). Where the API's `banlist_info` and Konami's page disagree, Konami wins. Re-check the live list before events. |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **Macro Cosmos is a Continuous TRAP; Dimensional Fissure is a Continuous SPELL; Necrovalley (×1 now) is the only Field Spell.**
2. **Inspector Boarder is LIGHT Machine** (not EARTH).
3. **Your floodgates hit your own cards** — see the Self-Interference Matrix in §7. The deck runs **no monster hand traps**: all interaction is Spells/Traps (Infinite Impermanence ×3, Evenly Matched ×3, Solemn Strike ×2, Solemn Judgment, Harpie's Feather Duster, Raigeki, Super Polymerization ×3), which work under your own Boarder.
4. **Eater of Millions and Gameciel enter by Summon procedure, not by an activated effect** — your own Inspector Boarder does not stop either Summon **(ruling — verify)**. Eater's battle banish **is** an activated effect and does count against Boarder.
5. **Eater of Millions counts only FACE-DOWN banished cards — on both sides of the field. Gren Maju counts only YOUR banished cards, face-up and face-down.** Macro Cosmos and Dimensional Fissure banish face-up, so they feed Gren Maju but not Eater.
6. **Eater cannot be used as material for a Fusion, Synchro or Xyz Summon** — Super Polymerization (yours or theirs) can't use it. It **can** be Link Material.
7. **Pot of Duality and Card of Demise forbid Special Summons** that turn (no Orochi, Eater, Gameciel, Super Polymerization or Link Summons); **Pot of Prosperity forbids drawing by card effects** that turn.
8. **The Extra Deck is a shared budget:** Eater (5+ from hand/field/Extra), Pot of Prosperity (3/6) and Gizmek Orochi's destroy (3) all banish Extra Deck cards face-down. See §7.
9. **Dead text in this build:** Macro Cosmos's Helios Summon; Necrovalley's Gravekeeper's boost; Gameciel's Kaiju-Counter negate (nothing here places Kaiju Counters); Dharc's GY revive whenever Macro Cosmos, Dimensional Fissure or Necrovalley is face-up.

---

## 2. Lineage & changes

v11.0 applies the owner-submitted 2026-12-01 list. The floodgate count drops from 12 to 10 (Necrovalley 3 → 1), the Lightning Storms and Nibiru — both switched off by the deck's own cards — are cut, and two Summon-procedure monsters (Eater of Millions, Gameciel) plus Harpie's Feather Duster come in. In the Extra Deck the three Fallen of Albaz Fusions (fodder unless the opponent played Albaz) become a Link package: I:P Masquerena, Accesscode Talker and Dharc the Dark Charmer, Gloomy.

**Programmatic diff vs the v10.0 list (2026-11-17):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Necrovalley | 3 | 1 | ↓ |
| Main | Lightning Storm | 2 | 0 | CUT → NOT IN THIS BUILD |
| Main | Nibiru, the Primal Being | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Eater of Millions | 0 | 2 | NEW |
| Main | Gameciel, the Sea Turtle Kaiju | 0 | 2 | NEW |
| Main | Harpie's Feather Duster | 0 | 1 | NEW |
| Extra | Titaniklad the Ash Dragon | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Alba-Lenatus the Abyss Dragon | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Brigrand the Glory Dragon | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Accesscode Talker | 0 | 1 | NEW (returns; cut in v7.0) |
| Extra | I:P Masquerena | 0 | 1 | NEW |
| Extra | Dharc the Dark Charmer, Gloomy | 0 | 1 | NEW |

**Why (owner session 2026-12-01):**
- Necrovalley ×3 overlapped Macro Cosmos (with Macro up nothing reaches the GY) and negated your own Orochi's GY Summon; extra copies were the main source of floodgate-on-floodgate bricks.
- Lightning Storm is dead once any of your cards is face-up; Nibiru can't be activated under your own Boarder with no monster card type on the field.
- Eater raises the monster count (9 → 12), feeds Gren Maju and is immune to Super Polymerization. Gameciel removes a boss without targeting or destroying and leaves your field empty for Inspector Boarder.
- The Link package turns your own monsters (Eater, Orochi, Gren Maju) into Masquerena or Dharc → S:P Little Knight (or Masquerena + Dharc → Accesscode Talker), and gives Boarder a Link type slot when you want to activate your own effects.

**Earlier history (kept for reference):**

v10.0 (2026-11-17): Mirrorjade the Iceblade Dragon ×2 moved to the Metalmorph deck, replaced by Khaos Starsource Dragon and Brigrand the Glory Dragon. Corrected that the Albaz Fusions were live through Super Polymerization using the opponent's Fallen of Albaz.

v9.0 (2026-11-15): Clockwork Night ×2, Decisive Battle of Golgonda ×2 and Fallen of Albaz cut for Lightning Storm ×2, a third Evenly Matched, a third Dimensional Fissure and a second Solemn Strike. Brigrand → Favorite HERO Flame Wingman.

---

## 3. Deck overview

**Archetype:** Floodgate control (Macro Cosmos, Dimensional Fissure, Necrovalley, Inspector Boarder) with two banish-scaling beaters (Gren Maju Da Eiza, Eater of Millions), Super Polymerization removal, a going-second breaker suite (Evenly Matched, Gameciel, Raigeki, Harpie's Feather Duster) and a small generic Link package.

**Win conditions:** Gren Maju (ATK = your banished cards × 400) fed by Pot of Desires (+10), Gizmek Orochi (+8 / +3), Pot of Prosperity (+3/+6), Eater's Summon cost (+5 or more), Macro Cosmos and Dimensional Fissure; Eater of Millions (100 per face-down banished card, either side); floodgate lock; Super Polymerization removal; Accesscode Talker as a Link finisher.

---

## 4. Decklist & count verification

**Main Deck: 40** = 12 Monsters + 16 Spells + 12 Traps ✅  
**Extra Deck: 15** = 8 Fusion + 6 Link + 1 Xyz ✅  
_Counts computed programmatically from the 2026-12-01 list._

### Main Deck (40)

**Monsters (12)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 3 | Gren Maju Da Eiza | Effect | FIRE / Fiend | 3 | ? / ? |
| 2 | Gizmek Orochi, the Serpentron Sky Slasher | Effect | DARK / Machine | 8 | 2450 / 2450 |
| 3 | Inspector Boarder | Effect | LIGHT / Machine | 4 | 2000 / 2000 |
| 2 | Eater of Millions | Effect | DARK / Fiend | 1 | ? / ? |
| 2 | Gameciel, the Sea Turtle Kaiju | Effect | WATER / Aqua | 8 | 2200 / 3000 |

**Spells (16)**

| Qty | Card | Type |
|---|---|---|
| 1 | Raigeki | **Normal Spell** |
| 2 | Pot of Desires | **Normal Spell** |
| 1 | Card of Demise | **Normal Spell** |
| 1 | Pot of Prosperity | **Normal Spell** |
| 3 | Pot of Duality | **Normal Spell** |
| 1 | Harpie's Feather Duster | **Normal Spell** |
| 3 | Super Polymerization | **Quick-Play Spell** |
| 1 | Necrovalley | **Field Spell** |
| 3 | Dimensional Fissure | **Continuous Spell** |

**Traps (12)**

| Qty | Card | Type |
|---|---|---|
| 3 | Evenly Matched | **Normal Trap** |
| 3 | Infinite Impermanence | **Normal Trap** |
| 3 | Macro Cosmos | **Continuous Trap** |
| 1 | Solemn Judgment | **Counter Trap** |
| 2 | Solemn Strike | **Counter Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 1 | Mudragon of the Swamp | Fusion | WATER / Wyrm | Lv 4 | 1900 / 1600 | 2 monsters with the same Attribute but different Types |
| 1 | Garura, Wings of Resonant Life | Fusion | DARK / Winged Beast | Lv 6 | 1500 / 2400 | 2 monsters with the same Type and Attribute, but different names |
| 1 | Favorite HERO Flame Wingman | Fusion | WIND / Warrior | Lv 6 | 2100 / 1200 | 2 monsters with the same Type but different Attributes |
| 1 | Earth Golem @Ignister | Fusion | EARTH / Cyberse | Lv 7 | 2300 / 2000 | 1 Cyberse monster + 1 Link Monster |
| 1 | Starving Venom Fusion Dragon | Fusion | DARK / Dragon | Lv 8 | 2800 / 2000 | 2 DARK monsters on the field, except Tokens |
| 1 | Khaos Starsource Dragon | Fusion | LIGHT / Dragon | Lv 8 | 2500 / 2500 | 1 LIGHT or DARK Dragon monster + 1 Dragon monster |
| 1 | World Chalice Guardragon Almarduke | Fusion | WIND / Dragon | Lv 9 | 3000 / 2600 | 3 Link Monsters |
| 1 | Predaplant Dragostapelia | Fusion | DARK / Plant | Lv 8 | 2700 / 1900 | 1 Fusion Monster + 1 DARK monster |
| 1 | Super Starslayer TY-PHON - Sky Crisis | Xyz | DARK / Fiend | Rank 12 | 2900 / 2900 | 2 Level 12 monsters |
| 1 | S:P Little Knight | Link | DARK / Warrior | Link-2 | 1600 / — | 2 Effect Monsters |
| 1 | Knightmare Phoenix | Link | FIRE / Fiend | Link-2 | 1900 / — | 2 monsters with different names |
| 1 | Knightmare Unicorn | Link | DARK / Fiend | Link-3 | 2200 / — | 2+ monsters with different names |
| 1 | Accesscode Talker | Link | DARK / Cyberse | Link-4 | 2300 / — | 2+ Effect Monsters |
| 1 | I:P Masquerena | Link | DARK / Cyberse | Link-2 | 800 / — | 2 non-Link Monsters |
| 1 | Dharc the Dark Charmer, Gloomy | Link | DARK / Spellcaster | Link-2 | 1850 / — | 2 monsters, including a DARK monster |

---

## 5. Engine map

**Floodgates (10)** — Macro Cosmos ×3, Dimensional Fissure ×3, Inspector Boarder ×3, Necrovalley ×1
: GY, monster-effect and Type locks.

**Banish beaters & fuel** — Gren Maju Da Eiza ×3, Eater of Millions ×2, Gizmek Orochi, the Serpentron Sky Slasher ×2, Pot of Desires ×2, Pot of Prosperity ×1
: Two scaling beaters and what feeds them.

**Dig** — Pot of Duality ×3, Card of Demise ×1
: Find the floodgates.

**Going-second breakers (10)** — Evenly Matched ×3, Super Polymerization ×3, Gameciel, the Sea Turtle Kaiju ×2, Raigeki ×1, Harpie's Feather Duster ×1
: 84.5% to hold at least one in a 6-card opening hand.

**Super Polymerization targets** — Mudragon of the Swamp, Garura, Wings of Resonant Life, Favorite HERO Flame Wingman, Earth Golem @Ignister, Starving Venom Fusion Dragon, Khaos Starsource Dragon, World Chalice Guardragon Almarduke, Predaplant Dragostapelia

**Generic Main Deck staples** — Infinite Impermanence ×3, Solemn Judgment ×1, Solemn Strike ×2

**Link package & Extra Deck toolbox** — I:P Masquerena, Accesscode Talker, Dharc the Dark Charmer, Gloomy, S:P Little Knight, Knightmare Phoenix, Knightmare Unicorn, Super Starslayer TY-PHON - Sky Crisis

**Interaction total:** 16 pieces (Impermanence ×3, Evenly Matched ×3, Super Polymerization ×3, Gameciel ×2, Solemn Strike ×2, Solemn Judgment, Raigeki, Harpie's Feather Duster) — 96.5% to open at least one in 6 cards.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text._

### 6.1 Floodgates

#### Macro Cosmos — ×3

- Password **30241314** · **Continuous Trap** · TCG release 2006-05-17 · TCG F&L: **Unlimited**

> When this card resolves: You can Special Summon 1 "Helios - The Primordial Sun" from your hand or Deck. While this card is face-up on the field, any card sent to the Graveyard is banished instead.

**Notes:**
- Symmetric banish-instead-of-GY. Send-to-GY **costs** are still payable (banished instead). Helios clause dead. Shuts off your Garura draw.
- Banishes **face-up** — feeds Gren Maju, not Eater of Millions.
- Their GY stays empty, so Dharc's revive and Accesscode's "from GY" option have nothing to use.

#### Dimensional Fissure — ×3

- Password **81674782** · **Continuous Spell** · TCG release 2006-05-17 · TCG F&L: **Unlimited**

> Any monster sent to the Graveyard is banished instead.

**Notes:**
- Continuous Spell: it works the turn you draw it, where Macro Cosmos (a Trap) has to be Set first.
- Monsters only — Spells and Traps still go to the GY. It affects both players, and each of your monsters it banishes (face-up) adds 400 ATK to Gren Maju.
- Like Macro Cosmos it shuts off your own Garura draw, Orochi's GY Summon and Dharc's revive.

#### Inspector Boarder — ×3

- Password **15397015** · Effect · LIGHT · Machine · Level 4 · ATK 2000 / DEF 2000 · TCG release 2018-02-01 · TCG F&L: **Unlimited**

> Cannot be Normal or Special Summoned if you control a monster. Neither player can activate monster effects unless the number of monster effects that player has previously activated that turn is less than the number of monster card types currently on the field (Ritual, Fusion, Synchro, Xyz, Pendulum, and Link). (If an effect's activation was negated, it still counts toward the total for that turn. Only count effects that were activated while this monster was face-up on the field.)

**Notes:**
- LIGHT. Must be your first monster. **Neither player** may activate more monster effects per turn than the number of monster card types on **both** fields.
- After Gameciel goes to the opponent's field you control no monsters, so Boarder can still be Summoned.
- A Link Monster of yours (Masquerena, Accesscode, Dharc, S:P, Knightmares) opens one "Link" slot — for both players.

#### Necrovalley — ×1

- Password **47355498** · **Field Spell** · TCG release 2003-07-18 · TCG F&L: **Unlimited**

> All "Gravekeeper's" monsters gain 500 ATK and DEF. Cards in the Graveyard cannot be banished. Negate any card effect that would move a card in the Graveyard to a different place. Negate any card effect that changes Types or Attributes in the Graveyard.

**Notes:**
- GY cards can't be banished (banish-from-GY costs become unpayable — including Accesscode's "from GY" option); negates effects that move GY cards (your Orochi's GY Summon, Dharc's revive). Does **not** stop GY effects that act on the Deck (Garura's draw).
- Down to one copy: it is the GY lock that works for Spells/Traps on the turn you draw it, when Macro Cosmos isn't available.

### 6.2 Banish beaters & fuel

#### Gren Maju Da Eiza — ×3

- Password **36584821** · Effect · FIRE · Fiend · Level 3 · ATK ? / DEF ? · TCG release 2004-03-01 · TCG F&L: **Unlimited**

> This card's ATK/DEF are each equal to the number of your banished cards x 400.

**Notes:**
- Counts **your** banished cards, face-up and face-down; continuous effect (unaffected by Boarder/TY-PHON). 8 banished = 3200, 10 = 4000, 15 = 6000.
- Normal Summoned (Level 3, no tribute) — it competes with Inspector Boarder for the Normal Summon.

#### Eater of Millions — ×2 _(new in v11.0)_

- Password **63845230** · Effect · DARK · Fiend · Level 1 · ATK ? / DEF ? · TCG release 2017-02-09 · TCG F&L: **Unlimited**

> Cannot be Normal Summoned/Set. Must be Special Summoned (from your hand) by banishing 5 or more cards from your hand, field, and/or Extra Deck, face-down. This card gains 100 ATK/DEF for each face-down banished card. This card cannot be Tributed, nor used as material for a Fusion, Synchro, or Xyz Summon. Once per turn, at the start of the Damage Step, if this card battles an opponent's monster: You can banish that opponent's monster, face-down.

**Notes:**
- Nomi-style Summon procedure — not an activated effect, so your own Boarder doesn't stop it **(ruling — verify)**. Pot of Duality / Card of Demise turns do stop it (Special Summon).
- The cost (5+ face-down) adds 5+ to Gren Maju. Usually paid from the Extra Deck — it shares that budget with Prosperity and Orochi (§7).
- Its ATK counts **every face-down banished card on both sides**: Pot of Desires (+10), Orochi (+8 / +3), Prosperity (+3/+6), its own cost, Evenly Matched (the opponent's cards go face-down) and its own battle banish. Macro Cosmos / Dimensional Fissure banish face-up and don't count.
- Cannot be Tributed or used as Fusion/Synchro/Xyz material — immune to Kaiju, Lava Golem-style Tributes and the opponent's Super Polymerization. Also means **your** Super Polymerization and Flame Wingman can't use it.
- It **can** be Link Material: Masquerena, Accesscode, Dharc, S:P, Knightmares.
- The battle banish is an activated effect (counts against Inspector Boarder).

#### Gizmek Orochi, the Serpentron Sky Slasher — ×2

- Password **71197066** · Effect · DARK · Machine · Level 8 · ATK 2450 / DEF 2450 · TCG release 2019-07-25 · TCG F&L: **Unlimited**

> If this card is in your hand or GY (Quick Effect): You can banish 8 cards from the top of your Deck face-down; Special Summon this card. You can banish 3 cards from your Extra Deck face-down, then target 1 face-up monster on the field; destroy it. You can only use 1 "Gizmek Orochi, the Serpentron Sky Slasher" effect per turn, and only once that turn.

**Notes:**
- Hard once per turn across both effects. Hand Quick-Effect Summon (+8 face-down: Gren Maju +3200, Eater +800). Its **GY** Summon is negated by your own Necrovalley (and under Macro Cosmos it never reaches the GY). Activated effects — blocked under Boarder with no type slot open.

#### Pot of Desires — ×2

- Password **35261759** · **Normal Spell** · TCG release 2016-08-04 · TCG F&L: **Unlimited**

> Banish 10 cards from the top of your Deck, face-down; draw 2 cards. You can only activate 1 "Pot of Desires" per turn.

**Notes:**
- +10 face-down banished (Gren Maju +4000, Eater +1000). Not with Prosperity the same turn.

#### Pot of Prosperity — ×1

- Password **84211599** · **Normal Spell** · TCG release 2021-02-04 · TCG F&L: **Limited**

> Banish 3 or 6 cards of your choice from your Extra Deck, face-down; for the rest of this turn after this card resolves, any damage your opponent takes is halved, also excavate cards from the top of your Deck equal to the number of cards banished, add 1 excavated card to your hand, place the rest on the bottom of your Deck in any order. You can only activate 1 "Pot of Prosperity" per turn. You cannot draw cards by card effects the turn you activate this card.

**Notes:**
- Banish 3 or 6 from the Extra Deck face-down; excavate that many, add 1. **You cannot draw by card effects the rest of that turn**; opponent's damage halved. Does not forbid Special Summons. TCG: **Limited**.

### 6.3 Dig

#### Pot of Duality — ×3

- Password **98645731** · **Normal Spell** · TCG release 2010-08-07 · TCG F&L: **Unlimited**

> Excavate the top 3 cards of your Deck, add 1 of them to your hand, also, after that, shuffle the rest back into your Deck. You can only activate 1 "Pot of Duality" per turn. You cannot Special Summon during the turn you activate this card.

**Notes:**
- Excavate 3, add 1. **No Special Summons that turn** — no Orochi, Eater, Gameciel, Super Polymerization or Link Summons. Fine for the turn-one lock (Boarder is Normal Summoned).

#### Card of Demise — ×1

- Password **59750328** · **Normal Spell** · TCG release 2016-04-14 · TCG F&L: **Limited** (OCG: Unlimited — do not import)

> Draw until you have 3 cards in your hand, also for the rest of this turn after this card resolves, your opponent takes no damage. During the End Phase of this turn, send your entire hand to the GY. You can only activate 1 "Card of Demise" per turn. You cannot Special Summon during the turn you activate this card.

**Notes:**
- No Special Summons and no damage to the opponent that turn. Set your Traps before the End Phase — the hand dump is banished (face-up) under Macro Cosmos.

### 6.4 Going-second breakers

#### Gameciel, the Sea Turtle Kaiju — ×2 _(new in v11.0)_

- Password **55063751** · Effect · WATER · Aqua · Level 8 · ATK 2200 / DEF 3000 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> You can Special Summon this card (from your hand) to your opponent's field in Attack Position, by Tributing 1 monster they control. If your opponent controls a "Kaiju" monster, you can Special Summon this card (from your hand) in Attack Position. You can only control 1 "Kaiju" monster. When your opponent activates a card or effect, except "Gameciel, the Sea Turtle Kaiju" (Quick Effect): You can remove 2 Kaiju Counters from anywhere on the field; negate the activation, and if you do, banish that card.

**Notes:**
- Summon procedure — not an activated effect, so Inspector Boarder doesn't stop it **(ruling — verify)**. Tributing doesn't target or destroy, so it gets through protection.
- It lands on **their** field: you still control no monsters, so you can Normal Summon Inspector Boarder afterwards. At 2200 ATK, Gren Maju with 6+ banished runs over it.
- No card in this deck places Kaiju Counters: its negate is dead text on both sides.
- Not on a Pot of Duality / Card of Demise turn (Special Summon). The Tributed monster is banished under Macro Cosmos (their banished, not yours).
- WATER / Aqua on their field: a possible Super Polymerization material (e.g. Mudragon with another of their WATER monsters of a different Type).

#### Evenly Matched — ×3

- Password **15693423** · **Normal Trap** · TCG release 2017-10-19 · TCG F&L: **Unlimited**

> At the end of the Battle Phase, if your opponent controls more cards than you do: You can make your opponent banish cards from their field face-down so they control the same number of cards as you do. If you control no cards, you can activate this card from your hand.

**Notes:**
- End of the Battle Phase only; the opponent chooses which cards to keep and banishes the rest face-down — each one adds 100 ATK to Eater of Millions. Hand activation only if you control no cards.

#### Raigeki — ×1

- Password **12580477** · **Normal Spell** · TCG release 2002-03-08 · TCG F&L: **Unlimited**

> Destroy all monsters your opponent controls.

**Notes:**
- TCG: Unlimited (the Forbidden tag in the data is the GOAT format, not Advanced).

#### Harpie's Feather Duster — ×1 _(new in v11.0)_

- Password **18144507** · **Normal Spell** · TCG release 2003-04-15 · TCG F&L: **Limited**

> Destroy all Spells and Traps your opponent controls.

**Notes:**
- Konami's current wording (db.yugioh-card.com, checked 2026-12-01). The API returns the older "Destroy all Spell and Trap Cards your opponent controls." — same effect; Konami wins.
- Unlike the cut Lightning Storm it has no condition: it works with your floodgates face-up. A Spell, so Boarder doesn't affect it. TCG: **Limited** (GOAT-format Forbidden tag does not apply).

### 6.5 Super Polymerization & targets

#### Super Polymerization — ×3

- Password **48130397** · **Quick-Play Spell** · TCG release 2008-01-26 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)

> Discard 1 card; Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from either field as Fusion Material. Neither player can activate cards or effects in response to this card's activation.

**Notes:**
- **Quick-Play Spell with a 1-card discard cost.** Uses monsters on **either** field; neither player can respond. The discard is banished under Macro Cosmos (+1 Gren Maju).
- Cannot use Eater of Millions (either player's). Fusion Monsters whose text says they *must be Special Summoned by sending/banishing* the listed cards are **not** legal targets.

#### Mudragon of the Swamp — ×1

- Password **54757758** · Fusion · WATER · Wyrm · Level 4 · ATK 1900 / DEF 1600 · TCG release 2018-08-30 · TCG F&L: **Unlimited**

> 2 monsters with the same Attribute but different Types
> Your opponent cannot target this card, or monsters on the field with the same Attribute as this card, with card effects. Once per turn (Quick Effect): You can declare 1 Attribute; this card becomes that Attribute until the end of this turn.

**Notes:**
- WATER / **Wyrm** / Fusion / Level 4 / 1900 / 1600. Declaring FIRE protects Gren Maju from targeting (Quick Effect — counts against Boarder).

#### Garura, Wings of Resonant Life — ×1

- Password **11765832** · Fusion · DARK · Winged Beast · Level 6 · ATK 1500 / DEF 2400 · TCG release 2022-08-04 · TCG F&L: **Unlimited**

> 2 monsters with the same Type and Attribute, but different names
> Any battle damage your opponent takes from battles involving this card is doubled. If this card is sent to the GY: You can draw 1 card. You can only use this effect of "Garura, Wings of Resonant Life" once per turn.

**Notes:**
- Own-field pair now possible: **I:P Masquerena + Accesscode Talker** (both DARK Cyberse, different names). Draw is shut off by Macro Cosmos / Dimensional Fissure.

#### Favorite HERO Flame Wingman — ×1

- Password **13243124** · Fusion · WIND · Warrior · Level 6 · ATK 2100 / DEF 1200 · TCG release 2026-09-04 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-09-04) — high fabrication risk, re-verify each session

> 2 monsters with the same Type but different Attributes
> (This card is always treated as an "Elemental HERO" card.)
> When an attack is declared involving this card and a monster with 2200 or more ATK: You can make this card gain 1000 ATK, then you can Special Summon 1 Level 4 or lower monster from your hand in Defense Position. If a monster(s) was destroyed by battle this turn (Quick Effect): You can Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from your hand or field. You can only use each effect of "Favorite HERO Flame Wingman" once per turn.

**Notes:**
- Own pair: **Inspector Boarder (LIGHT Machine) + Gizmek Orochi (DARK Machine)**. Eater (DARK Fiend) + Gren Maju (FIRE Fiend) would qualify on Type/Attribute, but Eater can't be Fusion material.
- Both effects are monster effects (count against Boarder).

#### Earth Golem @Ignister — ×1

- Password **62111090** · Fusion · EARTH · Cyberse · Level 7 · ATK 2300 / DEF 2000 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> 1 Cyberse monster + 1 Link Monster
> After this card is Fusion Summoned, you take no damage for the rest of this turn. If this card attacks a monster that was Special Summoned from the Extra Deck, this card gains ATK equal to its original ATK during the Damage Step only. When this card is destroyed by battle: You can target 1 Cyberse monster in your GY, except "Earth Golem @Ignister"; Special Summon it. You can only use this effect of "Earth Golem @Ignister" once per turn.

**Notes:**
- Now also an own-field target: Masquerena or Accesscode (Cyberse Links) + any other Link. Revival is dead under Macro Cosmos / Necrovalley.

#### Starving Venom Fusion Dragon — ×1

- Password **41209827** · Fusion · DARK · Dragon · Level 8 · ATK 2800 / DEF 2000 · TCG release 2016-11-03 · TCG F&L: **Unlimited**

> 2 DARK monsters on the field, except Tokens
> If this card is Fusion Summoned: You can make this card gain ATK equal to 1 opponent's Special Summoned monster, until the end of this turn. Once per turn: You can target 1 Level 5 or higher monster your opponent controls; until the End Phase, this card's name becomes that monster's original name, and replace this effect with that monster's original effects. If this Fusion Summoned card is destroyed: You can destroy all your opponent's Special Summoned monsters.

**Notes:**
- Field materials only. Own DARKs: Orochi, Dharc, Masquerena, Accesscode, S:P, Knightmare Unicorn (not Eater). Not "Starving Venom Fusion Dragon, Four Heavenly Dragons" and not the Forbidden "Supreme King Dragon Starving Venom".

#### Khaos Starsource Dragon — ×1

- Password **72578374** · Fusion · LIGHT · Dragon · Level 8 · ATK 2500 / DEF 2500 · TCG release 2024-07-27 · TCG F&L: **Unlimited**

> 1 LIGHT or DARK Dragon monster + 1 Dragon monster
> If this card is Fusion Summoned: You can target cards your opponent controls, up to the number of LIGHT and DARK monsters used as this card's material; destroy them. If this card is banished: You can target 1 Level 4 LIGHT or DARK Dragon monster you control; its Level becomes 8. You can only use each effect of "Khaos Starsource Dragon" once per turn.

**Notes:**
- Opponent-dependent (no Dragons here): two of their Dragons, one LIGHT or DARK. Destroys up to 2 of their cards.

#### World Chalice Guardragon Almarduke — ×1

- Password **95793022** · Fusion · WIND · Dragon · Level 9 · ATK 3000 / DEF 2600 · TCG release 2019-05-02 · TCG F&L: **Unlimited**

> 3 Link Monsters
> Must first be either Fusion Summoned, or Special Summoned from your Extra Deck by Tributing the above cards you control (in which case you do not use "Polymerization"). This card can attack all monsters your opponent controls once each. When an attack is declared involving this card and an opponent's Link Monster: You can banish 1 Link Monster with the same Link Rating as that monster from your field or GY; destroy that opponent's monster, and if you do, inflict damage to your opponent equal to its original ATK.

**Notes:**
- Any 3 Links on either field (yours now count). Its GY banish is blocked by Necrovalley.

#### Predaplant Dragostapelia — ×1

- Password **69946549** · Fusion · DARK · Plant · Level 8 · ATK 2700 / DEF 1900 · TCG release 2018-10-18 · TCG F&L: **Unlimited**

> 1 Fusion Monster + 1 DARK monster
> Once per turn (Quick Effect): You can target 1 face-up monster your opponent controls; place 1 Predator Counter on it, and if it is Level 2 or higher, it becomes Level 1 as long as it has a Predator Counter. Negate the activated effects of your opponent's monsters that have Predator Counters.

### 6.6 Link package & Extra Deck toolbox

#### I:P Masquerena — ×1 _(new in v11.0)_

- Password **65741786** · Link · DARK · Cyberse · Link-2 · ATK 800 · Arrows: Bottom-Left, Bottom-Right · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> 2 non-Link Monsters
> During your opponent's Main Phase, you can (Quick Effect): Immediately after this effect resolves, Link Summon 1 Link Monster using materials you control, including this card. You can only use this effect of "I:P Masquerena" once per turn. A Link Monster that used this card as material cannot be destroyed by your opponent's card effects.

**Notes:**
- Own materials: Eater + Orochi, Eater + Gren Maju, Orochi + Gren Maju. **Don't use Inspector Boarder** — that ends your lock.
- On the field it opens a Link slot under Boarder (1 monster-effect activation per player per turn); its Quick Effect uses that slot.

#### Accesscode Talker — ×1 _(new in v11.0; cut in v7.0)_

- Password **86066372** · Link · DARK · Cyberse · Link-4 · ATK 2300 · Arrows: Top, Left, Right, Bottom · TCG release 2020-04-30 · TCG F&L: **Unlimited**

> 2+ Effect Monsters
> Your opponent cannot activate cards or effects in response to this card's effect activations. If this card is Link Summoned: You can target 1 Link Monster that was used as its Link Material; this card gains ATK equal to that monster's Link Rating x 1000. You can banish 1 Link Monster from your field or GY; destroy 1 card your opponent controls, also for the rest of this turn, you cannot banish monsters with that same Attribute to activate this effect of "Accesscode Talker".

**Notes:**
- Text per Konami's page (checked 2026-12-01): "used as its Link Material". The API reads "used as material for its Link Summon" — same effect; Konami wins.
- **Link-4: materials must add up to 4.** Routes: Masquerena + Dharc (both Link-2 Effect Monsters); a Link-2 + 2 Effect Monsters; or 4 Effect Monsters. A Link-2 + 1 monster only reaches 3 — not enough. Off a Link-2 material: 4300 ATK.
- The **GY** banish option is blocked by Necrovalley and normally empty under Macro Cosmos (your Links are banished, not sent). Use a Link on your **field**: one destroy per turn in practice. The banished Link adds +1 to Gren Maju.
- Activated effects — count against Boarder (the Link slot covers one).

#### Dharc the Dark Charmer, Gloomy — ×1 _(new in v11.0)_

- Password **8264361** · Link · DARK · Spellcaster · Link-2 · ATK 1850 · Arrows: Bottom-Left, Bottom-Right · TCG release 2022-02-10 · TCG F&L: **Unlimited**

> 2 monsters, including a DARK monster
> (This card is always treated as a "Familiar-Possessed" card.)
> You can target 1 DARK monster in your opponent's GY; Special Summon it to your zone this card points to. If this Link Summoned card is destroyed by battle, or is destroyed by an opponent's card effect while in its owner's Monster Zone: You can add 1 DARK monster with 1500 or less DEF from your Deck to your hand. You can only use each effect of "Dharc the Dark Charmer, Gloomy" once per turn.

**Notes:**
- Own materials: Eater or Orochi as the DARK + any monster.
- **Revive:** live only when none of Macro Cosmos, Dimensional Fissure or Necrovalley is face-up (going second, before your floodgates). Revive a DARK **Effect** Monster → Dharc + it = S:P Little Knight (Link material triggers S:P's banish; no direct attacks that turn).
- **Search:** if destroyed by battle or an opponent's effect, add a DARK monster with ≤1500 DEF — **Eater of Millions** (DEF "?", treated as 0 in the Deck **(ruling — verify)**).
- Link-2 for Accesscode (+2000 ATK). A DARK for Starving Venom / Dragostapelia via Super Polymerization.
- "Familiar-Possessed" clause is dead text here.

#### S:P Little Knight — ×1

- Password **29301450** · Link · DARK · Warrior · Link-2 · ATK 1600 · Arrows: Left, Right · TCG release 2023-10-19 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> 2 Effect Monsters
> If this card is Link Summoned using a Fusion, Synchro, Xyz, or Link Monster as material: You can target 1 card on the field or in either GY; banish it, also your monsters cannot attack directly this turn. When your opponent activates a card or effect (Quick Effect): You can target 2 face-up monsters on the field, including a monster you control; banish both until the End Phase. You can only use each effect of "S:P Little Knight" once per turn.

**Notes:**
- Own route to the on-Summon banish: Masquerena or Dharc + an Effect Monster. "Either GY" option blocked by Necrovalley. No direct attacks the turn the banish is used — attack their monsters instead.

#### Knightmare Phoenix — ×1

- Password **2857636** · Link · FIRE · Fiend · Link-2 · ATK 1900 · Arrows: Top, Right · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> 2 monsters with different names
> If this card is Link Summoned: You can discard 1 card, then target 1 Spell/Trap your opponent controls; destroy it, then, if this card was co-linked when this effect was activated, you can draw 1 card. You can only use this effect of "Knightmare Phoenix" once per turn. Co-linked monsters you control cannot be destroyed by battle.

#### Knightmare Unicorn — ×1

- Password **38342335** · Link · DARK · Fiend · Link-3 · ATK 2200 · Arrows: Left, Right, Bottom · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> 2+ monsters with different names
> If this card is Link Summoned: You can discard 1 card, then target 1 card on the field; shuffle it into the Deck, then, if this card was co-linked when this effect was activated, you can draw 1 card. You can only use this effect of "Knightmare Unicorn" once per turn. While any co-linked "Knightmare" monsters are on the field, for your normal draw in your Draw Phase, draw 1 card for each different card name among those co-linked "Knightmare" monsters, instead of drawing just 1 card.

#### Super Starslayer TY-PHON - Sky Crisis — ×1

- Password **93039339** · Xyz · DARK · Fiend · Rank 12 · ATK 2900 / DEF 2900 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> 2 Level 12 monsters
> During the turn, or turn after, your opponent Special Summoned 2 or more monsters from the Extra Deck, you can also Xyz Summon this card by using 1 monster you control with the highest ATK (your choice, if tied). (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. Once per turn: You can detach 1 material from this card; return 1 monster from the field to the hand.

**Notes:**
- Only the alternate Summon is realistic (your highest-ATK monster — Gren Maju; Eater can't be Xyz material). Blocks your own Almarduke **(ruling — verify)**.

### 6.7 Generic Main Deck staples

#### Infinite Impermanence — ×3

- Password **10045474** · **Normal Trap** · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> Target 1 face-up monster your opponent controls; negate its effects (until the end of this turn), then, if this card was Set before activation and is on the field at resolution, for the rest of this turn all other Spell/Trap effects in this column are negated. If you control no cards, you can activate this card from your hand.

**Notes:**
- Column lock only if Set before activation and still on the field at resolution — and it negates **your own** Spell/Trap effects in that column. Don't Set it in a column with your face-up Continuous Spells.

#### Solemn Judgment — ×1

- Password **41420027** · **Counter Trap** · TCG release 2002-06-26 · TCG F&L: **Limited**

> When a monster(s) would be Summoned, OR a Spell/Trap Card is activated: Pay half your LP; negate the Summon or activation, and if you do, destroy that card.

**Notes:**
- Your only answer to an opposing Spell/Trap **card activation** (e.g. their Harpie's Feather Duster). TCG: **Limited**.

#### Solemn Strike — ×2

- Password **40605147** · **Counter Trap** · TCG release 2016-01-14 · TCG F&L: **Unlimited**

> When a monster(s) would be Special Summoned, OR a monster effect is activated: Pay 1500 LP; negate the Summon or activation, and if you do, destroy that card.

**Notes:**
- A Trap, so Boarder doesn't stop it. Stops Kaiju landing on your Boarder.

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Self-Interference Matrix:**

| Your card face-up / your turn state | Shuts off of yours | Does not touch |
|---|---|---|
| Macro Cosmos | Garura draw; Orochi GY Summon; Dharc revive (their GY stays empty); Accesscode GY option (empty) | Send-to-GY costs; Gren Maju; Eater's Summon |
| Dimensional Fissure | Garura draw; Orochi GY Summon; Dharc revive (monsters only) | Spells/Traps going to the GY; Gren Maju |
| Necrovalley | Orochi GY Summon; Dharc revive; Accesscode / S:P / Almarduke GY options; Earth Golem revival | Garura draw; Pot of Desires |
| Inspector Boarder | Orochi, Eater's battle banish, Dragostapelia, SVFD, Mudragon, Flame Wingman, S:P, Knightmares, Masquerena, Accesscode, Dharc, TY-PHON detach — whenever no monster card type slot is open | Spells/Traps; Gren Maju's ATK; Eater's Summon and ATK; Gameciel's Summon **(ruling — verify)** |
| TY-PHON (Xyz Summoned) | Almarduke (3000 ATK); Eater or Gren Maju once they reach 3000+ ATK — but their ATK clauses are continuous, not activated | Gren Maju / Eater ATK |
| Duality / Demise turn | All Special Summons: Orochi, Eater, Gameciel, Super Polymerization, Links | Normal Summons, Setting |
| Prosperity turn | Desires, Demise, Garura/Knightmare draws | Special Summons |
| Set Impermanence | Your own Spells/Traps in that column | Other columns |

- **Two beaters, two counters:**

| Source | Gren Maju (your banished, any face) | Eater (face-down, both sides) |
|---|---|---|
| Pot of Desires | +10 | +10 |
| Gizmek Orochi Summon / destroy | +8 / +3 | +8 / +3 |
| Pot of Prosperity | +3 / +6 | +3 / +6 |
| Eater's own Summon cost | +5 or more | +5 or more |
| Macro Cosmos / Dimensional Fissure | +1 per card | — (face-up) |
| Accesscode banishing a Link from your field | +1 | — (face-up) |
| Evenly Matched (their cards) | — | +1 per card |
| Eater's battle banish (their monster) | — | +1 |

- **Fusion Target Matrix (Super Polymerization; Eater can never be material):**

| Target | Materials | Via Super Polymerization |
|---|---|---|
| Starving Venom | 2 DARK on the field, no Tokens | two opposing DARK monsters, or any two of Orochi / Dharc / Masquerena / Accesscode / S:P / Unicorn, or one of those + an opposing DARK |
| Garura | same Type + Attribute, different names | Masquerena + Accesscode (DARK Cyberse); or matching opposing monsters |
| Mudragon | same Attribute, different Types | one of yours + an opposing monster of its Attribute and another Type; Gameciel on their field + another of their WATERs |
| Flame Wingman | same Type, different Attributes | Inspector Boarder + Gizmek Orochi (Machines), or two opposing monsters |
| Dragostapelia | 1 Fusion + 1 DARK | an opposing Fusion + any DARK |
| Earth Golem | Cyberse + Link | Masquerena or Accesscode + another Link, or opposing Cyberse + Link |
| Almarduke | 3 Links | any 3 Links on either field |
| Khaos Starsource Dragon | 1 LIGHT or DARK Dragon + 1 Dragon | two opposing Dragons; destroys up to 2 of their cards |

- **Extra Deck budget (15 cards):** Eater (5+, though hand/field cards can pay part), Pot of Prosperity (3 or 6) and Gizmek Orochi's destroy (3) can together ask for 14. Banish first: Earth Golem, Almarduke, Khaos Starsource (unless facing Dragons), Knightmare Phoenix. Keep Masquerena, Accesscode, S:P, Dharc, Starving Venom, Mudragon, Flame Wingman and at least one Super Polymerization answer to the matchup.
- **Gren Maju vs Boarder for the Normal Summon:** both want it. Going first, Boarder; Gren Maju waits for a turn without Boarder or comes down after Boarder has left the field.
- **Gameciel → Boarder:** Tribute their monster for Gameciel (you control nothing), then Normal Summon Boarder. Gameciel's own negate is dead (no Kaiju Counters).

---

## 8. Game plans & sample lines

### Game plan

**One-line pitch:** A control deck with twelve monsters. Continuous cards switch off the Graveyard, monster effects and Special Summons; meanwhile your own cards pile up in the banished zone, feeding **Gren Maju Da Eiza** (400 per banished card) and **Eater of Millions** (100 per face-down banished card on either side).

**Going first:** Normal Summon **Inspector Boarder**, activate **Dimensional Fissure** or **Necrovalley**, and Set **Macro Cosmos** with a Solemn Trap. They must play through all of it with no GY and almost no monster effects.

**Going second:** **Gameciel** takes their boss without targeting or destroying, **Harpie's Feather Duster** and **Raigeki** clear the rows, **Super Polymerization** fuses what's left, and **Evenly Matched** cuts a wide board. Then Pot of Desires, Gizmek Orochi and Eater banish 20+ cards in one turn.

**How it wins:** Gren Maju with Pot of Desires (10) + Gizmek Orochi (8) = 7200 ATK, backed by Eater or Accesscode Talker.

**Best opening cards:**

- **Inspector Boarder** ×3 — each player can activate only as many monster effects per turn as there are monster card types on the field.
- **Macro Cosmos** ×3 — every card that would go to the GY is banished instead.
- **Dimensional Fissure** ×3 — Macro Cosmos for monsters, live the turn you draw it.
- **Pot of Desires** ×2 — 10 face-down: Gren Maju +4000, Eater +1000.
- **Pot of Duality** ×3 — look at your top 3 and keep 1. No Special Summons that turn.

**What stops the plan:**

- **Your floodgates affect you too.** Under Boarder with no type slot, Orochi, Eater's banish and every Extra Deck effect are off. Decide each turn whether you are locking or attacking.
- **No Special Summons after Pot of Duality or Card of Demise** — no Orochi, Eater, Gameciel, Super Polymerization or Links that turn.
- **Spell/Trap removal undoes the lock.** Solemn Judgment is the only answer to a Feather Duster.
- **Decking out.** Two Pot of Desires and two Orochi banish 36 of your 40 cards. Count your Deck before the second one.

_Updated 2026-12-01 for the v11.0 list. Lines checked against the verbatim card text in §6 and the decklist in §4. Lines are not playtested — practise them before relying on them._

### Plan A — Turn-one lock

**Starting hand:** Pot of Duality, Inspector Boarder, Dimensional Fissure, Macro Cosmos, Solemn Judgment · **Normal Summon:** Inspector Boarder

1. **Activate Pot of Duality**: reveal your top 3 cards and add 1 to your hand.
2. **Normal Summon Inspector Boarder** while you control no monsters.
3. **Activate Dimensional Fissure** (or Necrovalley).
4. **Set Macro Cosmos and Solemn Judgment.**
5. Their turn: **flip Macro Cosmos** as soon as you can. Use Solemn Judgment on the card that would break the lock.

**End board:** Inspector Boarder + Dimensional Fissure + Macro Cosmos, backed by Solemn Judgment. With no Ritual, Fusion, Synchro, Xyz, Pendulum or Link Monster on the field they can activate no monster effects at all, and every card they lose is banished.

**Key rules:**
- Nothing here Special Summons, so Duality's restriction costs nothing.
- Don't Set Infinite Impermanence in the same column as a face-up Continuous Spell of yours.

### Plan B — Gren Maju for game

**Starting hand:** Raigeki, Pot of Desires, Gizmek Orochi, the Serpentron Sky Slasher, Gren Maju Da Eiza · **Normal Summon:** Gren Maju Da Eiza

1. **Activate Raigeki**: destroy all monsters they control.
2. **Activate Pot of Desires**: banish the top 10 cards of your Deck face-down and draw 2.
3. Gizmek Orochi's Quick Effect: banish the top 8 cards of your Deck to **Special Summon it** from your hand.
4. **Normal Summon Gren Maju Da Eiza.** 18 banished cards: 7200 ATK.
5. **Attack directly with both** for 9,650 damage (7200 + 2450).

**Variant — Eater instead of Orochi:** after Pot of Desires, Special Summon **Eater of Millions** by banishing 5 Extra Deck cards face-down. 15 banished: Gren Maju 6000; 15 face-down: Eater 1500. 7500 direct — add any Macro/Fissure banishes or a second source to close it.

**Key rules:**
- Do this on a turn without Inspector Boarder on your field: it would stop Orochi's Summon (Eater's Summon is fine).
- Don't play Pot of Prosperity in the same turn as Pot of Desires.

### Plan C — Going second: clear, then lock

**Starting hand:** Gameciel, the Sea Turtle Kaiju, Harpie's Feather Duster, Inspector Boarder, Macro Cosmos, Super Polymerization · **Normal Summon:** Inspector Boarder

1. **Activate Harpie's Feather Duster**: destroy all their Spells and Traps.
2. **Special Summon Gameciel** to their field by Tributing their best monster.
3. Optional: **Super Polymerization** — discard 1 and fuse two of their remaining monsters (Gameciel can be material — see §7).
4. **Normal Summon Inspector Boarder** (you control no monsters).
5. **Set Macro Cosmos** for their next turn; attack where it's safe.

**End board:** Their removal is gone, their boss is now a 2200 ATK Kaiju with no counters, and your lock is in place.

**Key rules:**
- No Pot of Duality or Card of Demise this turn (Gameciel and Super Polymerization are Special Summons).
- Against a wide board, play nothing instead: at the end of your Battle Phase, Evenly Matched from your hand makes them banish face-down down to your card count (Eater +1 per card).

### Plan D — Going second: Link removal

**What this combo is about:** Before your floodgates are down, their GY is open, so Dharc the Dark Charmer, Gloomy can borrow one of their DARK monsters. Orochi and Eater make Dharc, Dharc and the borrowed monster make S:P Little Knight, and S:P banishes their best card. Gren Maju stays in hand for the Normal Summon.

**Starting hand:** Gizmek Orochi, the Serpentron Sky Slasher, Eater of Millions, Gren Maju Da Eiza · **Normal Summon:** Gren Maju Da Eiza

1. Gizmek Orochi's Quick Effect: banish the top 8 cards of your Deck face-down to **Special Summon it**.
2. **Special Summon Eater of Millions** by banishing 5 cards from your Extra Deck face-down.
3. **Link Summon Dharc** using Orochi + Eater (Orochi is the DARK monster), in an Extra Monster Zone.
4. Dharc's effect: **Special Summon a DARK Effect Monster from their GY** to a zone Dharc points to.
5. **Link Summon S:P Little Knight** using Dharc + that monster. Dharc is a Link Monster, so S:P **banishes 1 card** on the field or in either GY.
6. **Normal Summon Gren Maju Da Eiza.** 13 banished cards: 5200 ATK. Attack their monsters — S:P stops direct attacks this turn.

**End board:** Their best card is banished; S:P Little Knight and a 5200 ATK Gren Maju are on your field.

**Key rules:**
- Only works while none of Macro Cosmos, Dimensional Fissure or Necrovalley is face-up: Dharc needs a DARK monster in their GY.
- Put Dharc in an Extra Monster Zone. Its arrows point Bottom-Left and Bottom-Right, so from a Main Monster Zone it points to no zone and can't revive.
- No DARK in their GY: use Orochi + Eater for I:P Masquerena instead and hold it. On their Main Phase it Link Summons using materials you control, and the Link Monster it becomes can't be destroyed by their card effects.
- Accesscode Talker is Link-4: Masquerena + Dharc, or a Link-2 + 2 Effect Monsters. It gains 2000 ATK from a Link-2 material, and without floodgates it can banish that Link from your GY to destroy a card.

### Going second — Which Fusion to make

| When you need | Card(s) | Notes |
|---|---|---|
| Two DARK monsters | Starving Venom Fusion Dragon | Also Orochi/Dharc + one of their DARKs. |
| Two of their Dragons (one LIGHT or DARK) | Khaos Starsource Dragon | Destroys up to 2 of their cards. |
| Same Type and Attribute | Garura, Wings of Resonant Life | Your Masquerena + Accesscode qualify. Draw is off under Macro/Fissure. |
| Same Attribute, different Types | Mudragon of the Swamp | Protects your monsters of its Attribute from targeting. |
| Same Type, different Attributes | Favorite HERO Flame Wingman | Also your own Inspector Boarder + Gizmek Orochi. |
| A Fusion Monster + a DARK monster | Predaplant Dragostapelia | Negates the countered monster's activated effects. |
| Links | Earth Golem @Ignister, World Chalice Guardragon Almarduke | Earth Golem: Cyberse + Link. Almarduke: three Links, attacks every monster. |

---

## 9. Restriction & lock index (auto-extracted, verbatim)

| Card | Clause (verbatim) |
|---|---|
| Inspector Boarder | Neither player can activate monster effects unless the number of monster effects that player has previously activated that turn is less than the number of monster card types currently on the field (Ritual, Fusion, Synchro, Xyz, Pendulum, and Link). |
| Eater of Millions | Cannot be Normal Summoned/Set. Must be Special Summoned (from your hand) by banishing 5 or more cards from your hand, field, and/or Extra Deck, face-down. |
| Eater of Millions | This card cannot be Tributed, nor used as material for a Fusion, Synchro, or Xyz Summon. |
| Gameciel, the Sea Turtle Kaiju | You can only control 1 "Kaiju" monster. |
| Card of Demise | You cannot Special Summon during the turn you activate this card. |
| Pot of Prosperity | You cannot draw cards by card effects the turn you activate this card. |
| Pot of Duality | You cannot Special Summon during the turn you activate this card. |
| Accesscode Talker | also for the rest of this turn, you cannot banish monsters with that same Attribute to activate this effect of "Accesscode Talker". |
| Super Starslayer TY-PHON - Sky Crisis | While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. |
| S:P Little Knight | If this card is Link Summoned using a Fusion, Synchro, Xyz, or Link Monster as material: You can target 1 card on the field or in either GY; banish it, also your monsters cannot attack directly this turn. |

---

## 10. Name-reference audit

Every quoted card/archetype name in this list's card text, checked by string match against the 55 cards in this build. **String matching only** — §7 notes take precedence.

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "Gravekeeper's" | Necrovalley | **NOT IN THIS BUILD — dead text** |
| "Helios - The Primordial Sun" | Macro Cosmos | **NOT IN THIS BUILD — dead text** |
| "Kaiju" | Gameciel, the Sea Turtle Kaiju | name match: Gameciel only (Kaiju Counters: none placed — negate is dead text) |
| "Familiar-Possessed" | Dharc the Dark Charmer, Gloomy | **NOT IN THIS BUILD — dead text** |
| "Polymerization" | World Chalice Guardragon Almarduke | name-string match: Super Polymerization (Almarduke's clause only describes its own Summon) |
| "Knightmare" | Knightmare Unicorn | Knightmare Phoenix, Knightmare Unicorn |
| "Elemental HERO" | Favorite HERO Flame Wingman | **NOT IN THIS BUILD — dead text** |
| "Accesscode Talker" | Accesscode Talker | self-reference |

---

## 11. Strengths

- Ten floodgates that attack the GY, monster effects and Special Summons at once.
- Two scaling beaters: Gren Maju (7000+ from two cards) and Eater of Millions, which Kaiju, Tributes and Super Polymerization can't touch.
- Twelve monsters (up from nine) — fewer hands with no body for the lock.
- All interaction is Spells/Traps, which work under your own Inspector Boarder.
- Ten going-second breakers (84.5% in 6 cards); Harpie's Feather Duster and Gameciel work with your floodgates face-up.
- The Link package gives a real second line (Masquerena → Accesscode / S:P) without hurting the lock.

## 12. Weaknesses

- The floodgates restrict you too, so sequencing mistakes cost the game.
- Spell/Trap removal undoes the lock; only Solemn Judgment answers a Feather Duster.
- No negation of monster effects on the opponent's turn beyond Impermanence ×3 and Solemn Strike ×2.
- The Extra Deck is shared by Eater, Prosperity, Orochi and Super Polymerization.
- Pot of Desires and Orochi can run you out of Deck.

## 13. Matchup notes

- GY decks: best matchup.
- Extra-Deck combo: Boarder + Super Polymerization + Solemn Strike + Impermanence ×3 + TY-PHON + Gameciel.
- Backrow: Harpie's Feather Duster and Evenly Matched ×3 going second; Solemn Strike ×2 and Solemn Judgment protect your floodgates.
- Protected bosses: Gameciel (Tribute) and Super Polymerization (material) don't target or destroy.

---

## 14. Common AI misconceptions — master list

1. Macro Cosmos is a Spell — FALSE.
2. Inspector Boarder is EARTH — FALSE: LIGHT.
3. Gren Maju counts the opponent's banished cards — FALSE.
4. Macro Cosmos stops send-to-GY costs — FALSE.
5. Necrovalley stops effects that search the Deck — FALSE.
6. Starving Venom Fusion Dragon is Forbidden — FALSE (Supreme King Dragon Starving Venom is).
7. Inspector Boarder blanks Infinite Impermanence, Evenly Matched, Solemn Strike or Harpie's Feather Duster — FALSE: they are Spells/Traps.
8. Eater of Millions counts all banished cards — FALSE: face-down only, but from **both** players.
9. Eater of Millions can be Super Polymerization / Flame Wingman material — FALSE. It **can** be Link Material.
10. Gameciel's negate is live here — FALSE: no card places Kaiju Counters.
11. Accesscode Talker can banish a Link from your GY under Macro Cosmos / Necrovalley — FALSE in practice (GY empty / banishing from GY blocked).
12. Any card in the §18 registry is in this build — FALSE.
13. Accesscode Talker can be made from Masquerena + 1 monster — FALSE: that totals Link Rating 3; Accesscode is Link-4.

---

## 15. Banlist compliance (TCG, list effective 2026-10-19; re-checked 2026-12-01)

| Card | Copies | TCG status | Max | Legal |
|---|---|---|---|---|
| Gren Maju Da Eiza | 3 | Unlimited | 3 | ✅ |
| Gizmek Orochi, the Serpentron Sky Slasher | 2 | Unlimited | 3 | ✅ |
| Inspector Boarder | 3 | Unlimited | 3 | ✅ |
| Eater of Millions | 2 | Unlimited | 3 | ✅ |
| Gameciel, the Sea Turtle Kaiju | 2 | Unlimited | 3 | ✅ |
| Raigeki | 1 | Unlimited | 3 | ✅ |
| Pot of Desires | 2 | Unlimited | 3 | ✅ |
| Card of Demise | 1 | **Limited** | 1 | ✅ |
| Pot of Prosperity | 1 | **Limited** | 1 | ✅ |
| Pot of Duality | 3 | Unlimited | 3 | ✅ |
| Harpie's Feather Duster | 1 | **Limited** | 1 | ✅ |
| Super Polymerization | 3 | Unlimited | 3 | ✅ |
| Necrovalley | 1 | Unlimited | 3 | ✅ |
| Dimensional Fissure | 3 | Unlimited | 3 | ✅ |
| Evenly Matched | 3 | Unlimited | 3 | ✅ |
| Infinite Impermanence | 3 | Unlimited | 3 | ✅ |
| Macro Cosmos | 3 | Unlimited | 3 | ✅ |
| Solemn Judgment | 1 | **Limited** | 1 | ✅ |
| Solemn Strike | 2 | Unlimited | 3 | ✅ |
| Mudragon of the Swamp | 1 | Unlimited | 3 | ✅ |
| Garura, Wings of Resonant Life | 1 | Unlimited | 3 | ✅ |
| Favorite HERO Flame Wingman | 1 | Unlimited | 3 | ✅ |
| Earth Golem @Ignister | 1 | Unlimited | 3 | ✅ |
| Starving Venom Fusion Dragon | 1 | Unlimited | 3 | ✅ |
| Khaos Starsource Dragon | 1 | Unlimited | 3 | ✅ |
| World Chalice Guardragon Almarduke | 1 | Unlimited | 3 | ✅ |
| Predaplant Dragostapelia | 1 | Unlimited | 3 | ✅ |
| Super Starslayer TY-PHON - Sky Crisis | 1 | Unlimited | 3 | ✅ |
| S:P Little Knight | 1 | Unlimited | 3 | ✅ |
| Knightmare Phoenix | 1 | Unlimited | 3 | ✅ |
| Knightmare Unicorn | 1 | Unlimited | 3 | ✅ |
| Accesscode Talker | 1 | Unlimited | 3 | ✅ |
| I:P Masquerena | 1 | Unlimited | 3 | ✅ |
| Dharc the Dark Charmer, Gloomy | 1 | Unlimited | 3 | ✅ |

**Result: ✅ every card within its TCG limit; no Forbidden cards.**

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Gren Maju Da Eiza | 36584821 | Effect | FIRE | Fiend | 3 | ? | ? |
| Gizmek Orochi, the Serpentron Sky Slasher | 71197066 | Effect | DARK | Machine | 8 | 2450 | 2450 |
| Inspector Boarder | 15397015 | Effect | LIGHT | Machine | 4 | 2000 | 2000 |
| Eater of Millions | 63845230 | Effect | DARK | Fiend | 1 | ? | ? |
| Gameciel, the Sea Turtle Kaiju | 55063751 | Effect | WATER | Aqua | 8 | 2200 | 3000 |
| Mudragon of the Swamp | 54757758 | Fusion | WATER | Wyrm | 4 | 1900 | 1600 |
| Garura, Wings of Resonant Life | 11765832 | Fusion | DARK | Winged Beast | 6 | 1500 | 2400 |
| Favorite HERO Flame Wingman | 13243124 | Fusion | WIND | Warrior | 6 | 2100 | 1200 |
| Earth Golem @Ignister | 62111090 | Fusion | EARTH | Cyberse | 7 | 2300 | 2000 |
| Starving Venom Fusion Dragon | 41209827 | Fusion | DARK | Dragon | 8 | 2800 | 2000 |
| Khaos Starsource Dragon | 72578374 | Fusion | LIGHT | Dragon | 8 | 2500 | 2500 |
| World Chalice Guardragon Almarduke | 95793022 | Fusion | WIND | Dragon | 9 | 3000 | 2600 |
| Predaplant Dragostapelia | 69946549 | Fusion | DARK | Plant | 8 | 2700 | 1900 |
| Super Starslayer TY-PHON - Sky Crisis | 93039339 | Xyz | DARK | Fiend | Rank 12 | 2900 | 2900 |
| S:P Little Knight | 29301450 | Link | DARK | Warrior | Link-2 (L, R) | 1600 | — |
| Knightmare Phoenix | 2857636 | Link | FIRE | Fiend | Link-2 (T, R) | 1900 | — |
| Knightmare Unicorn | 38342335 | Link | DARK | Fiend | Link-3 (L, R, B) | 2200 | — |
| Accesscode Talker | 86066372 | Link | DARK | Cyberse | Link-4 (T, L, R, B) | 2300 | — |
| I:P Masquerena | 65741786 | Link | DARK | Cyberse | Link-2 (BL, BR) | 800 | — |
| Dharc the Dark Charmer, Gloomy | 8264361 | Link | DARK | Spellcaster | Link-2 (BL, BR) | 1850 | — |

| Spell / Trap | Password | Type |
|---|---|---|
| Raigeki | 12580477 | Normal Spell |
| Pot of Desires | 35261759 | Normal Spell |
| Card of Demise | 59750328 | Normal Spell |
| Pot of Prosperity | 84211599 | Normal Spell |
| Pot of Duality | 98645731 | Normal Spell |
| Harpie's Feather Duster | 18144507 | Normal Spell |
| Super Polymerization | 48130397 | Quick-Play Spell |
| Necrovalley | 47355498 | Field Spell |
| Dimensional Fissure | 81674782 | Continuous Spell |
| Evenly Matched | 15693423 | Normal Trap |
| Infinite Impermanence | 10045474 | Normal Trap |
| Macro Cosmos | 30241314 | Continuous Trap |
| Solemn Judgment | 41420027 | Counter Trap |
| Solemn Strike | 40605147 | Counter Trap |

---

## 17. Rejected candidates (2026-12-01 session) — do not re-suggest without re-checking

| Card | Reason |
|---|---|
| Dimension Shifter | **Forbidden** (TCG). |
| Maxx "C" | **Forbidden** (TCG). |
| Kaiser Colosseum | **Forbidden** (TCG). |
| Crossout Designator | **Forbidden** (TCG). |
| Mystic Mine | **Forbidden** (TCG). |
| Called by the Grave | **Forbidden** (TCG). |
| Baronne de Fleur | **Forbidden** (TCG). |
| Skill Drain | Limited, but negates your own Inspector Boarder. |
| Selene, Queen of the Master Magicians | Needs a Spellcaster material; the Main Deck has none. |
| Necroface | Its Normal Summon shuffles all banished cards back — shrinks Gren Maju. |
| Interrupted Kaiju Slumber | Destroys your own Boarder and puts a Kaiju on your field; dead on Duality turns. |
| Danger! package, D.D. Crow, monster hand traps | Blanked by your own Boarder / useless under Macro Cosmos. |
| Torrential Tribute | Destroys your own Boarder. |
| Forbidden Droplet, Twin Twisters, Book of Moon, Cosmic Cyclone, Dark Ruler No More | Legal and on-plan; considered as flex slots, not chosen for this list. |

---

## 18. NOT IN THIS BUILD registry

Cards that were in earlier versions of this deck. **None of them is in the current list**; never assume a copy is run. If one returns, pull its text fresh from the API.

| Card | Was | Cut in | Note |
|---|---|---|---|
| Lightning Storm | ×2, Main | v11.0 | Dead once any of your cards is face-up. |
| Nibiru, the Primal Being | ×1, Main | v11.0 | Can't be activated under your own Boarder with no type slot. |
| Necrovalley (2 of 3) | ×3 → ×1, Main | v11.0 | Overlapped Macro Cosmos; negated your own Orochi. |
| Titaniklad the Ash Dragon | ×1, Extra | v11.0 | Needs Fallen of Albaz (opponent's only). |
| Alba-Lenatus the Abyss Dragon | ×1, Extra | v11.0 | As Titaniklad. |
| Brigrand the Glory Dragon | ×1, Extra | v11.0 | As Titaniklad. |
| Mirrorjade the Iceblade Dragon | ×2, Extra | v10.0 | Moved to the Metalmorph deck (owner, 2026-11-17). |
| Clockwork Night | ×2, Main | v9.0 | Its GY search was dead text, and it made Mudragon illegal. |
| Decisive Battle of Golgonda | ×2, Main | v9.0 | Cut with Fallen of Albaz. |
| Fallen of Albaz | ×1, Main | v9.0 | — |
| Effect Veiler, Ash Blossom & Joyous Spring, Droll & Lock Bird, Ghost Ogre & Snow Rabbit | Main | v8.0 | Monster hand traps are blanked by your own Inspector Boarder. Droll is TCG Limited. |
| Dimension Shifter, There Can Be Only One, Albion the Branded Dragon | — | earlier versions | All **Forbidden** in the TCG. Do not re-add. |

---

## 19. AI error log (this deck lineage)

| Source | Error | Verified value |
|---|---|---|
| v3.0 | Macro Cosmos listed as Continuous Spell; Clockwork Night and Golgonda as Traps | Continuous Trap; Continuous Spells |
| Runick Radiant Typhoon v4.0 (flagged in v7.0) | Inspector Boarder listed as EARTH | LIGHT Machine |
| Blue-Eyes v7.0 (flagged in v7.0) | TY-PHON as DARK/Dragon/4000/4000, "3 Level 12 monsters" | DARK Fiend Rank 12 2900/2900, "2 Level 12 monsters" |
| 2026-12-01 session | Droll & Lock Bird assumed Semi-Limited from an older list | **Limited** on the 2026-10-19 TCG list |
| 2026-12-01 session | Accesscode Talker said to be makeable from Masquerena + Eater, and from Dharc + 1 Effect Monster | Link-4: materials must total 4 (Masquerena + Dharc, or a Link-2 + 2 Effect Monsters) |

---

## 20. Changelog

| Version | Date | Notes |
|---|---|---|
| 11.0 | 2026-12-01 | Main: Necrovalley 3→1; Lightning Storm 2→0; Nibiru 1→0; Eater of Millions 0→2; Gameciel 0→2; Harpie's Feather Duster 0→1. Extra: Titaniklad, Alba-Lenatus, Brigrand → Accesscode Talker, I:P Masquerena, Dharc the Dark Charmer, Gloomy. New cards pulled from the API and cross-checked with Konami 2026-12-01. §7 matrices, §8 plans (new Plan C and Plan D; Plan D corrected to the Dharc → S:P line), §17 rejected-candidates list added. |
| 10.0 | 2026-11-17 | Extra Deck: Mirrorjade ×2 → Khaos Starsource Dragon + Brigrand. Albaz Fusions corrected as live via the opponent's Fallen of Albaz. |
| 9.0 | 2026-11-15 | Clockwork Night ×2, Decisive Battle of Golgonda ×2, Fallen of Albaz cut; Lightning Storm ×2 added; Evenly Matched 2→3; Dimensional Fissure 2→3; Solemn Strike 1→2. |

_Earlier versions:_ v8.0 (2026-11-11) moved the hand traps to Traps that work under Inspector Boarder; v7.0–7.1 (2026-10-26) were the first full regenerations from the bulk card pull.
