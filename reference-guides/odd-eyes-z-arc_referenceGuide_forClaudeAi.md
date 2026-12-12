# Odd-Eyes Z-ARC (Odd-Eyes / Magician / Four Heavenly Dragons) — AI-Consumable Reference Guide (v1.0)

| Field | Value |
|---|---|
| Version | **1.0** |
| Decklist date | 2026-12-11, from the owner's brother's Dueling Nexus export `AI_ASSISTED_mk2_ODD-Eyes_Z-arc_Deck.ydk` (folder `JOEL DECKs\Updated 12-Dec-2026`). **This list is authoritative over any other source.** |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), pulled as raw JSON on 2026-12-12 for all 35 different cards in the Main and Extra Deck, plus the 1 Side Deck card (§17). Every §6 text block was written into this guide by script straight from that JSON, with no retyping. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). |
| Banlist data | The API's `banlist_info` field on 2026-12-12 (TCG status; the list Konami dated 10/19/2026 is the current one as of the last Konami check on 2026-12-03). The guide did **not** re-check each card on Konami's own banlist page. Re-check the live Konami list before events. |
| Lineage | First guide for this deck. Descends from the MK3 and "Nexus" Odd-Eyes lists (2026-11-30) via the 41-card list scored in chat on 2026-12-11 ("mk2"). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels, Pendulum Scales or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **Pendulum Zone locks:** Performapal Skullcrobat Joker as a scale allows only "Performapal", "Magician" Pendulum and "Odd-Eyes" Pendulum Summons (can't be negated) — that blocks Supreme King Dragon Darkwurm and Supreme King Gate Zero. Odd-Eyes Revolution Dragon as a scale allows only Dragons. Darkwurm's Pendulum Effect allows only DARK monsters for the rest of the turn.
2. **Odd-Eyes Pendulum Dragon, Four Heavenly Dragons (FHD) searches a Pendulum Monster with 1500 or less ATK** (Horoscope Sorcerer 1200, Harmonizing Magician 0, Supreme King Gate Zero 0), and then **you can't activate monster effects on the field until you Pendulum Summon** that turn. Use field monster effects before it, or Pendulum Summon right after.
3. **FHD Pendulum Summoned gains 300 ATK × the difference between your two scales and doubles its battle damage.** With scales 1 and 8: 2500 + 2100 = 4600 ATK, so one direct attack deals 9200.
4. **Dark Ruler No More stops all damage to the opponent** for the rest of the turn after it resolves — it can't be combined with an FHD win that turn.
5. **Pendulum Call can't be activated if you already activated a "Magician" monster's Pendulum Effect this turn** — and Astrograph Sorcerer, the Starfrost Magician's scale effect is one. Play Pendulum Call first.
6. **Harmonizing Magician can only be Fusion, Synchro or Xyz material if every other material is a "Magician" Pendulum Monster.** Harmonizing + Black Fang Magician (both Level 4) works for Supreme King Dragon Clear Wing or a Rank 4.
7. **Pendulum Summons from the Extra Deck go to the Extra Monster Zone or zones a Link points to** (Master Rule). Leave the Extra Monster Zone free when you still need to Synchro, Xyz or Fusion Summon, unless Odd-Eyes Override Dragon gives you linked zones.
8. **Duelist Alliance only finds cards with "Pendulum" in their name** — here FHD, Odd-Eyes Arc Pendulum Dragon and Pendulum Call — and needs a card already in your Pendulum Zone.
9. **Spiral Flame Strike's destroy mode needs you to control an "Odd-Eyes" card** (a scale counts); its other mode adds a Level 7 Odd-Eyes (FHD or Arc Pendulum).
10. **Odd-Eyes Absolute Dragon is in the .ydk Side Deck, not the build** (§17). It was in the Extra Deck of the 2026-12-11 chat list.

---

## 2. Lineage & changes

### v1.0 (2026-12-12)

First guide for this deck, built from the brother's `AI_ASSISTED_mk2_ODD-Eyes_Z-arc_Deck.ydk`.

**Diff vs the 41-card list scored in chat on 2026-12-11, checked by script:**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Extra | Odd-Eyes Absolute Dragon | 1 | 0 | → Side Deck (§17) |
| Extra | Starving Venom Wing Dragon | 0 | 1 | NEW |
| Main | — | — | — | no changes |

Earlier history (from chat): the "Odd-Eyes Z-ARC MK3" and "Odd-Eyes (Nexus)" lists of 2026-11-30 were merged into a best-of-both build; the 2026-12-11 list added Soul of the Supreme King as a 41st card. Those lists weren't delivered as guides.

**Hand odds (The Vault's exact hypergeometric model, the site's role lists for this deck):** brick rate 0.2%; one-card starter in 5 cards 94.3%; play + interaction in 5 cards 68.2%; interaction in a 6-card going-second hand 75.4%, 2+ interaction 33.1%; board breaker in 6 cards 27.4% (Dark Ruler No More ×2 are the counted breakers). Site score (Dec 2026 model): **7.18 (B)**, Tier 3, would place 14th of 22 — shown on the site's Brother's Decks page, outside the 21-deck ranking.

---

## 3. Deck overview

**Archetype:** Odd-Eyes Dragon and Magician Pendulums (Yuya Sakaki's ARC-V engine) with the 2026 Four Heavenly Dragons support and a small Supreme King (Z-ARC) package. Searchers set up a Scale 1 + Scale 8 pair; a Pendulum Summon then feeds Synchro, Xyz, Fusion and Link Dragons. FHD Pendulum Summoned is a 4600-ATK attacker whose battle damage is doubled.

**Engines:**
- **Odd-Eyes Pendulums:** Odd-Eyes Pendulum Dragon, Four Heavenly Dragons ×3, Odd-Eyes Arc Pendulum Dragon ×3, Odd-Eyes Revolution Dragon ×2, Duelist Alliance ×2, Spiral Flame Strike ×3, Sky Iris ×1, Odd-Eyes Fusion ×1 → Extra: Odd-Eyes Override Dragon ×2, Odd-Eyes Vortex Dragon ×1, Odd-Eyes Arcray Dragon ×1.
- **Magician & Performapal Pendulums:** Astrograph Sorcerer, the Starfrost Magician ×3, Horoscope Sorcerer, the Stargazer Magician ×3, Performapal Skullcrobat Joker ×3, Oafdragon Magician ×1, Black Fang Magician ×1, Harmonizing Magician ×2, Pendulum Call ×2.
- **Supreme King:** Supreme King Dragon Darkwurm ×1, Supreme King Gate Zero ×1, Soul of the Supreme King ×1 → Extra: Supreme King Z-ARC ×1, Supreme King Dragon Clear Wing ×1, Supreme King Dragon Dark Rebellion ×1.
- **Dragon Extra Deck (Four Heavenly Dragons & others):**  → Extra: Dark Rebellion Xyz Dragon, Four Heavenly Dragons ×1, Clear Wing Synchro Dragon, Four Heavenly Dragons ×1, Starving Venom Fusion Dragon, Four Heavenly Dragons ×1, Starving Venom Fusion Dragon ×1, Clear Wing Synchro Dragon ×1, Starving Venom Wing Dragon ×1, Arc Rebellion Xyz Dragon ×1, Raider's Knight ×1.
- **Generic Main Deck staples:** Ghost Ogre & Snow Rabbit ×2, Infinite Impermanence ×3, Effect Veiler ×1, Dark Ruler No More ×2.

---

## 4. Decklist & count verification

**Main Deck: 41** = 26 Monsters + 11 Spells + 4 Traps ✅  
**Extra Deck: 15** = 6 Fusion + 3 Synchro + 4 Xyz + 2 Link ✅  
**Side Deck in the .ydk: 1** (not part of the build; the owner doesn't use Side Decks — see §17)  
_Counts computed by script from `AI_ASSISTED_mk2_ODD-Eyes_Z-arc_Deck.ydk`. Three passcodes in the file are alternate-artwork printings, counted as the base card: 90091225 (Dark Rebellion Xyz Dragon, Four Heavenly Dragons), 54603526 (Clear Wing Synchro Dragon, Four Heavenly Dragons) and 27118422 (Starving Venom Fusion Dragon, Four Heavenly Dragons)._

### Main Deck (41)

**Monsters (26)**

| Qty | Card | Card type | Attr / Type | Lv | Scale | ATK / DEF |
|---|---|---|---|---|---|---|
| 3 | Odd-Eyes Arc Pendulum Dragon | Pendulum Normal | DARK / Dragon | 7 | 8 | 2700 / 2000 |
| 2 | Odd-Eyes Revolution Dragon | Pendulum Effect | LIGHT / Dragon | 12 | 12 | ? / ? |
| 3 | Astrograph Sorcerer, the Starfrost Magician | Pendulum Effect | DARK / Spellcaster | 7 | 1 | 2500 / 2000 |
| 3 | Odd-Eyes Pendulum Dragon, Four Heavenly Dragons | Pendulum Effect | DARK / Dragon | 7 | 4 | 2500 / 2000 |
| 1 | Oafdragon Magician | Pendulum Effect | WIND / Spellcaster | 6 | 2 | 2100 / 1400 |
| 3 | Horoscope Sorcerer, the Stargazer Magician | Pendulum Effect | DARK / Spellcaster | 5 | 1 | 1200 / 2400 |
| 3 | Performapal Skullcrobat Joker | Pendulum Effect | DARK / Spellcaster | 4 | 8 | 1800 / 100 |
| 1 | Black Fang Magician | Pendulum Effect | DARK / Spellcaster | 4 | 8 | 1700 / 800 |
| 2 | Harmonizing Magician | Pendulum Tuner Effect | DARK / Spellcaster | 4 | 8 | 0 / 0 |
| 2 | Ghost Ogre & Snow Rabbit | Tuner Effect | LIGHT / Psychic | 3 | — | 0 / 1800 |
| 1 | Supreme King Gate Zero | Pendulum Effect | DARK / Fiend | 7 | 0 | 0 / 0 |
| 1 | Supreme King Dragon Darkwurm | Pendulum Effect | DARK / Dragon | 4 | 5 | 1800 / 1200 |
| 1 | Effect Veiler | Tuner Effect | LIGHT / Spellcaster | 1 | — | 0 / 0 |

**Spells (11)**

| Qty | Card | Type |
|---|---|---|
| 2 | Duelist Alliance | **Normal Spell** |
| 2 | Pendulum Call | **Normal Spell** |
| 3 | Spiral Flame Strike | **Normal Spell** |
| 1 | Sky Iris | **Field Spell** |
| 1 | Odd-Eyes Fusion | **Normal Spell** |
| 2 | Dark Ruler No More | **Normal Spell** |

**Traps (4)**

| Qty | Card | Type |
|---|---|---|
| 3 | Infinite Impermanence | **Normal Trap** |
| 1 | Soul of the Supreme King | **Normal Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 1 | Odd-Eyes Arcray Dragon | Fusion Pendulum (Scale 13) | LIGHT / Dragon | 12 | 4000 / 4000 | 4 Dragon monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum) |
| 1 | Supreme King Z-ARC | Fusion Pendulum (Scale 1) | DARK / Dragon | 12 | 4000 / 4000 | 4 Dragon monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum) |
| 1 | Starving Venom Fusion Dragon | Fusion | DARK / Dragon | 8 | 2800 / 2000 | 2 DARK monsters on the field, except Tokens |
| 1 | Odd-Eyes Vortex Dragon | Fusion | WIND / Dragon | 7 | 2500 / 3000 | 1 "Odd-Eyes" monster + 1 Pendulum Monster |
| 1 | Supreme King Dragon Clear Wing | Synchro | DARK / Dragon | 8 | 2500 / 2000 | 1 Tuner + 1+ non-Tuner DARK Pendulum Monsters |
| 1 | Clear Wing Synchro Dragon | Synchro | WIND / Dragon | 7 | 2500 / 2000 | 1 Tuner + 1+ non-Tuner monsters |
| 1 | Starving Venom Wing Dragon | Fusion Pendulum (Scale 10) | DARK / Dragon | 10 | 3300 / 2500 | 1 Fusion Monster + 1 "Clear Wing" monster |
| 1 | Arc Rebellion Xyz Dragon | Xyz | DARK / Dragon | Rank 5 | 3000 / 2500 | 3 Level 5 monsters |
| 1 | Raider's Knight | Xyz | DARK / Warrior | Rank 4 | 2000 / 0 | 2 Level 4 DARK monsters |
| 1 | Supreme King Dragon Dark Rebellion | Xyz | DARK / Dragon | Rank 4 | 2500 / 2000 | 2 Level 4 DARK Pendulum Monsters |
| 2 | Odd-Eyes Override Dragon | Link | LIGHT / Dragon | Link-3 | 2500 / — | 2+ monsters, including a Pendulum Monster |
| 1 | Dark Rebellion Xyz Dragon, Four Heavenly Dragons | Xyz | DARK / Dragon | Rank 4 | 2500 / 2000 | 2 Level 4 DARK monsters |
| 1 | Clear Wing Synchro Dragon, Four Heavenly Dragons | Synchro | WIND / Dragon | 7 | 2500 / 2000 | 1 Tuner + 1+ non-Tuners |
| 1 | Starving Venom Fusion Dragon, Four Heavenly Dragons | Fusion | DARK / Dragon | 8 | 2800 / 2000 | 2 DARK monsters on the field |

---

## 5. Engine map

**Odd-Eyes Pendulums** — Odd-Eyes Pendulum Dragon, Four Heavenly Dragons ×3, Odd-Eyes Arc Pendulum Dragon ×3, Odd-Eyes Revolution Dragon ×2, Duelist Alliance ×2, Spiral Flame Strike ×3, Sky Iris ×1, Odd-Eyes Fusion ×1 · Extra: Odd-Eyes Override Dragon ×2, Odd-Eyes Vortex Dragon ×1, Odd-Eyes Arcray Dragon ×1
: DARK/LIGHT Dragon Pendulums and their searches.

**Magician & Performapal Pendulums** — Astrograph Sorcerer, the Starfrost Magician ×3, Horoscope Sorcerer, the Stargazer Magician ×3, Performapal Skullcrobat Joker ×3, Oafdragon Magician ×1, Black Fang Magician ×1, Harmonizing Magician ×2, Pendulum Call ×2
: DARK/WIND Spellcaster Pendulums: the Scale 1 and Scale 8 cards, searchers and the Tuner.

**Supreme King** — Supreme King Dragon Darkwurm ×1, Supreme King Gate Zero ×1, Soul of the Supreme King ×1 · Extra: Supreme King Z-ARC ×1, Supreme King Dragon Clear Wing ×1, Supreme King Dragon Dark Rebellion ×1
: The Z-ARC side: Gate Zero, Darkwurm and Soul of the Supreme King.

**Dragon Extra Deck (Four Heavenly Dragons & others)** —  · Extra: Dark Rebellion Xyz Dragon, Four Heavenly Dragons ×1, Clear Wing Synchro Dragon, Four Heavenly Dragons ×1, Starving Venom Fusion Dragon, Four Heavenly Dragons ×1, Starving Venom Fusion Dragon ×1, Clear Wing Synchro Dragon ×1, Starving Venom Wing Dragon ×1, Arc Rebellion Xyz Dragon ×1, Raider's Knight ×1
: Rank 4/5 Xyz, Level 7 Synchro and DARK Fusion Dragons.

**Generic Main Deck staples** — Ghost Ogre & Snow Rabbit ×2, Infinite Impermanence ×3, Effect Veiler ×1, Dark Ruler No More ×2
: Hand traps and the going-second breaker.

### Engine roles

**Scales in this list:** Gate Zero 0 · Astrograph 1 · Horoscope 1 · Oafdragon 2 · FHD 4 · Darkwurm 5 · Arc Pendulum 8 · Skullcrobat 8 · Black Fang 8 · Harmonizing 8 · Revolution 12. A 1 + 8 pair Pendulum Summons Levels 2–7; Gate Zero 0 + an 8 gives 1–7.

**Odd-Eyes Pendulums**

- **Odd-Eyes Pendulum Dragon, Four Heavenly Dragons** ×3 — Scale 4. Pendulum Effect: destroy itself to add a Pendulum with ≤1500 ATK (Horoscope, Harmonizing, Gate Zero); no on-field monster effects until you Pendulum Summon. Pendulum Summoned: +300 ATK per scale of difference, doubled battle damage. Destroyed: returns to the hand (and to the field if the opponent destroyed it).
- **Odd-Eyes Arc Pendulum Dragon** ×3 — Level 7 Normal Pendulum, Scale 8. Pendulum Effect: when an Odd-Eyes card you control is destroyed, Special Summon an Odd-Eyes from hand, Deck or GY.
- **Odd-Eyes Revolution Dragon** ×2 — Discard + 500 LP: add a Level 8 or lower Dragon Pendulum (FHD, Arc Pendulum, Darkwurm).
- **Duelist Alliance** ×2 — with a card in a Pendulum Zone: add FHD, Arc Pendulum or Pendulum Call.
- **Spiral Flame Strike** ×3 — add a Level 7 Odd-Eyes, or (controlling an Odd-Eyes card) destroy a card.
- **Sky Iris** ×1 — Field Spell: destroy your face-up card to add an Odd-Eyes card; protects your Pendulum Zones from targeting.
- **Odd-Eyes Fusion** ×1 — Fusion Summon a Dragon Fusion; with no monsters against 2+, Odd-Eyes in the Extra Deck can be material.

**Magician & Performapal Pendulums**

- **Astrograph Sorcerer, the Starfrost Magician** ×3 — Scale 1. Destroy itself to place another Scale 1 (Horoscope) from the hand or Deck. Monster: Quick Effect Fusion Summon of a Dragon Fusion from field/face-up Extra Deck materials.
- **Horoscope Sorcerer, the Stargazer Magician** ×3 — Scale 1. Discard a Magician/Performapal/Odd-Eyes to Special Summon itself; then add a 2500-ATK Pendulum (FHD or Astrograph).
- **Performapal Skullcrobat Joker** ×3 — Normal Summoned: add a Performapal, Magician Pendulum or Odd-Eyes from the Deck. Scale 8 with a lock.
- **Oafdragon Magician** ×1 — recovers a Magician/Odd-Eyes from the GY or the face-up Extra Deck.
- **Black Fang Magician** ×1 — Level 4 DARK Pendulum (treated as "Xyz Dragon"); the partner for Harmonizing.
- **Harmonizing Magician** ×2 — Level 4 Tuner, Scale 8. Pendulum Summoned from the hand: Special Summon a Magician Pendulum from the Deck (negated).
- **Pendulum Call** ×2 — discard 1: add 2 different Magician Pendulums.

**Supreme King** — **Darkwurm** searches or places Supreme King Gate Zero; **Gate Zero** (Scale 0) destroys itself + a card to Special Summon a Dragon Fusion/Synchro from the Extra Deck (0 ATK, negated); **Soul of the Supreme King** Summons Z-ARC (negated) and later turns into a Pendulum/Xyz/Synchro/Fusion Dragon spread.

**Dragon Extra Deck** — Four Heavenly Dragons: Dark Rebellion (Rank 4: destroys equal numbers on each field), Clear Wing (Synchro 7: destroys an Effect Monster), Starving Venom (DARK Fusion: zeroes and negates a monster). Others: Starving Venom Fusion Dragon, Clear Wing Synchro Dragon, Starving Venom Wing Dragon, Arc Rebellion Xyz Dragon (Rank 5), Raider's Knight (Rank 4 rank-up), Supreme King Dragon Clear Wing (Synchro 8: destroys all their face-up monsters), Supreme King Dragon Dark Rebellion, Z-ARC, Arcray, Vortex, Override ×2.

**Generic Main Deck staples** — Ghost Ogre ×2, Infinite Impermanence ×3, Effect Veiler ×1, Dark Ruler No More ×2.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source by script; "Notes" are analysis derived from that text. Pulled 2026-12-12._

### 6.1 Odd-Eyes Pendulums

#### Odd-Eyes Pendulum Dragon, Four Heavenly Dragons — ×3

- Password **75787708** · Pendulum Effect · DARK · Dragon · Level 7 · Pendulum Scale 4 · ATK 2500 / DEF 2000 · TCG release 2026-09-04 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-09-04) — high fabrication risk, re-verify each session

> [ Pendulum Effect ]
> During your Main Phase: You can destroy this card, and if you do, add 1 Pendulum Monster with 1500 or less ATK from your Deck to your hand, also for the rest of this turn, you cannot activate monster effects on the field until you Pendulum Summon. You can only use this effect of "Odd-Eyes Pendulum Dragon, Four Heavenly Dragons" once per turn.
>
> [ Monster Effect ]
> This Pendulum Summoned card gains these effects.
> ● Gains ATK equal to the difference in the Pendulum Scales of the 2 cards in your Pendulum Zones x 300.
> ● Any battle damage your opponent takes from battles involving this card is doubled.
> If this card in the Monster Zone is destroyed by battle or card effect: You can add this card to your hand, then if it was destroyed by your opponent's card, you can Special Summon it. You can only use this effect of "Odd-Eyes Pendulum Dragon, Four Heavenly Dragons" once per turn.

**Notes:**
- DARK Dragon Pendulum Level 7, 2500/2000, Scale 4. Pendulum Effect (Main Phase): destroy it, add a Pendulum Monster with **1500 or less ATK** from the Deck — Horoscope (1200), Harmonizing (0) or Gate Zero (0); then no monster effects **on the field** until you Pendulum Summon this turn.
- Pendulum Summoned: gains (difference between your two scales) × 300 ATK, and battle damage it deals is doubled. Scales 1 and 8: 4600 ATK; 9200 on a direct attack.
- Destroyed in the Monster Zone by battle or effect: add it to the hand, and Special Summon it if the opponent's card destroyed it. Destroyed in the Pendulum Zone (by its own effect) it goes face-up to the Extra Deck, ready to be Pendulum Summoned from there.

#### Odd-Eyes Arc Pendulum Dragon — ×3

- Password **14105623** · Pendulum Normal · DARK · Dragon · Level 7 · Pendulum Scale 8 · ATK 2700 / DEF 2000 · TCG release 2017-10-05 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> If an "Odd-Eyes" card(s) you control is destroyed by battle or card effect: You can Special Summon 1 "Odd-Eyes" monster from your hand, Deck, or GY. You can only use this effect of "Odd-Eyes Arc Pendulum Dragon" once per turn.
>
> [ Monster Effect ]
> ''Made from miracles, this valiant and beautiful dragon has gleaming eyes that reflect an arc drawn in the sky.''

**Notes:**
- DARK Dragon **Normal** Pendulum Level 7, 2700/2000, Scale 8. Pendulum Effect: when an Odd-Eyes card you control is destroyed by battle or effect, Special Summon an Odd-Eyes monster from hand, Deck or GY (once per turn).
- A Scale 8 that is itself an "Odd-Eyes" card, so Spiral Flame Strike's destroy mode is live once it is placed.

#### Odd-Eyes Revolution Dragon — ×2

- Password **16306932** · Pendulum Effect · LIGHT · Dragon · Level 12 · Pendulum Scale 12 · ATK ? / DEF ? · TCG release 2020-08-06 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> You cannot Pendulum Summon monsters, except Dragon monsters. This effect cannot be negated. You can target 1 Dragon Fusion, Synchro, or Xyz Monster in your GY; destroy this card, and if you do, Special Summon that target.
>
> [ Monster Effect ]
> Cannot be Normal Summoned/Set. Must be Pendulum Summoned (from your hand), or be Special Summoned (from your hand) by Tributing 3 Dragon monsters (1 Fusion, 1 Synchro, and 1 Xyz). You can discard this card and pay 500 LP: Add 1 Level 8 or lower Dragon Pendulum Monster from your Deck to your hand. Gains ATK/DEF equal to half of your opponent's LP. Once per turn: You can pay half your LP; shuffle all other cards from the field and the GYs into the Deck.

**Notes:**
- LIGHT Dragon Pendulum Level 12, ?/?, Scale 12. Can't be Normal Summoned; Pendulum Summon from the hand only, or Tribute 3 Dragons (1 Fusion, 1 Synchro, 1 Xyz).
- Discard it + pay 500 LP: add a Level 8 or lower Dragon Pendulum from the Deck (FHD, Arc Pendulum, Darkwurm) — its main job here. Scale 12 locks Pendulum Summons to Dragons.

#### Duelist Alliance — ×2

- Password **37469904** · **Normal Spell** · TCG release 2017-05-04 · TCG F&L: **Unlimited**

> If there is a card in the Pendulum Zone: Add 1 "Pendulum" Pendulum Monster or "Pendulum" Spell/Trap from your Deck to your hand. You can only activate 1 "Duelist Alliance" per turn.

**Notes:**
- Normal Spell, 1 per turn. If a card is in a Pendulum Zone: add a "Pendulum" Pendulum Monster or "Pendulum" Spell/Trap — FHD, Odd-Eyes Arc Pendulum Dragon or Pendulum Call.

#### Spiral Flame Strike — ×3

- Password **82768499** · **Normal Spell** · TCG release 2017-05-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects;
> ● If you control an "Odd-Eyes" card: Target 1 card on the field; destroy it.
> ● Add to your hand, 1 Level 7 "Odd-Eyes" monster from your Deck, or 1 face-up Level 7 "Odd-Eyes" Pendulum Monster from your Extra Deck.

**Notes:**
- Normal Spell; one mode: (if you control an "Odd-Eyes" card) destroy a card on the field, or add a Level 7 "Odd-Eyes" monster from the Deck (FHD, Arc Pendulum) or a face-up Level 7 Odd-Eyes Pendulum from the Extra Deck.
- No once-per-turn — all three copies can be used in one turn.

#### Sky Iris — ×1

- Password **27813661** · **Field Spell** · TCG release 2015-12-03 · TCG F&L: **Unlimited**

> Your opponent cannot target "Magician", "Performapal", or "Odd-Eyes" cards in your Pendulum Zones with card effects. You can target 1 other face-up card you control; destroy it, and if you do, add 1 "Odd-Eyes" card from your Deck to your hand. You can only use this effect of "Sky Iris" once per turn.

**Notes:**
- Field Spell. They can't target your Magician/Performapal/Odd-Eyes cards in the Pendulum Zones. Destroy another face-up card you control (e.g. a used scale) to add an "Odd-Eyes" card from the Deck (once per turn).

#### Odd-Eyes Fusion — ×1

- Password **48144509** · **Normal Spell** · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> Fusion Summon 1 Dragon Fusion Monster from your Extra Deck, using monsters from your hand or field as Fusion Materials. If your opponent controls 2 or more monsters and you control no monsters, you can also use up to 2 "Odd-Eyes" monsters in your Extra Deck as Fusion Materials. You can only activate 1 "Odd-Eyes Fusion" per turn.

**Notes:**
- Normal Spell, 1 per turn. Fusion Summon a Dragon Fusion with hand/field materials; if they control 2+ monsters and you control none, up to 2 "Odd-Eyes" monsters in your Extra Deck can be material (e.g. Vortex: 1 Odd-Eyes + 1 Pendulum).

#### Odd-Eyes Override Dragon — ×2

- Password **58083496** · Link Effect · LIGHT · Dragon · Link-3 · ATK 2500 · Arrows: Bottom-Left, Bottom, Bottom-Right · TCG release 2026-08-06 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-08-06) — high fabrication risk, re-verify each session

> 2+ monsters, including a Pendulum Monster
> You can target 1 other card you control; destroy it, and if you do, draw 1 card. During your turn, when your opponent activates a card or effect (Quick Effect): You can discard 1 card; negate that effect. You can only use each of the preceding effects of "Odd-Eyes Override Dragon" once per turn. If you destroyed a Pendulum Monster Card by this card's first effect, during your Main Phase this turn, you can conduct 1 Pendulum Summon of a "Performapal" monster(s), "Magician" Pendulum Monster(s), and/or "Odd-Eyes" monster(s), in addition to your Pendulum Summon (you can only gain this effect once per turn).

**Notes:**
- LIGHT Dragon Link-3, 2500, arrows Bottom-Left / Bottom / Bottom-Right (2+ monsters including a Pendulum). Destroy another card you control: draw 1; if that was a Pendulum Monster Card, gain an extra Pendulum Summon of Performapal/Magician/Odd-Eyes this turn.
- Your turn: discard 1 to negate an effect the opponent activates. Its three bottom arrows give zones for Pendulum Summons from the Extra Deck.

#### Odd-Eyes Vortex Dragon — ×1

- Password **53262004** · Fusion Effect · WIND · Dragon · Level 7 · ATK 2500 / DEF 3000 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> 1 "Odd-Eyes" monster + 1 Pendulum Monster
> When this card is Special Summoned: You can target 1 opponent's face-up Attack Position monster; return it to the hand. When a Spell/Trap Card or another monster's effect is activated (Quick Effect): You can shuffle 1 face-up Pendulum Monster from your Extra Deck into the Deck, negate the activation, and if you do, destroy that card. You can only use each effect of "Odd-Eyes Vortex Dragon" once per turn.

**Notes:**
- WIND Dragon Fusion Level 7, 2500/3000 (1 Odd-Eyes + 1 Pendulum Monster). Special Summoned: bounce one of their face-up Attack Position monsters. Quick Effect: shuffle a face-up Pendulum from your Extra Deck to negate an activation and destroy it.

#### Odd-Eyes Arcray Dragon — ×1

- Password **6218704** · Fusion Pendulum Effect · LIGHT · Dragon · Level 12 · Pendulum Scale 13 · ATK 4000 / DEF 4000 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> If you have 2 cards in your Pendulum Zone: You can Special Summon this card, then you can shuffle 1 card from your Pendulum Zone into the Deck, then, if it returned to your Extra Deck, you can Special Summon it, ignoring its Summoning conditions. You can only use this effect of "Supreme Celestial King Odd-Eyes Arc-Ray Dragon" once per turn.
>
> [ Monster Effect ]
> 4 Dragon monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum)
> (This card is always treated as "Supreme King Z-ARC".)
> This face-down card in the Extra Deck must first be either Fusion Summoned, or Special Summoned by Tributing 1 Level 12 DARK "Supreme King Z-ARC". If this card is Special Summoned from the Extra Deck: You can place 1 Pendulum Monster from your Deck in your Pendulum Zone. If this card in the Monster Zone is destroyed: You can place this card in your Pendulum Zone.

**Notes:**
- LIGHT Dragon Fusion Pendulum Level 12, 4000/4000, Scale 13. Always treated as "Supreme King Z-ARC". 4 Dragons (Fusion, Synchro, Xyz, Pendulum) or Tribute a Level 12 DARK Z-ARC.
- Special Summoned from the Extra Deck: place a Pendulum from the Deck in your Pendulum Zone. The card text calls it "Supreme Celestial King Odd-Eyes Arc-Ray Dragon" (its OCG name) in its once-per-turn clause.

### 6.2 Magician & Performapal Pendulums

#### Astrograph Sorcerer, the Starfrost Magician — ×3

- Password **48171151** · Pendulum Effect · DARK · Spellcaster · Level 7 · Pendulum Scale 1 · ATK 2500 / DEF 2000 · TCG release 2026-09-04 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-09-04) — high fabrication risk, re-verify each session

> [ Pendulum Effect ]
> During your Main Phase: You can destroy this card, and if you do, place 1 Pendulum Monster whose Pendulum Scale is 1 from your hand or Deck in your Pendulum Zone, except "Astrograph Sorcerer, the Starfrost Magician", but it cannot activate its Pendulum Effects this turn. You can only use this effect of "Astrograph Sorcerer, the Starfrost Magician" once per turn.
>
> [ Monster Effect ]
> If a face-up Monster Card(s) you control is destroyed by battle or card effect: You can Special Summon this card from your hand, then you can Special Summon 1 of those destroyed monsters from your GY or face-up Extra Deck. During the Main Phase (Quick Effect): You can Tribute this card, then you can Fusion Summon 1 Dragon Fusion Monster from your Extra Deck, by shuffling its materials from your field and/or face-up Extra Deck into the Deck. You can only use each effect of "Astrograph Sorcerer, the Starfrost Magician" once per turn.

**Notes:**
- DARK Spellcaster Pendulum Level 7, 2500/2000, Scale 1. Pendulum Effect: destroy it, place a Scale 1 Pendulum (not Astrograph) from the hand or Deck — **Horoscope Sorcerer** — which can't use its Pendulum Effects this turn. This is a "Magician" Pendulum Effect, so it blocks Pendulum Call that turn.
- Monster: when your face-up Monster Card is destroyed, Special Summon it from the hand and revive one destroyed monster. Main Phase Quick Effect: Tribute it to Fusion Summon a Dragon Fusion by shuffling materials from the field and/or face-up Extra Deck.
- 2500 ATK: Horoscope can search it.

#### Horoscope Sorcerer, the Stargazer Magician — ×3

- Password **1186447** · Pendulum Effect · DARK · Spellcaster · Level 5 · Pendulum Scale 1 · ATK 1200 / DEF 2400 · TCG release 2026-09-04 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-09-04) — high fabrication risk, re-verify each session

> [ Pendulum Effect ]
> When a Spell Card or effect activated by your opponent resolves, if you control a "Magician" Pendulum Monster or an "Odd-Eyes" monster, you can negate that effect, then destroy this card. You can only use this effect of "Horoscope Sorcerer, the Stargazer Magician" once per turn.
>
> [ Monster Effect ]
> If this card is in your hand: You can discard 1 other "Magician" Pendulum Monster, "Performapal" monster, or "Odd-Eyes" monster; Special Summon this card. If this card is Special Summoned: You can add 1 Pendulum Monster with 2500 ATK from your Deck to your hand. You can target 1 Pendulum Monster Card you control; destroy it, then you can add 1 face-up Pendulum Monster from your Extra Deck to your hand. You can only use each effect of "Horoscope Sorcerer, the Stargazer Magician" once per turn.

**Notes:**
- DARK Spellcaster Pendulum Level 5, 1200/2400, Scale 1. Discard another Magician Pendulum, Performapal or Odd-Eyes monster: Special Summon it from the hand. Special Summoned: add a Pendulum with **2500 ATK** (FHD, Astrograph).
- Destroy a Pendulum Monster Card you control, then add a face-up Pendulum from the Extra Deck. Pendulum Effect: negate a Spell effect the opponent activated as it resolves (needs a Magician Pendulum or Odd-Eyes monster), then destroy itself.
- 1200 ATK: FHD can search it.

#### Performapal Skullcrobat Joker — ×3

- Password **40318957** · Pendulum Effect · DARK · Spellcaster · Level 4 · Pendulum Scale 8 · ATK 1800 / DEF 100 · TCG release 2015-12-03 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> You cannot Pendulum Summon monsters, except "Performapal" monsters, "Magician" Pendulum Monsters, and "Odd-Eyes" monsters. This effect cannot be negated.
>
> [ Monster Effect ]
> When this card is Normal Summoned: You can add 1 "Performapal" monster, "Magician" Pendulum Monster, or "Odd-Eyes" monster from your Deck to your hand, except "Performapal Skullcrobat Joker".

**Notes:**
- DARK Spellcaster Pendulum Level 4, 1800/100, Scale 8. **Normal Summoned** (not Special): add a Performapal, Magician Pendulum or Odd-Eyes monster from the Deck.
- As a scale it locks Pendulum Summons to Performapal / Magician Pendulum / Odd-Eyes (can't be negated) — Darkwurm and Gate Zero can't be Pendulum Summoned past it.

#### Oafdragon Magician — ×1

- Password **14920218** · Pendulum Effect · WIND · Spellcaster · Level 6 · Pendulum Scale 2 · ATK 2100 / DEF 1400 · TCG release 2015-12-03 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> If you have a "Magician" card in your other Pendulum Zone: You can add 1 face-up "Magician" or "Odd-Eyes" Pendulum Monster from your Extra Deck to your hand, except "Oafdragon Magician". You can only use this effect of "Oafdragon Magician" once per turn.
>
> [ Monster Effect ]
> If this card is Normal or Special Summoned: You can target 1 "Magician" Pendulum Monster or "Odd-Eyes" monster in your Graveyard, except "Oafdragon Magician"; add it to your hand. You can only use this effect of "Oafdragon Magician" once per turn.

**Notes:**
- WIND Spellcaster Pendulum Level 6, 2100/1400, Scale 2. Normal/Special Summoned: add a Magician Pendulum or Odd-Eyes monster from the GY. Pendulum Effect (other zone has a Magician): add a face-up Magician/Odd-Eyes Pendulum from the Extra Deck.

#### Black Fang Magician — ×1

- Password **75672051** · Pendulum Effect · DARK · Spellcaster · Level 4 · Pendulum Scale 8 · ATK 1700 / DEF 800 · TCG release 2017-06-22 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> Once per turn: You can target 1 face-up monster your opponent controls; its ATK becomes half its current ATK (until the end of this turn), then destroy this card.
>
> [ Monster Effect ]
> (This card is always treated as an "Xyz Dragon" card.)
> If this card is destroyed by battle or card effect: You can target 1 DARK Spellcaster-Type monster in your Graveyard; Special Summon it.

**Notes:**
- DARK Spellcaster Pendulum Level 4, 1700/800, Scale 8. Always treated as an "Xyz Dragon" card. Destroyed: revive a DARK Spellcaster from the GY. Pendulum Effect: halve an opponent's monster's ATK, then destroy itself.
- A "Magician" Pendulum, so it is a legal partner for Harmonizing Magician; Harmonizing's Deck Summon can call it.

#### Harmonizing Magician — ×2

- Password **73941492** · Pendulum Tuner Effect · DARK · Spellcaster · Level 4 · Pendulum Scale 8 · ATK 0 / DEF 0 · TCG release 2017-06-22 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> All monsters you control gain 100 ATK and DEF for each face-up "Magician" Pendulum Monster with different names in your Extra Deck.
>
> [ Monster Effect ]
> Cannot be Special Summoned from the Extra Deck. Cannot be used as material for a Fusion, Synchro, or Xyz Summon, unless all other materials are "Magician" Pendulum Monsters. When this card is Pendulum Summoned from the hand: You can Special Summon 1 "Magician" Pendulum Monster from your Deck in Defense Position, except "Harmonizing Magician", but negate its effects, also banish it when it leaves the field. You can only use this effect of "Harmonizing Magician" once per turn.

**Notes:**
- DARK Spellcaster Pendulum **Tuner** Level 4, 0/0, Scale 8. Can't be Special Summoned from the Extra Deck. Fusion/Synchro/Xyz material only if all other materials are Magician Pendulums.
- Pendulum Summoned from the **hand**: Special Summon a Magician Pendulum (not Harmonizing) from the Deck in Defense Position, effects negated, banished when it leaves the field. Pendulum Effect: +100 ATK/DEF to your monsters per differently named face-up Magician Pendulum in your Extra Deck.
- 0 ATK: FHD can search it.

#### Pendulum Call — ×2

- Password **53208660** · **Normal Spell** · TCG release 2015-12-03 · TCG F&L: **Unlimited**

> Discard 1 card; add 2 "Magician" Pendulum Monsters with different names from your Deck to your hand, also, until the end of your opponent's next turn after this card resolves, "Magician" cards in your Pendulum Zones cannot be destroyed by card effects. You can only activate 1 "Pendulum Call" per turn. You cannot activate this card if you activated a "Magician" monster's Pendulum Effect this turn.

**Notes:**
- Normal Spell, 1 per turn. Discard 1: add 2 differently named Magician Pendulums (Astrograph, Horoscope, Oafdragon, Black Fang, Harmonizing); your Magician scales can't be destroyed by card effects until the end of the opponent's next turn.
- **Can't be activated after you activated a Magician monster's Pendulum Effect that turn** (e.g. Astrograph's).

### 6.3 Supreme King

#### Supreme King Dragon Darkwurm — ×1

- Password **69610326** · Pendulum Effect · DARK · Dragon · Level 4 · Pendulum Scale 5 · ATK 1800 / DEF 1200 · TCG release 2017-05-04 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> Once per turn, if you control no monsters: You can place 1 "Supreme King Gate" Pendulum Monster from your Deck in your Pendulum Zone, also you cannot Pendulum Summon monsters for the rest of this turn, except DARK monsters.
>
> [ Monster Effect ]
> If this card is Normal or Special Summoned: You can add 1 "Supreme King Gate" Pendulum Monster from your Deck to your hand. If this card is in your GY and you control no monsters: You can Special Summon this card. You can only use each monster effect of "Supreme King Dragon Darkwurm" once per turn.

**Notes:**
- DARK Dragon Pendulum Level 4, 1800/1200, Scale 5. Normal/Special Summoned: add a "Supreme King Gate" Pendulum (Gate Zero). GY: Special Summons itself if you control no monsters.
- Pendulum Effect (you control no monsters): place a Supreme King Gate from the Deck in your Pendulum Zone; DARK-only Pendulum Summons that turn. Not a Performapal/Magician/Odd-Eyes, so Skullcrobat's scale blocks its Pendulum Summon.

#### Supreme King Gate Zero — ×1

- Password **96227613** · Pendulum Effect · DARK · Fiend · Level 7 · Pendulum Scale 0 · ATK 0 / DEF 0 · TCG release 2017-05-04 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> If you control "Supreme King Z-ARC", you take no damage. Once per turn, if you have "Supreme King Gate Infinity" in your other Pendulum Zone: You can destroy both cards in your Pendulum Zones, and if you do, add 1 "Polymerization" Spell Card or "Fusion" Spell Card from your Deck to your hand.
>
> [ Monster Effect ]
> Once per turn: You can target 1 other face-up card you control; destroy both it and this card, and if you do, Special Summon 1 Dragon-Type Fusion or Synchro Monster from your Extra Deck, but its ATK and DEF become 0, it has its effects negated, also it cannot be used as a Material for a Synchro or Xyz Summon. If this card in the Monster Zone is destroyed by battle or card effect: You can place this card in your Pendulum Zone.

**Notes:**
- DARK Fiend Pendulum Level 7, 0/0, Scale 0. Monster: destroy itself + another face-up card you control to Special Summon a Dragon Fusion or Synchro from the Extra Deck — 0 ATK/DEF, negated, not Synchro/Xyz material (Link material is fine, e.g. Override).
- Pendulum Effect: no damage while you control Supreme King Z-ARC. Its Gate Infinity search is dead text (no Gate Infinity here).

#### Soul of the Supreme King — ×1

- Password **92428405** · **Normal Trap** · TCG release 2023-03-09 · TCG F&L: **Unlimited**

> Pay half your LP; Special Summon 1 "Supreme King Z-ARC" from your Extra Deck, ignoring its Summoning conditions, but negate its effects. It is returned to the Extra Deck during the End Phase of the next turn. When your opponent activates a Spell Card or effect: You can banish this card from your GY and 1 "Supreme King Z-ARC" from your face-up Monster Zone; Special Summon up to 1 each "Pendulum Dragon", "Xyz Dragon", "Synchro Dragon", and "Fusion Dragon" monsters from your hand, Deck, Extra Deck, and/or GY.

**Notes:**
- Normal Trap. Pay half your LP: Special Summon Supreme King Z-ARC from the Extra Deck ignoring its conditions, effects negated; it returns to the Extra Deck at the End Phase of the next turn.
- GY: when the opponent activates a Spell: banish this card and a face-up Z-ARC from your Monster Zone to Special Summon up to 1 each "Pendulum Dragon", "Xyz Dragon", "Synchro Dragon" and "Fusion Dragon" from hand, Deck, Extra Deck and/or GY.

#### Supreme King Z-ARC — ×1

- Password **13331639** · Fusion Pendulum Effect · DARK · Dragon · Level 12 · Pendulum Scale 1 · ATK 4000 / DEF 4000 · TCG release 2017-05-04 · TCG F&L: **Unlimited**

> [ Pendulum Effect ]
> Fusion, Synchro, and Xyz Monsters your opponent controls cannot activate their effects. Once per turn, when a card(s) is added from the Main Deck to your opponent's hand (except during the Draw Phase or the Damage Step): You can destroy that card(s).
>
> [ Monster Effect ]
> 4 Dragon monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum)
> Must be Fusion Summoned. If this card is Special Summoned: Destroy all cards your opponent controls. Cannot be destroyed by your opponent's card effects. Your opponent cannot target this card with card effects. When this card destroys an opponent's monster by battle: You can Special Summon 1 "Supreme King Dragon" monster from your Deck or Extra Deck. If this card in the Monster Zone is destroyed by battle or card effect: You can place this card in your Pendulum Zone.

**Notes:**
- DARK Dragon Fusion Pendulum Level 12, 4000/4000, Scale 1. Must be Fusion Summoned (4 Dragons: Fusion, Synchro, Xyz, Pendulum) — or Special Summoned by Soul of the Supreme King, ignoring that condition.
- Special Summoned: destroy all cards they control (negated when Soul of the Supreme King Summons it). Pendulum Effect: their Fusion/Synchro/Xyz Monsters can't activate effects.

#### Supreme King Dragon Clear Wing — ×1

- Password **70771599** · Synchro Effect · DARK · Dragon · Level 8 · ATK 2500 / DEF 2000 · TCG release 2017-08-03 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner DARK Pendulum Monsters
> If this card is Synchro Summoned: You can destroy all face-up monsters your opponent controls. Once per turn, before damage calculation, if this card battles an opponent's monster: You can destroy that monster, and if you do, inflict damage to your opponent equal to the destroyed monster's original ATK. If this card is in your GY: You can Tribute 2 "Supreme King Dragon" monsters; Special Summon this card.

**Notes:**
- DARK Dragon Synchro Level 8, 2500/2000 (1 Tuner + 1+ non-Tuner **DARK Pendulum** Monsters). Synchro Summoned: destroy all face-up monsters they control.
- Route: Harmonizing Magician (Tuner 4) + Black Fang Magician (4) — Black Fang is a Magician, so Harmonizing's material restriction is met.

#### Supreme King Dragon Dark Rebellion — ×1

- Password **42160203** · Xyz Effect · DARK · Dragon · Rank 4 · ATK 2500 / DEF 2000 · TCG release 2017-08-03 · TCG F&L: **Unlimited**

> 2 Level 4 DARK Pendulum Monsters
> Once per turn, before damage calculation, if this card battles an opponent's monster: You can detach 1 material from this card; until the end of this turn, change the ATK of that face-up opponent's monster to 0, and if you do, this card gains ATK equal to the original ATK of that opponent's monster. During the Battle Phase (Quick Effect): You can return this card to the Extra Deck; Special Summon up to 2 face-up "Supreme King Dragon" and/or "Supreme King Gate" Pendulum Monsters from your Extra Deck in Defense Position.

**Notes:**
- DARK Dragon Xyz Rank 4, 2500/2000 (2 Level 4 DARK **Pendulum** Monsters). Zeroes a battling monster's ATK; in the Battle Phase returns itself to Summon 2 Supreme King Dragon/Gate Pendulums from the Extra Deck.

### 6.4 Dragon Extra Deck (Four Heavenly Dragons & others)

#### Dark Rebellion Xyz Dragon, Four Heavenly Dragons — ×1

- Password **90091224** · Xyz Effect · DARK · Dragon · Rank 4 · ATK 2500 / DEF 2000 · TCG release 2026-11-12 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-11-12) — high fabrication risk, re-verify each session

> 2 Level 4 DARK monsters
> (This card is always treated as a "The Phantom Knights" card.)
> If this card is Special Summoned: You can target an equal number of cards on each field; destroy them. When your opponent activates a card or effect (Quick Effect): You can detach 1 material from this card; Special Summon 1 Rank 4 DARK Xyz Monster from your Extra Deck, using this card you control (this is treated as an Xyz Summon, transfer this card's materials). You can only use each effect of "Dark Rebellion Xyz Dragon, Four Heavenly Dragons" once per turn.

**Notes:**
- DARK Dragon Xyz Rank 4, 2500/2000 (2 Level 4 DARK monsters). Always treated as "The Phantom Knights". Special Summoned: target an equal number of cards on each field and destroy them — a board breaker the hand test doesn't count.
- Quick Effect (when the opponent activates something): detach 1 to rank into a Rank 4 DARK Xyz using it.

#### Clear Wing Synchro Dragon, Four Heavenly Dragons — ×1

- Password **54603525** · Synchro Effect · WIND · Dragon · Level 7 · ATK 2500 / DEF 2000 · TCG release 2026-11-12 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-11-12) — high fabrication risk, re-verify each session

> 1 Tuner + 1+ non-Tuners
> (This card is always treated as a "Speedroid" card.)
> If this card is Special Summoned: You can destroy 1 Effect Monster your opponent controls, and if you do, this card gains ATK equal to that monster's original ATK. When your opponent activates a card or effect (Quick Effect): You can Special Summon 1 Level 4 or lower WIND Tuner from your hand or GY (but negate its effects), then immediately after this effect resolves, you can Synchro Summon 1 WIND Synchro Monster. You can only use each effect of "Clear Wing Synchro Dragon, Four Heavenly Dragons" once per turn.

**Notes:**
- WIND Dragon Synchro Level 7, 2500/2000 (1 Tuner + 1+ non-Tuners). Always treated as "Speedroid". Special Summoned: destroy an Effect Monster they control and gain its original ATK.
- Quick Effect: Special Summon a Level 4 or lower WIND Tuner from hand/GY to Synchro Summon a WIND Synchro — this deck has no WIND Tuner, so that half is usually dead.

#### Starving Venom Fusion Dragon, Four Heavenly Dragons — ×1

- Password **27118421** · Fusion Effect · DARK · Dragon · Level 8 · ATK 2800 / DEF 2000 · TCG release 2026-11-12 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-11-12) — high fabrication risk, re-verify each session

> 2 DARK monsters on the field
> (This card is always treated as a "Predaplant" card.)
> If this card is Special Summoned: You can target 1 other face-up monster on the field; change its ATK to 0, negate its effects, also it becomes DARK. When your opponent activates a card or effect (Quick Effect): You can Fusion Summon 1 DARK Fusion Monster from your Extra Deck using DARK monsters on either field, including this card. You can only use each effect of "Starving Venom Fusion Dragon, Four Heavenly Dragons" once per turn.

**Notes:**
- DARK Dragon Fusion Level 8, 2800/2000 (2 DARK monsters on the field). Always treated as "Predaplant". Special Summoned: a face-up monster becomes 0 ATK, negated and DARK.
- Quick Effect: Fusion Summon a DARK Fusion using DARK monsters on **either** field, including itself — that monster you made DARK can be material.

#### Starving Venom Fusion Dragon — ×1

- Password **41209827** · Fusion Effect · DARK · Dragon · Level 8 · ATK 2800 / DEF 2000 · TCG release 2016-11-03 · TCG F&L: **Unlimited**

> 2 DARK monsters on the field, except Tokens
> If this card is Fusion Summoned: You can make this card gain ATK equal to 1 opponent's Special Summoned monster, until the end of this turn. Once per turn: You can target 1 Level 5 or higher monster your opponent controls; until the End Phase, this card's name becomes that monster's original name, and replace this effect with that monster's original effects. If this Fusion Summoned card is destroyed: You can destroy all your opponent's Special Summoned monsters.

**Notes:**
- DARK Dragon Fusion Level 8, 2800/2000 (2 DARK monsters on the field, except Tokens). Copies a Level 5+ opponent monster's name and effects; destroyed while Fusion Summoned: destroy all their Special Summoned monsters.

#### Clear Wing Synchro Dragon — ×1

- Password **82044280** · Synchro Effect · WIND · Dragon · Level 7 · ATK 2500 / DEF 2000 · TCG release 2015-05-14 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> Once per turn, when another Level 5 or higher monster activates its effect on the field (Quick Effect): You can negate the activation, and if you do, destroy it. Once per turn, when a monster effect is activated that targets 1 Level 5 or higher monster on the field (and no other cards) (Quick Effect): You can negate the activation, and if you do, destroy it. If this card's effect destroys a monster, this card gains ATK equal to the destroyed monster's original ATK until the end of this turn.

**Notes:**
- WIND Dragon Synchro Level 7, 2500/2000. Negates and destroys a Level 5+ monster effect activation, or an effect targeting a single Level 5+ monster (once per turn each).

#### Starving Venom Wing Dragon — ×1

- Password **5148778** · Fusion Pendulum Effect · DARK · Dragon · Level 10 · Pendulum Scale 10 · ATK 3300 / DEF 2500 · TCG release 2026-05-07 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-05-07) — high fabrication risk, re-verify each session

> [ Pendulum Effect ]
> Each time a monster(s) is Special Summoned to your opponent's field, place 1 Predator Counter on it, and if it is Level 2 or higher, it becomes Level 1 as long as it has a Predator Counter.
>
> [ Monster Effect ]
> 1 Fusion Monster + 1 "Clear Wing" monster
> Once per turn, if your opponent Special Summons a monster(s) face-up (except during the Damage Step): You can target 1 of them; this card gains ATK equal to that monster's ATK, and if it does, that monster's effects are negated. These changes last until the end of this turn. Once per turn, when another card or their effect is activated on the field (Quick Effect): You can destroy 1 card on the field. If this card in the Monster Zone is destroyed: You can place this card in your Pendulum Zone.

**Notes:**
- DARK Dragon Fusion Pendulum Level 10, 3300/2500, Scale 10 (1 Fusion Monster + 1 "Clear Wing" monster). Negates a monster they Special Summon and gains its ATK; Quick Effect: destroy a card when another card or effect is activated on the field.
- New in mk2, replacing Odd-Eyes Absolute Dragon.

#### Arc Rebellion Xyz Dragon — ×1

- Password **64276752** · Xyz Effect · DARK · Dragon · Rank 5 · ATK 3000 / DEF 2500 · TCG release 2020-11-05 · TCG F&L: **Unlimited**

> 3 Level 5 monsters
> This Xyz Summoned card cannot be destroyed by card effects. You can detach 1 material from this card; this card gains ATK equal to the total original ATK of all other monsters on the field, then, if this card has a DARK Xyz Monster as material, negate the effects of all other face-up monsters on the field. After this effect resolves, you cannot declare attacks with other monsters for the rest of this turn. You can only use this effect of "Arc Rebellion Xyz Dragon" once per turn.

**Notes:**
- DARK Dragon Xyz Rank 5, 3000/2500 (3 Level 5 monsters). Xyz Summoned: can't be destroyed by effects. Detach: gain the other monsters' ATK and, with a DARK Xyz as material, negate all other face-up monsters.
- Only Horoscope Sorcerer is Level 5 in the Main Deck, so it is hard to reach.

#### Raider's Knight — ×1

- Password **28781003** · Xyz Effect · DARK · Warrior · Rank 4 · ATK 2000 / DEF 0 · TCG release 2020-11-05 · TCG F&L: **Unlimited**

> 2 Level 4 DARK monsters
> (This card is always treated as a "The Phantom Knights" and "Raidraptor" card.)
> You can detach 1 material from this card; Special Summon from your Extra Deck, 1 "The Phantom Knights", "Raidraptor", or "Xyz Dragon" Xyz Monster that is 1 Rank higher or lower than this card, by using this face-up card you control as material, but destroy it during your opponent's next End Phase. (This is treated as an Xyz Summon. Transfer its materials to the Summoned monster.) You can only use this effect of "Raider's Knight" once per turn.

**Notes:**
- DARK Warrior Xyz Rank 4, 2000/0 (2 Level 4 DARK monsters). Detach: rank up or down by one into a "The Phantom Knights", "Raidraptor" or "Xyz Dragon" Xyz (e.g. Arc Rebellion, Rank 5), destroyed on their next End Phase.

### 6.5 Generic Main Deck staples

#### Ghost Ogre & Snow Rabbit — ×2

- Password **59438930** · Tuner Effect · LIGHT · Psychic · Level 3 · ATK 0 / DEF 1800 · TCG release 2015-05-14 · TCG F&L: **Unlimited**

> When a monster on the field activates its effect, or when a Spell/Trap that is already face-up on the field activates its effect (Quick Effect): You can send this card from your hand or field to the GY; destroy that card on the field. You can only use this effect of "Ghost Ogre & Snow Rabbit" once per turn.

**Notes:**
- LIGHT Psychic Tuner Level 3. Quick Effect from hand or field: destroy a monster that activates its effect on the field, or a face-up Spell/Trap that activates its effect. Once per turn. It destroys rather than negates.

#### Infinite Impermanence — ×3

- Password **10045474** · **Normal Trap** · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> Target 1 face-up monster your opponent controls; negate its effects (until the end of this turn), then, if this card was Set before activation and is on the field at resolution, for the rest of this turn all other Spell/Trap effects in this column are negated. If you control no cards, you can activate this card from your hand.

**Notes:**
- Negates a face-up opponent monster's effects until end of turn. Hand activation only if you control **no cards**.
- Column lock applies only if it was **Set before activation AND is still on the field when it resolves**.

#### Effect Veiler — ×1

- Password **97268402** · Tuner Effect · LIGHT · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-08-07 · TCG F&L: **Unlimited**

> During your opponent's Main Phase (Quick Effect): You can send this card from your hand to the GY, then target 1 Effect Monster your opponent controls; negate the effects of that face-up monster your opponent controls, until the end of this turn.

**Notes:**
- LIGHT Spellcaster Tuner Level 1. Opponent's Main Phase only, from the hand: negate a face-up Effect Monster they control until end of turn.

#### Dark Ruler No More — ×2

- Password **54693926** · **Normal Spell** · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> Negate the effects of face-up monsters your opponent currently controls, until the end of this turn, also for the rest of this turn after this card resolves, your opponent takes no damage. Neither player can activate monster effects in response to this card's activation.

**Notes:**
- Normal Spell. Negates their face-up monsters' effects until end of turn; neither player can respond with monster effects. **After it resolves, the opponent takes no damage this turn.**

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Scale 1 + Scale 8:** Scale 1 = Astrograph or Horoscope; Scale 8 = Arc Pendulum, Skullcrobat, Black Fang or Harmonizing. That pair Pendulum Summons Levels 2–7: FHD, Arc Pendulum, Astrograph (7), Oafdragon (6), Horoscope (5), and the Level 4s.
- **Astrograph → Horoscope:** Astrograph destroys itself to place Horoscope (another Scale 1) from the Deck, so one card becomes a scale *and* a face-up Astrograph in the Extra Deck.
- **FHD's search + lock:** after FHD's Pendulum Effect you can't activate monster effects on the field until you Pendulum Summon. Normal Summon Skullcrobat and use its search before FHD, or go straight to the Pendulum Summon. Whether the lock also covers Pendulum Effects of cards in your Pendulum Zones is a **(ruling — verify)** point; the lines below don't rely on it.
- **FHD damage:** Pendulum Summoned with scales 1 and 8 it has 4600 ATK (plus Harmonizing's +100 per Magician in the Extra Deck if Harmonizing is a scale), and its battle damage is doubled — a single direct attack deals 9200+.
- **Dark Ruler No More** clears effects but removes all damage for the turn. To break a board *and* win with FHD, use Spiral Flame Strike (destroy mode), Dark Rebellion FHD or Supreme King Dragon Clear Wing instead.
- **Harmonizing → Supreme King Dragon Clear Wing:** Harmonizing Pendulum Summoned from the hand Special Summons Black Fang from the Deck; the two (4 + 4, Tuner + DARK Pendulum Magician) make Supreme King Dragon Clear Wing, which destroys all their face-up monsters.
- **Two Level 4 DARK monsters** (Skullcrobat, Black Fang, Darkwurm; Harmonizing only with Black Fang) make Dark Rebellion Xyz Dragon, Four Heavenly Dragons, which destroys an equal number of cards on each field, or Raider's Knight.
- **Extra Deck zone limit:** a Pendulum Summon from the Extra Deck uses the Extra Monster Zone unless a Link (Override, 3 bottom arrows) points to more zones. A Synchro/Xyz/Fusion from the Extra Deck needs the same zones.
- **Pendulum Call before Astrograph:** Pendulum Call can't be activated after a Magician's Pendulum Effect that turn.
- **Destroyed Pendulums stay usable:** Pendulum Monsters destroyed on the field go face-up to the Extra Deck, so next turn's Pendulum Summon can bring them back; Horoscope, Oafdragon and Astrograph can also pull them out.
- **Arc Pendulum's Pendulum Effect** replaces any destroyed Odd-Eyes card you control with an Odd-Eyes from hand, Deck or GY — including when FHD destroys itself for its search **(ruling — verify: FHD's destruction is by card effect, so the condition reads as met)**.
- **Soul of the Supreme King → Z-ARC (negated) → GY effect** on their Spell: banish both for up to 4 Dragons ("Pendulum Dragon": FHD, Arc Pendulum; "Xyz Dragon": Dark Rebellion FHD, Arc Rebellion, Black Fang; "Synchro Dragon": Clear Wing; "Fusion Dragon": Starving Venom).

---

## 8. Game plans & sample lines

### Game plan

**One-line pitch:** Find a Scale 1 and a Scale 8, Pendulum Summon Odd-Eyes and Magicians, and turn them into Dragons — or, going second, Pendulum Summon FHD for 4600 ATK and double damage.

**Going first:** Line A sets the scales and Pendulum Summons; spare Level 4s become Dark Rebellion FHD or Supreme King Dark Rebellion, Level 7s and the Tuner become Clear Wing. Set Soul of the Supreme King and keep hand traps (Ghost Ogre ×2, Imperm ×3, Veiler).

**Going second:** Dark Ruler No More ×2 negate a board (no damage that turn). Supreme King Dragon Clear Wing (Line B) or Dark Rebellion FHD destroy monsters and still allow damage; Spiral Flame Strike destroys one card per copy. With the field clear, one FHD direct attack (Line A) wins.

**Best opening cards:**

- **Astrograph Sorcerer, the Starfrost Magician** ×3 — a scale and a second Scale 1 from one card.
- **Performapal Skullcrobat Joker** ×3 — Normal Summon search.
- **Odd-Eyes Pendulum Dragon, Four Heavenly Dragons** ×3 — searches Harmonizing or Horoscope.
- **Spiral Flame Strike** ×3, **Duelist Alliance** ×2, **Pendulum Call** ×2 — searches.
- **Horoscope Sorcerer** ×3 — Special Summons itself and adds FHD or Astrograph.

**What stops the plan:**

- **Ash Blossom** on Skullcrobat, FHD, Horoscope, Spiral Flame Strike, Duelist Alliance, Pendulum Call or Harmonizing's Deck Summon. Astrograph *places* its Scale 1, which Ash can't negate.
- **Losing a scale** before the Pendulum Summon.
- **Floodgates against Pendulum Summons or the Extra Deck.**

_Lines checked on 2026-12-12 against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested; practise them before relying on them._

### Line A — Skullcrobat + FHD: scales 1/8 and a 4600-ATK FHD (two cards)

**What this combo is about:** Skullcrobat finds Astrograph, Astrograph turns into Horoscope as the Scale 1, FHD searches Harmonizing as the Scale 8, and FHD comes back from the Extra Deck by Pendulum Summon with 4600 ATK and doubled battle damage.

**Starting hand:** Performapal Skullcrobat Joker, Odd-Eyes Pendulum Dragon, Four Heavenly Dragons · **Normal Summon:** Skullcrobat Joker

1. **Normal Summon Skullcrobat Joker**: **add Astrograph Sorcerer, the Starfrost Magician** from the Deck.
2. **Activate Astrograph** in a Pendulum Zone. Its Pendulum Effect: destroy it (it goes face-up to the Extra Deck) and **place Horoscope Sorcerer** (Scale 1) from the Deck in your Pendulum Zone. Horoscope can't use its Pendulum Effects this turn.
3. **Activate FHD** in the other Pendulum Zone. Its Pendulum Effect: destroy it (face-up to the Extra Deck) and **add Harmonizing Magician** (0 ATK) from the Deck. You now can't activate monster effects on the field until you Pendulum Summon.
4. **Activate Harmonizing Magician** in the empty Pendulum Zone (Scale 8). Scales: 1 and 8.
5. **Pendulum Summon:** FHD from the face-up Extra Deck into the Extra Monster Zone, plus any Level 2–7 cards from your hand.
6. FHD was Pendulum Summoned: **2500 + (8 − 1) × 300 = 4600 ATK**, +100 from Harmonizing's Pendulum Effect (Astrograph is a face-up Magician in your Extra Deck) = **4700**. Battle damage it deals is doubled.

**End board:** FHD (4700), Skullcrobat (1900), scales Horoscope 1 / Harmonizing 8, Astrograph face-up in the Extra Deck.

**Key rules:**

- Going second, one direct attack from FHD deals 9400. Clear blockers first with Spiral Flame Strike (you control Odd-Eyes cards) or Line B — **not** Dark Ruler No More, which stops all damage.
- The Extra Monster Zone now holds FHD: any later Synchro/Xyz/Fusion from the Extra Deck needs a free zone (a Link Monster such as Override can provide one).
- Ash Blossom can negate step 1 or step 3. Step 2 places a card, which Ash can't touch.
- If Pendulum Call is in your hand, activate it before step 2 (it can't be activated after Astrograph's Pendulum Effect).

### Line B — Harmonizing into Supreme King Dragon Clear Wing (board wipe)

**What this combo is about:** Harmonizing Magician Pendulum Summoned from the hand Special Summons Black Fang Magician; the two Synchro Summon Supreme King Dragon Clear Wing, which destroys all face-up monsters they control. Damage is still allowed afterwards.

**Starting hand:** Astrograph Sorcerer, the Starfrost Magician, Odd-Eyes Arc Pendulum Dragon, Harmonizing Magician · **Normal Summon:** not needed

1. **Activate Astrograph**; its Pendulum Effect: destroy it and **place Horoscope Sorcerer** (Scale 1) from the Deck.
2. **Activate Odd-Eyes Arc Pendulum Dragon** in the other Pendulum Zone (Scale 8).
3. **Pendulum Summon Harmonizing Magician** from the hand. Leave Astrograph in the Extra Deck so the Extra Monster Zone stays free.
4. Harmonizing was Pendulum Summoned from the hand: **Special Summon Black Fang Magician** from the Deck in Defense Position (effects negated, banished when it leaves the field).
5. **Synchro Summon Supreme King Dragon Clear Wing** (Level 8) with Harmonizing (Tuner, 4) + Black Fang (DARK Pendulum, 4). Black Fang is a Magician Pendulum, so Harmonizing's material restriction is met.
6. Clear Wing was Synchro Summoned: **destroy all face-up monsters they control.**

**End board:** Supreme King Dragon Clear Wing (2500) with scales Horoscope 1 / Arc Pendulum 8. The Normal Summon is still free.

**Key rules:**

- Ash Blossom can negate step 4 (Special Summon from the Deck).
- Black Fang is banished when it leaves the field, so its own revive effect won't trigger as Synchro material.
- With FHD in hand, Pendulum Summon it in step 3 too: from the **hand** it goes to a Main Monster Zone (only Extra Deck Pendulum Summons use the Extra Monster Zone) and has 4600 ATK.

### Line C — Horoscope Sorcerer from two cards

**What this combo is about:** Horoscope Special Summons itself by discarding another Odd-Eyes, Magician Pendulum or Performapal, then adds FHD or Astrograph.

**Starting hand:** Horoscope Sorcerer + any Odd-Eyes monster, Magician Pendulum or Performapal · **Normal Summon:** not needed

1. Horoscope's effect in the hand: **discard the other card**; **Special Summon Horoscope**.
2. Horoscope was Special Summoned: **add a 2500-ATK Pendulum** — FHD (for Line A's steps 3–6) or Astrograph (for Line A's step 2 / Line B's step 1).

**Key rules:**

- Discarding Skullcrobat wastes its Normal Summon search; discard a spare FHD, Arc Pendulum or Revolution Dragon when you can.
- Horoscope on the field is a Level 5 — no Rank 5 partner except a second Horoscope (Arc Rebellion needs three Level 5s).

### Line D — Two Level 4 DARKs into Dark Rebellion Xyz Dragon, Four Heavenly Dragons

**What this combo is about:** Any two Level 4 DARK monsters (Skullcrobat, Black Fang, Darkwurm; Harmonizing only together with Black Fang) Xyz Summon Dark Rebellion FHD, which destroys an equal number of cards on each field.

1. Put two Level 4 DARK monsters on the field (e.g. Normal Summon Skullcrobat + Pendulum Summon Black Fang with a 1/8 scale).
2. **Xyz Summon Dark Rebellion Xyz Dragon, Four Heavenly Dragons.**
3. Special Summoned: **target an equal number of cards on each field and destroy them** — e.g. a used scale or Skullcrobat of yours for each of their cards.

**Key rules:**

- Destroying your own Odd-Eyes card can trigger Arc Pendulum's Pendulum Effect (if it is a scale): Special Summon an Odd-Eyes from hand, Deck or GY.
- Its Quick Effect ranks into Supreme King Dragon Dark Rebellion or Raider's Knight (Rank 4 DARK) when they activate something.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations, attacks or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Odd-Eyes Revolution Dragon | You cannot Pendulum Summon monsters, except Dragon monsters. |
| Odd-Eyes Revolution Dragon | Cannot be Normal Summoned/Set. |
| Odd-Eyes Revolution Dragon | Must be Pendulum Summoned (from your hand), or be Special Summoned (from your hand) by Tributing 3 Dragon monsters (1 Fusion, 1 Synchro, and 1 Xyz). |
| Astrograph Sorcerer, the Starfrost Magician | During your Main Phase: You can destroy this card, and if you do, place 1 Pendulum Monster whose Pendulum Scale is 1 from your hand or Deck in your Pendulum Zone, except "Astrograph Sorcerer, the Starfrost Magician", but it cannot activate its Pendulum Effects this turn. |
| Odd-Eyes Pendulum Dragon, Four Heavenly Dragons | During your Main Phase: You can destroy this card, and if you do, add 1 Pendulum Monster with 1500 or less ATK from your Deck to your hand, also for the rest of this turn, you cannot activate monster effects on the field until you Pendulum Summon. |
| Performapal Skullcrobat Joker | You cannot Pendulum Summon monsters, except "Performapal" monsters, "Magician" Pendulum Monsters, and "Odd-Eyes" monsters. |
| Harmonizing Magician | Cannot be Special Summoned from the Extra Deck. |
| Duelist Alliance | You can only activate 1 "Duelist Alliance" per turn. |
| Pendulum Call | You can only activate 1 "Pendulum Call" per turn. |
| Pendulum Call | You cannot activate this card if you activated a "Magician" monster's Pendulum Effect this turn. |
| Odd-Eyes Fusion | You can only activate 1 "Odd-Eyes Fusion" per turn. |
| Supreme King Dragon Darkwurm | Once per turn, if you control no monsters: You can place 1 "Supreme King Gate" Pendulum Monster from your Deck in your Pendulum Zone, also you cannot Pendulum Summon monsters for the rest of this turn, except DARK monsters. |
| Supreme King Z-ARC | Fusion, Synchro, and Xyz Monsters your opponent controls cannot activate their effects. |
| Supreme King Z-ARC | Must be Fusion Summoned. |
| Arc Rebellion Xyz Dragon | After this effect resolves, you cannot declare attacks with other monsters for the rest of this turn. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 35 different cards (56 copies) in this build. **String matching only**: §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 56-card list |
|---|---|---|
| "Odd-Eyes" | Odd-Eyes Arc Pendulum Dragon, Oafdragon Magician, Horoscope Sorcerer, the Stargazer Magician, Performapal Skullcrobat Joker, Spiral Flame Strike, Sky Iris, Odd-Eyes Fusion, Odd-Eyes Vortex Dragon, Odd-Eyes Override Dragon | name-string match — 13 copies across 7 cards: Odd-Eyes Arc Pendulum Dragon, Odd-Eyes Revolution Dragon, Odd-Eyes Pendulum Dragon, Four Heavenly Dragons, Odd-Eyes Fusion, Odd-Eyes Arcray Dragon, Odd-Eyes Vortex Dragon, Odd-Eyes Override Dragon |
| "Magician" | Oafdragon Magician, Horoscope Sorcerer, the Stargazer Magician, Performapal Skullcrobat Joker, Harmonizing Magician, Pendulum Call, Sky Iris, Odd-Eyes Override Dragon | name-string match — 10 copies across 5 cards: Astrograph Sorcerer, the Starfrost Magician, Oafdragon Magician, Horoscope Sorcerer, the Stargazer Magician, Black Fang Magician, Harmonizing Magician |
| "Performapal" | Horoscope Sorcerer, the Stargazer Magician, Performapal Skullcrobat Joker, Sky Iris, Odd-Eyes Override Dragon | name-string match — 3 copies across 1 cards: Performapal Skullcrobat Joker |
| "Xyz Dragon" | Black Fang Magician, Soul of the Supreme King, Raider's Knight | name-string match — Arc Rebellion Xyz Dragon, Dark Rebellion Xyz Dragon, Four Heavenly Dragons; **Black Fang Magician is also always treated as an "Xyz Dragon" card** (Soul of the Supreme King can Summon it) |
| "Pendulum" | Duelist Alliance | name-string match — Odd-Eyes Pendulum Dragon, Four Heavenly Dragons, Odd-Eyes Arc Pendulum Dragon ("Pendulum" Pendulum Monsters) and Pendulum Call ("Pendulum" Spell) |
| "Supreme King Z-ARC" | Supreme King Gate Zero, Soul of the Supreme King, Odd-Eyes Arcray Dragon | live — exact card: Supreme King Z-ARC ×1 |
| "Supreme King Gate Infinity" | Supreme King Gate Zero | **NOT IN THIS BUILD — dead text** (Gate Zero's search clause) |
| "Polymerization" | Supreme King Gate Zero | **NOT IN THIS BUILD — dead text** (Gate Zero's search clause; no "Polymerization" or "Fusion" Spell named that way is searched here) |
| "Fusion" | Supreme King Gate Zero | name-string match — Odd-Eyes Fusion is the only "Fusion" Spell; reachable only through Gate Zero's dead clause |
| "Supreme King Gate" | Supreme King Dragon Darkwurm, Supreme King Dragon Dark Rebellion | name-string match — 1 copies across 1 cards: Supreme King Gate Zero |
| "Pendulum Dragon" | Soul of the Supreme King | name-string match — 6 copies across 2 cards: Odd-Eyes Arc Pendulum Dragon, Odd-Eyes Pendulum Dragon, Four Heavenly Dragons |
| "Synchro Dragon" | Soul of the Supreme King | name-string match — 2 copies across 2 cards: Clear Wing Synchro Dragon, Clear Wing Synchro Dragon, Four Heavenly Dragons |
| "Fusion Dragon" | Soul of the Supreme King | name-string match — 2 copies across 2 cards: Starving Venom Fusion Dragon, Starving Venom Fusion Dragon, Four Heavenly Dragons |
| "Supreme Celestial King Odd-Eyes Arc-Ray Dragon" | Odd-Eyes Arcray Dragon | **self-reference** — the OCG name of Odd-Eyes Arcray Dragon inside its own text (once-per-turn clause) |
| "Supreme King Dragon" | Supreme King Z-ARC, Supreme King Dragon Clear Wing, Supreme King Dragon Dark Rebellion | name-string match — 3 copies across 3 cards: Supreme King Dragon Darkwurm, Supreme King Dragon Clear Wing, Supreme King Dragon Dark Rebellion |
| "Clear Wing" | Starving Venom Wing Dragon | name-string match — 3 copies across 3 cards: Supreme King Dragon Clear Wing, Clear Wing Synchro Dragon, Clear Wing Synchro Dragon, Four Heavenly Dragons |
| "The Phantom Knights" | Raider's Knight, Dark Rebellion Xyz Dragon, Four Heavenly Dragons | **treated-as only** — Raider's Knight and Dark Rebellion Xyz Dragon, Four Heavenly Dragons are always treated as "The Phantom Knights"; no other Phantom Knights card is run. Raider's Knight's live rank-change target is Arc Rebellion Xyz Dragon (Rank 5, "Xyz Dragon") |
| "Raidraptor" | Raider's Knight | **treated-as only** — Raider's Knight itself; no other Raidraptor is run |
| "Speedroid" | Clear Wing Synchro Dragon, Four Heavenly Dragons | **treated-as only** — Clear Wing Synchro Dragon, Four Heavenly Dragons' own classification; no other Speedroid is run |
| "Predaplant" | Starving Venom Fusion Dragon, Four Heavenly Dragons | **treated-as only** — Starving Venom Fusion Dragon, Four Heavenly Dragons' own classification; no other Predaplant is run |

### Fusion Monster summon-legality check (automated)

| Fusion Monster | Materials (verbatim) | Fusion-Summon legality |
|---|---|---|
| Odd-Eyes Arcray Dragon | 4 Dragon monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum) | ✅ Fusion Summon legal (also has an alternate Special Summon method — see §6) |
| Supreme King Z-ARC | 4 Dragon monsters (1 Fusion, 1 Synchro, 1 Xyz, and 1 Pendulum) | ✅ Fusion Summon only (Must be Fusion Summoned) |
| Starving Venom Fusion Dragon | 2 DARK monsters on the field, except Tokens | ✅ Fusion Summon legal (no summon restriction) |
| Odd-Eyes Vortex Dragon | 1 "Odd-Eyes" monster + 1 Pendulum Monster | ✅ Fusion Summon legal (no summon restriction) |
| Starving Venom Wing Dragon | 1 Fusion Monster + 1 "Clear Wing" monster | ✅ Fusion Summon legal (no summon restriction) |
| Starving Venom Fusion Dragon, Four Heavenly Dragons | 2 DARK monsters on the field | ✅ Fusion Summon legal (no summon restriction) |

No Polymerization is in the Main Deck. Fusion Summons come from **Odd-Eyes Fusion**, **Astrograph Sorcerer**'s Quick Effect (field/face-up Extra Deck materials) and **Starving Venom Fusion Dragon, Four Heavenly Dragons**' Quick Effect; Gate Zero Special Summons a Fusion/Synchro (negated).

---

## 11. Strengths

- 17 one-card starters: 94.3% to open one and 0.2% bricks (exact odds, site model).
- Pendulum Monsters return from the face-up Extra Deck, so the deck recovers well over a long game.
- FHD Pendulum Summoned with scales 1/8 is a 4600-ATK attacker with doubled battle damage: one direct hit wins.
- Breakers the hand test doesn't count: Supreme King Dragon Clear Wing (destroys all their face-up monsters), Dark Rebellion FHD, Spiral Flame Strike ×3 (destroy mode), Odd-Eyes Fusion into Vortex.
- Board interaction: Override (negate), Vortex (negate and destroy), Clear Wing Synchro Dragon, Starving Venom Wing Dragon, Horoscope's Pendulum Effect (Spell negate).

## 12. Weaknesses

- Only 8 interaction cards counted (Ghost Ogre ×2, Imperm ×3, Veiler, Dark Ruler No More ×2): 2+ interaction in a 6-card going-second hand 33.1%.
- Dark Ruler No More removes damage for the turn, so it can't be paired with an FHD win.
- Many searches: Ash Blossom on an early search shortens the line; Droll & Lock Bird stops the rest of the turn.
- Lines need two Pendulum Zones intact until the Pendulum Summon; scale removal in response is costly.
- The Extra Monster Zone limits how many Extra Deck Pendulum Summons and Extra Deck Summons fit in one turn without Override.
- 41 cards and a Level 12 (Revolution) that is mostly a discard-search.

## 13. Matchup notes

- Combo: Ghost Ogre ×2, Imperm ×3, Veiler; on board Override, Vortex, Clear Wing Synchro Dragon and Starving Venom Wing.
- Going second into a big board: Supreme King Dragon Clear Wing or Dark Rebellion FHD (keeps damage on), Dark Ruler No More (no damage), then FHD.
- Spell-heavy decks: Horoscope's Pendulum Effect negates a Spell effect; Soul of the Supreme King's GY effect answers a Spell.

---

## 14. Common AI misconceptions — master list

1. FHD's search adds any Pendulum Monster — FALSE: only those with 1500 or less ATK (Horoscope, Harmonizing, Gate Zero here).
2. FHD gains ATK whenever it is on the field — FALSE: only when Pendulum Summoned, and only from the difference of **your** two scales.
3. Dark Ruler No More + FHD's attack wins — FALSE: no damage after Dark Ruler No More resolves.
4. Pendulum Call can be activated after Astrograph's scale effect — FALSE: not after a Magician's Pendulum Effect that turn.
5. Harmonizing Magician can be material with anything — FALSE: only if all other materials are Magician Pendulums.
6. Skullcrobat's search works when it is Special Summoned — FALSE: only when Normal Summoned.
7. Duelist Alliance searches any Odd-Eyes — FALSE: only cards with "Pendulum" in the name (FHD, Arc Pendulum, Pendulum Call), and only with a card in your Pendulum Zone.
8. Several monsters can be Pendulum Summoned from the Extra Deck at once — FALSE without Link arrows: the Extra Monster Zone holds one.
9. Soul of the Supreme King's Z-ARC destroys their cards — FALSE: its effects are negated.
10. This build runs Odd-Eyes Absolute Dragon — FALSE: it is in the .ydk Side Deck; Starving Venom Wing Dragon took its Extra Deck slot.

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Odd-Eyes Arc Pendulum Dragon | 3 | Unlimited | 3 | ✅ | Unlimited |
| Odd-Eyes Revolution Dragon | 2 | Unlimited | 3 | ✅ | Unlimited |
| Astrograph Sorcerer, the Starfrost Magician | 3 | Unlimited | 3 | ✅ | Unlimited |
| Odd-Eyes Pendulum Dragon, Four Heavenly Dragons | 3 | Unlimited | 3 | ✅ | Unlimited |
| Oafdragon Magician | 1 | Unlimited | 3 | ✅ | Unlimited |
| Horoscope Sorcerer, the Stargazer Magician | 3 | Unlimited | 3 | ✅ | Unlimited |
| Performapal Skullcrobat Joker | 3 | Unlimited | 3 | ✅ | Unlimited |
| Black Fang Magician | 1 | Unlimited | 3 | ✅ | Unlimited |
| Harmonizing Magician | 2 | Unlimited | 3 | ✅ | Unlimited |
| Ghost Ogre & Snow Rabbit | 2 | Unlimited | 3 | ✅ | Unlimited |
| Duelist Alliance | 2 | Unlimited | 3 | ✅ | Unlimited |
| Pendulum Call | 2 | Unlimited | 3 | ✅ | Unlimited |
| Spiral Flame Strike | 3 | Unlimited | 3 | ✅ | Unlimited |
| Sky Iris | 1 | Unlimited | 3 | ✅ | Unlimited |
| Infinite Impermanence | 3 | Unlimited | 3 | ✅ | Unlimited |
| Supreme King Gate Zero | 1 | Unlimited | 3 | ✅ | Unlimited |
| Odd-Eyes Fusion | 1 | Unlimited | 3 | ✅ | Unlimited |
| Supreme King Dragon Darkwurm | 1 | Unlimited | 3 | ✅ | Unlimited |
| Dark Ruler No More | 2 | Unlimited | 3 | ✅ | Unlimited |
| Effect Veiler | 1 | Unlimited | 3 | ✅ | Unlimited |
| Soul of the Supreme King | 1 | Unlimited | 3 | ✅ | Unlimited |
| Odd-Eyes Arcray Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Supreme King Z-ARC | 1 | Unlimited | 3 | ✅ | Unlimited |
| Starving Venom Fusion Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Odd-Eyes Vortex Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Supreme King Dragon Clear Wing | 1 | Unlimited | 3 | ✅ | Unlimited |
| Clear Wing Synchro Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Starving Venom Wing Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Arc Rebellion Xyz Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Raider's Knight | 1 | Unlimited | 3 | ✅ | Unlimited |
| Supreme King Dragon Dark Rebellion | 1 | Unlimited | 3 | ✅ | Unlimited |
| Odd-Eyes Override Dragon | 2 | Unlimited | 3 | ✅ | Unlimited |
| Dark Rebellion Xyz Dragon, Four Heavenly Dragons | 1 | Unlimited | 3 | ✅ | Unlimited |
| Clear Wing Synchro Dragon, Four Heavenly Dragons | 1 | Unlimited | 3 | ✅ | Unlimited |
| Starving Venom Fusion Dragon, Four Heavenly Dragons | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | Scale | ATK | DEF |
|---|---|---|---|---|---|---|---|---|
| Odd-Eyes Arc Pendulum Dragon | 14105623 | Pendulum Normal | DARK | Dragon | 7 | 8 | 2700 | 2000 |
| Odd-Eyes Revolution Dragon | 16306932 | Pendulum Effect | LIGHT | Dragon | 12 | 12 | ? | ? |
| Astrograph Sorcerer, the Starfrost Magician | 48171151 | Pendulum Effect | DARK | Spellcaster | 7 | 1 | 2500 | 2000 |
| Odd-Eyes Pendulum Dragon, Four Heavenly Dragons | 75787708 | Pendulum Effect | DARK | Dragon | 7 | 4 | 2500 | 2000 |
| Oafdragon Magician | 14920218 | Pendulum Effect | WIND | Spellcaster | 6 | 2 | 2100 | 1400 |
| Horoscope Sorcerer, the Stargazer Magician | 1186447 | Pendulum Effect | DARK | Spellcaster | 5 | 1 | 1200 | 2400 |
| Performapal Skullcrobat Joker | 40318957 | Pendulum Effect | DARK | Spellcaster | 4 | 8 | 1800 | 100 |
| Black Fang Magician | 75672051 | Pendulum Effect | DARK | Spellcaster | 4 | 8 | 1700 | 800 |
| Harmonizing Magician | 73941492 | Pendulum Tuner Effect | DARK | Spellcaster | 4 | 8 | 0 | 0 |
| Ghost Ogre & Snow Rabbit | 59438930 | Tuner Effect | LIGHT | Psychic | 3 | — | 0 | 1800 |
| Supreme King Gate Zero | 96227613 | Pendulum Effect | DARK | Fiend | 7 | 0 | 0 | 0 |
| Supreme King Dragon Darkwurm | 69610326 | Pendulum Effect | DARK | Dragon | 4 | 5 | 1800 | 1200 |
| Effect Veiler | 97268402 | Tuner Effect | LIGHT | Spellcaster | 1 | — | 0 | 0 |
| Odd-Eyes Arcray Dragon | 6218704 | Fusion Pendulum Effect | LIGHT | Dragon | 12 | 13 | 4000 | 4000 |
| Supreme King Z-ARC | 13331639 | Fusion Pendulum Effect | DARK | Dragon | 12 | 1 | 4000 | 4000 |
| Starving Venom Fusion Dragon | 41209827 | Fusion Effect | DARK | Dragon | 8 | — | 2800 | 2000 |
| Odd-Eyes Vortex Dragon | 53262004 | Fusion Effect | WIND | Dragon | 7 | — | 2500 | 3000 |
| Supreme King Dragon Clear Wing | 70771599 | Synchro Effect | DARK | Dragon | 8 | — | 2500 | 2000 |
| Clear Wing Synchro Dragon | 82044280 | Synchro Effect | WIND | Dragon | 7 | — | 2500 | 2000 |
| Starving Venom Wing Dragon | 5148778 | Fusion Pendulum Effect | DARK | Dragon | 10 | 10 | 3300 | 2500 |
| Arc Rebellion Xyz Dragon | 64276752 | Xyz Effect | DARK | Dragon | Rank 5 | — | 3000 | 2500 |
| Raider's Knight | 28781003 | Xyz Effect | DARK | Warrior | Rank 4 | — | 2000 | 0 |
| Supreme King Dragon Dark Rebellion | 42160203 | Xyz Effect | DARK | Dragon | Rank 4 | — | 2500 | 2000 |
| Odd-Eyes Override Dragon | 58083496 | Link Effect | LIGHT | Dragon | Link-3 | — | 2500 | — |
| Dark Rebellion Xyz Dragon, Four Heavenly Dragons | 90091224 | Xyz Effect | DARK | Dragon | Rank 4 | — | 2500 | 2000 |
| Clear Wing Synchro Dragon, Four Heavenly Dragons | 54603525 | Synchro Effect | WIND | Dragon | 7 | — | 2500 | 2000 |
| Starving Venom Fusion Dragon, Four Heavenly Dragons | 27118421 | Fusion Effect | DARK | Dragon | 8 | — | 2800 | 2000 |

| Spell / Trap | Password | Type |
|---|---|---|
| Duelist Alliance | 37469904 | Normal Spell |
| Pendulum Call | 53208660 | Normal Spell |
| Spiral Flame Strike | 82768499 | Normal Spell |
| Sky Iris | 27813661 | Field Spell |
| Infinite Impermanence | 10045474 | Normal Trap |
| Odd-Eyes Fusion | 48144509 | Normal Spell |
| Dark Ruler No More | 54693926 | Normal Spell |
| Soul of the Supreme King | 92428405 | Normal Trap |

---

## 17. NOT IN THIS BUILD registry

_Text kept verbatim for reference (pulled 2026-12-12). This card is in the .ydk's Side Deck. The owner doesn't use Side Decks, so it is not part of this build. It was in the Extra Deck of the 2026-12-11 chat list._

### In the .ydk Side Deck

#### Odd-Eyes Absolute Dragon — in the .ydk Side Deck (×1), not part of the build
- Password **16691074** · Xyz Effect · WATER · Dragon · Rank 7 · ATK 2800 / DEF 2500 · TCG release 2015-12-03 · TCG F&L: **Unlimited**

> 2 Level 7 monsters
> When any player's monster declares an attack: You can detach 1 material from this card; negate the attack, then you can Special Summon 1 "Odd-Eyes" monster from your hand or GY. If this Xyz Summoned card is sent to the GY: You can Special Summon 1 "Odd-Eyes" monster from your Extra Deck, except "Odd-Eyes Absolute Dragon". You can only use each effect of "Odd-Eyes Absolute Dragon" once per turn.

**Notes:**
- Side Deck only (was in the Extra Deck of the 2026-12-11 list). Rank 7 that negates attacks and Summons Odd-Eyes from the hand/GY or Extra Deck.

---

## 18. AI error log (this deck lineage)

- 2026-12-12: all card data was pulled as raw JSON and written into §6 by script; no summarizing fetch was used. Alternate-artwork passcodes 90091225, 54603526 and 27118422 (the three Four Heavenly Dragons Extra Deck cards) were mapped to their base cards before pulling.

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 1.0 | 2026-12-12 | First guide. Built from the brother's AI_ASSISTED_mk2 .ydk (Starving Venom Wing Dragon in, Odd-Eyes Absolute Dragon to the Side Deck vs the 2026-12-11 chat list). Lines A–D written from the verbatim text; site hand odds and score (7.18) included. |

---

**Version 1.0 · list of 2026-12-11 (AI_ASSISTED_mk2 .ydk) · Main 41 / Extra 15 verified · card data YGOPRODeck API 2026-12-12 · banlist via API (Konami 10/19/2026 list) · use this document as ground truth for this build in all future AI analyses.**
