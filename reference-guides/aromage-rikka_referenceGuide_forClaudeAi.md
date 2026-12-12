# Aromage Rikka (Aroma / Rikka Plants) — AI-Consumable Reference Guide (v1.0)

| Field | Value |
|---|---|
| Version | **1.0** |
| Decklist date | 2026-12-11, from the owner's brother's Dueling Nexus export `AI_ASSISTED_mk2_AROMAGE_RIKKA.ydk` (folder `JOEL DECKs\Updated 12-Dec-2026`). **This list is authoritative over any other source.** It is the same 40/15 list the owner had scored in chat on 2026-12-11 (7.10). |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), pulled as raw JSON on 2026-12-12 for all 34 different cards in the Main and Extra Deck. Every §6 text block was written into this guide by script straight from that JSON, with no retyping. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). |
| Banlist data | The API's `banlist_info` field on 2026-12-12 (TCG status; the list Konami dated 10/19/2026 is the current one as of the last Konami check on 2026-12-03). The guide did **not** re-check each card on Konami's own banlist page. Re-check the live Konami list before events. |
| Lineage | First guide for this deck. The list descends from the brother's 44-card IRL Rikka Aromage list, rebuilt to 40 cards in chat on 2026-12-11 ("mk2"). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels, Pendulum Scales or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **"Higher" means strictly higher.** At the start of the Duel both players have 8000 LP, so Aromage Laurel's hand Summon, Sweet Marjoram's targeting protection, Jasmine's battle protection, Magnolia's destruction protection, Angelica's GY Summon and Aroma Blend's GY materials are all **off** until you gain LP first.
2. **Every "If you gain LP" effect is once per turn** (Dried Winds, Sweet Marjoram, Aromaseraphy Rosemary, Jasmine, Aromalilith Rosemary, Magnolia, Laurel, Aromage Marjoram). One LP gain can set off all of them together; a second gain that turn sets off nothing new.
3. **Aromalilith Rosalina's Summon trigger locks you into Plants** for the rest of the turn ("you cannot Special Summon for the rest of this turn, except Plant monsters"). Rikka Petal and Rikka Princess carry similar Plant locks. All 15 Extra Deck monsters are Plants, so the lock costs this deck nothing.
4. **Lonefire Blossom is a Plant, not an "Aroma" card.** It can Tribute itself to Special Summon Rosalina from the Deck, but it doesn't count for Aroma Gardening, Rosalina, Humid Winds or Magnolia's "Aroma" material.
5. **Rosalina + Aromage Marjoram (1 + 5) is the one-card Sweet Marjoram line.** Rosalina Special Summons Marjoram from the Deck; Laurel (Level 1) would only make Level 2.
6. **Aroma Blend *places* a Winds face-up.** Placing is not adding, Special Summoning or sending from the Deck, so Ash Blossom can't negate it, and the Winds is usable the same turn.
7. **Rikka Princess negates a monster effect from the hand *or the GY*.** Rikka Petal can send it from the Deck to the GY, so Petal alone sets up a negate for the opponent's turn (Line B). The cost needs you to control a "Rikka" monster and Tribute a Plant.
8. **Lightning Storm only works if you control no face-up cards**, and Evenly Matched only from the hand if you control no cards. Play them before Aroma Garden, Gardening or a face-up Winds.
9. **Dark Ruler No More stops all damage to the opponent** for the rest of the turn after it resolves.
10. **Bergamot is not in this build.** The brother's target end board named "Bergamot or Laurel" as its Main Deck monster; in mk2 that slot is Laurel (§8).

---

## 2. Lineage & changes

### v1.0 (2026-12-12)

First guide for this deck, built from the brother's `AI_ASSISTED_mk2_AROMAGE_RIKKA.ydk`. The list matches, card for card, the 40/15 list the owner scored in chat on 2026-12-11.

**Diff vs the brother's 44-card IRL Rikka Aromage list, checked by script:**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Aromage Bergamot | 1 | 0 | CUT → §17 |
| Main | Aromage Rosemary | 2 | 0 | CUT → §17 |
| Main | Aromage Jasmine | 1 | 0 | CUT → §17 |
| Main | Ghost Sister & Spooky Dogwood | 2 | 0 | CUT → §17 |
| Main | Aroma Healing | 1 | 0 | CUT → §17 |
| Main | Nibiru, the Primal Being | 1 | 0 | CUT → §17 |
| Main | Effect Veiler | 1 | 0 | CUT → §17 |
| Main | Droll & Lock Bird | 1 | 0 | CUT → §17 |
| Main | Aroma Garden | 3 | 1 | ↓ |
| Main | Aroma Gardening | 3 | 1 | ↓ |
| Main | Aromaseraphy Angelica | 2 | 1 | ↓ |
| Main | Blessed Winds | 2 | 1 | ↓ |
| Main | Rikka Petal | 2 | 3 | ↑ |
| Main | Ash Blossom & Joyous Spring | 1 | 3 | ↑ |
| Main | Rikka Glamour | 0 | 2 | NEW |
| Main | Infinite Impermanence | 0 | 3 | NEW |
| Main | Dark Ruler No More | 0 | 1 | NEW |
| Main | Lightning Storm | 0 | 1 | NEW |
| Main | Harpie's Feather Duster | 0 | 1 | NEW |
| Main | Evenly Matched | 0 | 1 | NEW |
| Extra | Queen of Thorns | 1 | 0 | CUT → §17 |
| Extra | Aromaseraphy Jasmine | 3 | 2 | ↓ |
| Extra | Aromaseraphy Rosemary | 1 | 2 | ↑ |
| Extra | Sylvan Dancepione | 0 | 1 | NEW |

Unchanged: Rosalina ×3, Laurel ×3, Lonefire ×3, Rikka Princess ×3, Aromage Marjoram ×2, One for One, Aroma Blend ×2, Terraforming, Dried Winds, Humid Winds, Ghost Ogre ×1; Extra: Sweet Marjoram ×2, Strenna ×2, Aromalilith Rosemary, Magnolia, Teardrop, Hyperyton, Periallis, Circle of the Fairies.

**Hand odds (The Vault's exact hypergeometric model, the site's role lists for this deck):** brick rate 1.3%; one-card starter in 5 cards 85.1%; play + interaction in 5 cards 83.7%; interaction in a 6-card going-second hand 90.2%, 2+ interaction 59.5%; board breaker in 6 cards 49.3%. Site score (Dec 2026 model): **7.07 (B)**, Tier 3, would place 15th of 22 — the deck is shown on the site's Brother's Decks page, outside the 21-deck ranking.

---

## 3. Deck overview

**Archetype:** Aroma Plants (Life Point gain) + a Rikka Plant package. The deck gains Life Points and turns each gain into removal and protection: Dried Winds and Sweet Marjoram destroy, Aromaseraphy Rosemary negates, Jasmine searches. Rikka Petal and Rikka Princess add a monster-effect negate that works from the GY. Generic board breakers (Dark Ruler No More, Lightning Storm, Harpie's Feather Duster, Evenly Matched) give it a going-second plan.

**Engines:**
- **Aroma:** Aromalilith Rosalina ×3, Aromage Laurel ×3, Aromaseraphy Angelica ×1, Aromage Marjoram ×2, Aroma Blend ×2, Aroma Garden ×1, Aroma Gardening ×1, Terraforming ×1, Humid Winds ×1, Dried Winds ×1, Blessed Winds ×1 → Extra: Aromaseraphy Sweet Marjoram ×2, Aromaseraphy Rosemary ×2, Aromaseraphy Jasmine ×2, Aromalilith Rosemary ×1, Aromalilith Magnolia ×1.
- **Rikka:** Rikka Petal ×3, Rikka Princess ×3, Rikka Glamour ×2 → Extra: Rikka Queen Strenna ×2, Teardrop the Rikka Queen ×1.
- **Plant extenders & toolbox:** Lonefire Blossom ×3, One for One ×1 → Extra: Periallis, Empress of Blossoms ×1, Sylvan Dancepione ×1, Circle of the Fairies ×1, Sacred Tree Beast, Hyperyton ×1.
- **Generic Main Deck staples:** Ash Blossom & Joyous Spring ×3, Infinite Impermanence ×3, Ghost Ogre & Snow Rabbit ×1, Dark Ruler No More ×1, Lightning Storm ×1, Harpie's Feather Duster ×1, Evenly Matched ×1.

---

## 4. Decklist & count verification

**Main Deck: 40** = 22 Monsters + 11 Spells + 7 Traps ✅  
**Extra Deck: 15** = 6 Synchro + 4 Link + 4 Xyz + 1 Fusion ✅  
_Counts computed by script from `AI_ASSISTED_mk2_AROMAGE_RIKKA.ydk`. One passcode in the file (14558129) is an alternate-artwork printing of Ash Blossom & Joyous Spring (14558127) and is counted as that card._

### Main Deck (40)

**Monsters (22)**

| Qty | Card | Card type | Attr / Type | Lv | Scale | ATK / DEF |
|---|---|---|---|---|---|---|
| 3 | Aromalilith Rosalina | Tuner Effect | DARK / Plant | 1 | — | 0 / 0 |
| 3 | Aromage Laurel | Effect | WIND / Plant | 1 | — | 800 / 0 |
| 1 | Aromaseraphy Angelica | Tuner Effect | LIGHT / Plant | 1 | — | 0 / 0 |
| 3 | Lonefire Blossom | Effect | FIRE / Plant | 3 | — | 500 / 1400 |
| 3 | Rikka Princess | Effect | WATER / Plant | 4 | — | 0 / 0 |
| 3 | Rikka Petal | Effect | WATER / Plant | 1 | — | 0 / 0 |
| 2 | Aromage Marjoram | Effect | DARK / Plant | 5 | — | 2000 / 1600 |
| 3 | Ash Blossom & Joyous Spring | Tuner Effect | FIRE / Zombie | 3 | — | 0 / 1800 |
| 1 | Ghost Ogre & Snow Rabbit | Tuner Effect | LIGHT / Psychic | 3 | — | 0 / 1800 |

**Spells (11)**

| Qty | Card | Type |
|---|---|---|
| 1 | One for One | **Normal Spell** |
| 2 | Aroma Blend | **Normal Spell** |
| 1 | Terraforming | **Normal Spell** |
| 1 | Aroma Garden | **Field Spell** |
| 1 | Aroma Gardening | **Continuous Spell** |
| 2 | Rikka Glamour | **Normal Spell** |
| 1 | Dark Ruler No More | **Normal Spell** |
| 1 | Lightning Storm | **Normal Spell** |
| 1 | Harpie's Feather Duster | **Normal Spell** |

**Traps (7)**

| Qty | Card | Type |
|---|---|---|
| 3 | Infinite Impermanence | **Normal Trap** |
| 1 | Humid Winds | **Continuous Trap** |
| 1 | Dried Winds | **Continuous Trap** |
| 1 | Blessed Winds | **Continuous Trap** |
| 1 | Evenly Matched | **Normal Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 2 | Aromaseraphy Sweet Marjoram | Synchro | LIGHT / Plant | 6 | 2200 / 2000 | 1 Tuner + 1+ non-Tuner monsters |
| 2 | Aromaseraphy Rosemary | Synchro | LIGHT / Plant | 5 | 2000 / 900 | 1 Tuner + 1 or more non-Tuner monsters |
| 2 | Aromaseraphy Jasmine | Link | LIGHT / Plant | Link-2 | 1800 / — | 2 Plant monsters |
| 2 | Rikka Queen Strenna | Xyz | WATER / Plant | Rank 4 | 2000 / 2000 | 2 Level 4 monsters |
| 1 | Aromalilith Rosemary | Link | DARK / Plant | Link-3 | 2200 / — | 2+ Plant monsters |
| 1 | Aromalilith Magnolia | Fusion | DARK / Plant | 8 | 2600 / 1800 | 1 "Aroma" monster + 1 Plant monster |
| 1 | Teardrop the Rikka Queen | Xyz | WATER / Plant | Rank 8 | 2800 / 2800 | 2 Level 8 monsters |
| 1 | Sacred Tree Beast, Hyperyton | Xyz | EARTH / Plant | Rank 9 | 2600 / 1900 | 2 Level 9 monsters |
| 1 | Periallis, Empress of Blossoms | Synchro | LIGHT / Plant | 7 | 1600 / 2400 | 1 Tuner + 1+ non-Tuner monsters |
| 1 | Sylvan Dancepione | Link | WIND / Plant | Link-2 | 1200 / — | 2 Plant monsters |
| 1 | Circle of the Fairies | Synchro | WIND / Plant | 7 | 2200 / 2500 | 1 Tuner + 1+ non-Tuner monsters |

---

## 5. Engine map

**Aroma** — Aromalilith Rosalina ×3, Aromage Laurel ×3, Aromaseraphy Angelica ×1, Aromage Marjoram ×2, Aroma Blend ×2, Aroma Garden ×1, Aroma Gardening ×1, Terraforming ×1, Humid Winds ×1, Dried Winds ×1, Blessed Winds ×1 · Extra: Aromaseraphy Sweet Marjoram ×2, Aromaseraphy Rosemary ×2, Aromaseraphy Jasmine ×2, Aromalilith Rosemary ×1, Aromalilith Magnolia ×1
: LIGHT/DARK/WIND Plants that pay off whenever you gain LP; the three Winds Continuous Traps are the back row.

**Rikka** — Rikka Petal ×3, Rikka Princess ×3, Rikka Glamour ×2 · Extra: Rikka Queen Strenna ×2, Teardrop the Rikka Queen ×1
: WATER Plant searchers and a monster-effect negate from the hand or GY; Rank 4 and Rank 8 Plant Xyz.

**Plant extenders & toolbox** — Lonefire Blossom ×3, One for One ×1 · Extra: Periallis, Empress of Blossoms ×1, Sylvan Dancepione ×1, Circle of the Fairies ×1, Sacred Tree Beast, Hyperyton ×1
: Generic Plant support: Lonefire and One for One pull Level 1 Plants from the Deck; the Extra Deck adds revival, excavation and a Rank 9.

**Generic Main Deck staples** — Ash Blossom & Joyous Spring ×3, Infinite Impermanence ×3, Ghost Ogre & Snow Rabbit ×1, Dark Ruler No More ×1, Lightning Storm ×1, Harpie's Feather Duster ×1, Evenly Matched ×1
: Hand traps and going-second board breakers.

### Engine roles

**Aroma** — The engine runs on one idea: gain LP, then let every "If you gain LP" card fire. LP-gain sources here: Aroma Garden (500, once per turn), Aroma Gardening (1000 when you Normal/Special Summon an Aroma monster), Laurel (500 when sent to the GY), Angelica (discard: an Aroma's ATK), Rosalina (discard, Quick Effect: half an Aroma's ATK), Humid Winds (500 if your LP are lower), Blessed Winds (500), Marjoram (500 when it Summons itself), Aromalilith Rosemary (1000 when it banishes).

- **Aromalilith Rosalina** ×3 — Level 1 DARK Tuner. Summoned: Special Summon a non-Tuner Aroma from the Deck (Plants only after). Quick Effect from the hand: discard it to gain half an Aroma's ATK — an LP gain on the opponent's turn.
- **Aromage Laurel** ×3 — Level 1. Special Summons itself if your LP are higher; on an LP gain it turns a non-Tuner Plant into a Tuner; gains 500 LP when sent to the GY.
- **Aromaseraphy Angelica** ×1 — Level 1 Tuner. Discard it on either turn: gain LP equal to an Aroma in your GY's ATK.
- **Aromage Marjoram** ×2 — Level 5. Rosalina's main Deck target (1 + 5 = Sweet Marjoram). On an LP gain it banishes cards from their GY.
- **Aroma Blend** ×2 — Discard 1: place a Winds face-up from the Deck. From the GY: Fusion Summon a Plant Fusion (Magnolia).
- **Aroma Garden** ×1 / **Terraforming** ×1 — the Field Spell (LP + ATK), and its search.
- **Aroma Gardening** ×1 — 1000 LP whenever you Summon an Aroma; Summons an Aroma from the Deck when attacked while behind.
- **Humid Winds / Dried Winds / Blessed Winds** ×1 each — search an Aroma for 1000 LP / destroy a monster on each LP gain / recycle a Plant for 500 LP or revive an Aroma.
- Extra: **Sweet Marjoram** (Synchro 6: searches a Winds; destroys a card on each LP gain), **Aromaseraphy Rosemary** (Synchro 5: negates a face-up card on each LP gain), **Jasmine** (Link-2: searches a Plant on each LP gain, Tributes for a Deck Summon), **Aromalilith Rosemary** (Link-3: searches an Aroma card; Summons Aromas from the hand on an LP gain; Tribute to banish + 1000 LP), **Magnolia** (Fusion: Plant protection, Winds-count banish, ATK on LP gain).

**Rikka** — Rikka Petal searches or dumps a Rikka monster; Rikka Princess Special Summons itself or negates a monster effect from the hand/GY; Rikka Glamour adds a Rikka and (with a Tribute) a Plant of the same Level. Extra: Strenna (Rank 4) recurs a Plant/Rikka card and, Tributed, brings out a Rank 5+ Plant Xyz; Teardrop (Rank 8) Tributes a monster as a Quick Effect.

**Plant extenders & toolbox** — **Lonefire Blossom** Tributes a face-up Plant (itself) to Special Summon any Plant from the Deck. **One for One** sends a monster from hand to Special Summon a Level 1 (Rosalina, Laurel, Angelica, Petal). Extra: Periallis (revive a Level 5+ Plant), Sylvan Dancepione (excavate up to 3 and Summon 2 Plants), Circle of the Fairies (extra Plant Normal Summon), Hyperyton (Rank 9 negate).

**Generic Main Deck staples** — Ash ×3, Infinite Impermanence ×3, Ghost Ogre ×1 interrupt their turn. Dark Ruler No More, Lightning Storm, Harpie's Feather Duster and Evenly Matched break a board going second.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source by script; "Notes" are analysis derived from that text. Pulled 2026-12-12._

### 6.1 Aroma

#### Aromalilith Rosalina — ×3

- Password **24689197** · Tuner Effect · DARK · Plant · Level 1 · ATK 0 / DEF 0 · TCG release 2024-02-08 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2024-02-08) — high fabrication risk, re-verify each session

> (Quick Effect): You can discard this card, then target 1 "Aroma" monster you control; gain LP equal to half its ATK. If this card is Normal or Special Summoned: You can Special Summon 1 non-Tuner "Aroma" monster from your Deck, also you cannot Special Summon for the rest of this turn, except Plant monsters. You can only use each effect of "Aromalilith Rosalina" once per turn.

**Notes:**
- DARK Plant **Tuner** Level 1, 0/0. Normal or Special Summoned: Special Summon a **non-Tuner** "Aroma" monster from the Deck (Laurel or Marjoram here), then you can only Special Summon Plants for the rest of the turn.
- Quick Effect: discard it, target an Aroma you control, gain LP equal to half that monster's ATK. Each effect once per turn.
- Ash Blossom can negate the Deck Summon ("Special Summon from the Deck").

#### Aromage Laurel — ×3

- Password **14169843** · Effect · WIND · Plant · Level 1 · ATK 800 / DEF 0 · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> If your LP are higher than your opponent's: You can Special Summon this card from your hand. If you gain LP: Target 1 non-Tuner Plant monster on the field; it is treated as a Tuner this turn. If this card is sent to the GY: You can gain 500 LP. You can only use each effect of "Aromage Laurel" once per turn.

**Notes:**
- WIND Plant Level 1, 800/0, non-Tuner. Special Summons itself from the hand only while your LP are **higher**.
- If you gain LP: target a non-Tuner Plant on the field; it becomes a Tuner this turn — lets two non-Tuners Synchro Summon.
- Sent to the GY (by any means, including One for One's cost or as Synchro material): gain 500 LP — itself an LP gain that fires the deck's payoffs.

#### Aromaseraphy Angelica — ×1

- Password **16759958** · Tuner Effect · LIGHT · Plant · Level 1 · ATK 0 / DEF 0 · TCG release 2016-11-03 · TCG F&L: **Unlimited**

> During either player's turn: You can discard this card, then target 1 "Aroma" monster in your Graveyard; gain LP equal to that target's ATK. While your LP is higher than your opponent's, you control an "Aroma" monster, and this card is in your Graveyard: You can Special Summon this card, but banish it when it leaves the field. You can only use each effect of "Aromaseraphy Angelica" once per turn.

**Notes:**
- LIGHT Plant **Tuner** Level 1, 0/0. Discard it on either player's turn, target an Aroma in your GY: gain LP equal to its ATK — the deck's main LP gain on the opponent's turn.
- GY: Special Summons itself while your LP are higher and you control an Aroma (banished when it leaves the field).

#### Aromage Marjoram — ×2

- Password **40663548** · Effect · DARK · Plant · Level 5 · ATK 2000 / DEF 1600 · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> While your LP are higher than your opponent's, you take no battle damage from attacks involving your Plant monsters. You can only use each of the following effects of "Aromage Marjoram" once per turn.
> ● When a Plant monster you control is destroyed by battle: You can Special Summon this card from your hand, then gain 500 LP.
> ● If you gain LP: Target cards in your opponent's GY, up to the number of "Aroma" monsters you control; banish them.

**Notes:**
- DARK Plant Level 5, 2000/1600, non-Tuner "Aroma". Rosalina's Deck target for Sweet Marjoram (1 + 5 = 6).
- While your LP are higher you take no battle damage from your Plants' battles. Summons itself from the hand when your Plant is destroyed by battle (+500 LP). On an LP gain: banish cards from their GY, up to the number of Aroma monsters you control.

#### Aroma Blend — ×2

- Password **25861589** · **Normal Spell** · TCG release 2024-02-08 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2024-02-08) — high fabrication risk, re-verify each session

> Discard 1 card; place 1 "Humid Winds", "Dried Winds", or "Blessed Winds" from your hand or Deck, face-up in your Spell & Trap Zone. You can banish this card from your GY; Fusion Summon 1 Plant Fusion Monster from your Extra Deck, by banishing its materials from your hand or field. If your LP are higher than your opponent's, you can also banish Plant monsters from your GY as material. You can only use each effect of "Aroma Blend" once per turn.

**Notes:**
- Normal Spell. Discard 1 card: **place** Humid, Dried or Blessed Winds face-up from the hand or Deck — not affected by Ash Blossom, and the Winds can be used this turn.
- GY: banish it to Fusion Summon a Plant Fusion (Magnolia: 1 Aroma + 1 Plant) by banishing materials from hand or field, or Plants from the GY while your LP are higher.

#### Aroma Garden — ×1

- Password **5050644** · **Field Spell** · TCG release 2015-08-06 · TCG F&L: **Unlimited**

> Once per turn, if you control an "Aroma" monster: You can gain 500 LP, also all monsters you control gain 500 ATK and DEF until the end of your opponent's next turn (even if this card leaves the field). If a face-up "Aroma" monster you control is destroyed by battle or card effect and sent to the Graveyard: Gain 1000 LP.

**Notes:**
- Field Spell. Once per turn, if you control an Aroma: gain 500 LP and your monsters gain 500 ATK/DEF until the end of the opponent's next turn.
- Gain 1000 LP when a face-up Aroma you control is destroyed and sent to the GY.

#### Aroma Gardening — ×1

- Password **29189613** · **Continuous Spell** · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> If you Normal or Special Summon an "Aroma" monster(s) (except during the Damage Step): You can gain 1000 LP. When an opponent's monster declares an attack, while your LP are lower than your opponent's: You can Special Summon 1 "Aroma" monster from your Deck. You can only use each effect of "Aroma Gardening" once per turn.

**Notes:**
- Continuous Spell. Gain 1000 LP when you Normal or Special Summon an Aroma (once per turn) — on your turn this fires Sweet Marjoram, Dried Winds and the rest.
- When their monster attacks while your LP are **lower**: Special Summon an Aroma from the Deck.

#### Terraforming — ×1

- Password **73628505** · **Normal Spell** · TCG release 2005-03-19 · TCG F&L: **Limited**

> Add 1 Field Spell from your Deck to your hand.

**Notes:**
- Normal Spell, **TCG Limited**. Adds Aroma Garden (the only Field Spell).

#### Humid Winds — ×1

- Password **92266279** · **Continuous Trap** · TCG release 2015-08-06 · TCG F&L: **Unlimited**

> You can pay 1000 LP; add 1 "Aroma" monster from your Deck to your hand. If your LP is lower than your opponent's: You can gain 500 LP. You can only use each effect of "Humid Winds" once per turn.

**Notes:**
- Continuous Trap. Pay 1000 LP: add an Aroma monster from the Deck. If your LP are lower: gain 500 LP. Each effect once per turn.

#### Dried Winds — ×1

- Password **28265983** · **Continuous Trap** · TCG release 2015-08-06 · TCG F&L: **Unlimited**

> If you gain LP: Target 1 face-up monster your opponent controls; destroy it. If you control an "Aroma" monster and your LP is at least 3000 higher than your opponent's: You can pay LP equal to the difference; destroy face-up monsters your opponent controls whose combined ATK is less than or equal to the LP you paid to activate this effect. You can only use each effect of "Dried Winds" once per turn.

**Notes:**
- Continuous Trap. **If you gain LP:** target a face-up monster they control and destroy it (once per turn).
- If you control an Aroma and lead by 3000+ LP: pay the difference to destroy face-up monsters whose combined ATK is ≤ the LP paid.

#### Blessed Winds — ×1

- Password **15177750** · **Continuous Trap** · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> You can activate 1 of the following effects.
> ● Send 1 Plant monster from your hand or face-up field to the GY; gain 500 LP.
> ● Target 1 Plant monster in your GY; shuffle it into the Deck, then gain 500 LP.
> ● Pay 1000 LP; Special Summon 1 "Aroma" monster from your GY.
> You can only use this effect of "Blessed Winds" once per turn.

**Notes:**
- Continuous Trap; one of its three effects per turn: send a Plant from hand/face-up field → 500 LP; shuffle a Plant from the GY into the Deck → 500 LP; or pay 1000 LP → Special Summon an Aroma from the GY.
- Its 500 LP gains work on either turn once the card is face-up, so it is a ready LP trigger for the opponent's turn.

#### Aromaseraphy Sweet Marjoram — ×2

- Password **79656239** · Synchro Effect · LIGHT · Plant · Level 6 · ATK 2200 / DEF 2000 · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> While your LP are higher than your opponent's, your opponent cannot target Plant monsters you control with card effects. You can only use each of the following effects of "Aromaseraphy Sweet Marjoram" once per turn.
> ● If this card is Synchro Summoned: You can add 1 "Humid Winds", "Dried Winds", or "Blessed Winds" from your Deck to your hand.
> ● If you gain LP: Target 1 card your opponent controls; destroy it.

**Notes:**
- LIGHT Plant Synchro Level 6, 2200/2000 (1 Tuner + 1+ non-Tuners). While your LP are higher, they can't target your Plants with card effects.
- Synchro Summoned: add a Winds from the Deck. **If you gain LP:** target a card they control and destroy it. Each effect once per turn.
- One-card route: Rosalina (1) + Marjoram (5).

#### Aromaseraphy Rosemary — ×2

- Password **38148100** · Synchro Effect · LIGHT · Plant · Level 5 · ATK 2000 / DEF 900 · TCG release 2016-11-03 · TCG F&L: **Unlimited**

> 1 Tuner + 1 or more non-Tuner monsters
> While your LP is higher than your opponent's, all Plant-Type monsters you control gain 500 ATK and DEF. Once per turn, if you gain LP: Target 1 face-up card your opponent controls; that face-up card has its effects negated until the end of this turn.

**Notes:**
- LIGHT Plant Synchro Level 5, 2000/900. While your LP are higher, your Plants gain 500 ATK/DEF. Once per turn on an LP gain: target a face-up card they control; negate its effects until end of turn.
- Level 5 routes: Rosalina or Angelica (1) + Rikka Princess (4).

#### Aromaseraphy Jasmine — ×2

- Password **21200905** · Link Effect · LIGHT · Plant · Link-2 · ATK 1800 · Arrows: Bottom-Left, Bottom-Right · TCG release 2019-04-03 · TCG F&L: **Unlimited**

> 2 Plant monsters
> If your LP are higher than your opponent's, this card and any Plant monsters it points to cannot be destroyed by battle. You can Tribute 1 monster this card points to; Special Summon 1 Plant monster from your Deck in Defense Position. You can only use this effect of "Aromaseraphy Jasmine" once per turn. Once per turn, if you gain LP: Add 1 Plant monster from your Deck to your hand.

**Notes:**
- LIGHT Plant Link-2, 1800, arrows Bottom-Left / Bottom-Right (2 Plants). While your LP are higher, it and the Plants it points to can't be destroyed by battle.
- Tribute a monster it points to: Special Summon a Plant from the Deck in Defense Position (once per turn). Once per turn on an LP gain: add a Plant from the Deck.

#### Aromalilith Rosemary — ×1

- Password **30989084** · Link Effect · DARK · Plant · Link-3 · ATK 2200 · Arrows: Bottom-Left, Bottom, Bottom-Right · TCG release 2024-02-08 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2024-02-08) — high fabrication risk, re-verify each session

> 2+ Plant monsters
> If this card is Special Summoned: You can add 1 "Aroma" card from your Deck to your hand. If you gain LP, even during the Damage Step: You can Special Summon up to 3 "Aroma" monsters from your hand to your zones this card points to. You can Tribute 1 monster this card points to, then target 1 card on the field; banish it, and if you do, gain 1000 LP. You can only use each effect of "Aromalilith Rosemary" once per turn.

**Notes:**
- DARK Plant Link-3, 2200, arrows Bottom-Left / Bottom / Bottom-Right (2+ Plants). Special Summoned: add an "Aroma" **card** (monster, Spell or Trap) from the Deck.
- On an LP gain (even in the Damage Step): Special Summon up to 3 Aroma monsters from the hand to zones it points to. Tribute a monster it points to, target a card on the field: banish it and gain 1000 LP. Each once per turn.

#### Aromalilith Magnolia — ×1

- Password **73167098** · Fusion Effect · DARK · Plant · Level 8 · ATK 2600 / DEF 1800 · TCG release 2024-02-08 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2024-02-08) — high fabrication risk, re-verify each session

> 1 "Aroma" monster + 1 Plant monster
> While your LP are higher than your opponent's, Plant monsters you control cannot be destroyed by your opponent's card effects. Once per turn: You can pay 2000 LP; banish cards on the field equal to the number of "Humid Winds", "Dried Winds", and "Blessed Winds" you control. Once per turn, if you gain LP, even during the Damage Step: You can make all Plant monsters you currently control gain ATK equal to the LP gained, until the end of this turn.

**Notes:**
- DARK Plant Fusion Level 8, 2600/1800 (1 "Aroma" monster + 1 Plant). Reached with Aroma Blend's GY effect (no Polymerization in the deck).
- While your LP are higher, their card effects can't destroy your Plants. Pay 2000 LP: banish cards on the field equal to the Winds you control. On an LP gain: your Plants gain ATK equal to the LP gained.

### 6.2 Rikka

#### Rikka Petal — ×3

- Password **71734607** · Effect · WATER · Plant · Level 1 · ATK 0 / DEF 0 · TCG release 2020-04-03 · TCG F&L: **Unlimited**

> During your Main Phase: You can take 1 "Rikka" monster from your Deck, except "Rikka Petal", and either add it to your hand or send it to the GY, also you cannot Special Summon for the rest of this turn, except Plant monsters. During your opponent's End Phase, while this card is in your GY, if you control no monsters or all monsters you control are Plant monsters: You can Special Summon this card. You can only use each effect of "Rikka Petal" once per turn.

**Notes:**
- WATER Plant Level 1, 0/0. Main Phase: take a Rikka monster (Rikka Princess) from the Deck and add it **or send it to the GY**; Plants-only Special Summons after.
- GY: Special Summons itself during the opponent's End Phase if you control no monsters or only Plants. Level 1, so One for One can Special Summon it from the Deck.

#### Rikka Princess — ×3

- Password **132308** · Effect · WATER · Plant · Level 4 · ATK 0 / DEF 0 · TCG release 2022-08-04 · TCG F&L: **Unlimited**

> During your Main Phase: You can Special Summon this card from your hand, but while it is face-up in the Monster Zone, you cannot Special Summon monsters, except Plant monsters. When your opponent activates a monster effect, while you control a "Rikka" monster (Quick Effect): You can shuffle this card from your hand or GY into the Deck and Tribute 1 Plant monster; negate that effect. You can only use each effect of "Rikka Princess" once per turn.

**Notes:**
- WATER Plant Level 4, 0/0. Main Phase: Special Summon itself from the hand; while it is face-up you can only Special Summon Plants.
- Quick Effect, when the opponent activates a **monster effect** while you control a "Rikka" monster: shuffle it from the **hand or GY** into the Deck and Tribute 1 Plant; negate that effect.

#### Rikka Glamour — ×2

- Password **69164989** · **Normal Spell** · TCG release 2020-04-03 · TCG F&L: **Unlimited**

> When you activate this card, you can also Tribute 1 Plant monster; add 1 "Rikka" monster from your Deck to your hand, then, if you Tributed a monster when you activated this card, add 1 Plant monster, with the same original Level as that "Rikka" monster but a different name, from your Deck to your hand. You can only activate 1 "Rikka Glamour" per turn.

**Notes:**
- Normal Spell, 1 per turn. Adds a Rikka monster; if you Tributed a Plant on activation, also adds a Plant with the same original Level but a different name.
- Rikka Princess (Level 4) has no other Level 4 Plant in the Deck to pair with, so the Tribute version is Rikka Petal (Level 1) + Rosalina, Laurel or Angelica.

#### Rikka Queen Strenna — ×2

- Password **3828844** · Xyz Effect · WATER · Plant · Rank 4 · ATK 2000 / DEF 2000 · TCG release 2020-08-06 · TCG F&L: **Unlimited**

> 2 Level 4 monsters
> You can detach 1 material from this card, then target 1 Plant monster or "Rikka" card in your GY; add it to your hand. If this card with Xyz Material is Tributed: You can Special Summon 1 Rank 5 or higher Plant Xyz Monster from your Extra Deck or GY, then you can attach this card to it as material. You can only use each effect of "Rikka Queen Strenna" once per turn.

**Notes:**
- WATER Plant Xyz Rank 4, 2000/2000 (2 Level 4 monsters). Detach 1: return a Plant or Rikka card from the GY to the hand.
- Tributed while it has material: Special Summon a Rank 5+ Plant Xyz (Teardrop or Hyperyton) from the Extra Deck or GY, then you can attach Strenna to it. Rank 4 needs two Level 4s — in this Main Deck only Rikka Princess is Level 4.

#### Teardrop the Rikka Queen — ×1

- Password **33779875** · Xyz Effect · WATER · Plant · Rank 8 · ATK 2800 / DEF 2800 · TCG release 2020-04-03 · TCG F&L: **Unlimited**

> 2 Level 8 monsters
> You can detach 1 material from this card, then target 1 monster on the field; Tribute it. This is a Quick Effect if this card has a Plant monster as material. You can only use this effect of "Teardrop the Rikka Queen" once per turn. Each time a monster(s) is Tributed: This card gains 200 ATK for each, until the end of this turn.

**Notes:**
- WATER Plant Xyz Rank 8, 2800/2800 (2 Level 8 monsters). Detach 1: Tribute a monster on the field — a **Quick Effect** if it has a Plant as material. +200 ATK per monster Tributed.
- Main Deck has no Level 8s; it comes from Strenna's Tribute effect.

### 6.3 Plant extenders & toolbox

#### Lonefire Blossom — ×3

- Password **48686504** · Effect · FIRE · Plant · Level 3 · ATK 500 / DEF 1400 · TCG release 2008-01-26 · TCG F&L: **Unlimited**

> Once per turn: You can Tribute 1 face-up Plant monster; Special Summon 1 Plant monster from your Deck.

**Notes:**
- FIRE Plant Level 3, 500/1400 — a Plant, **not an Aroma**. Once per turn: Tribute a face-up Plant (it can Tribute itself) to Special Summon any Plant from the Deck.
- Its best target is Rosalina, which then Summons Marjoram: Lonefire alone becomes Sweet Marjoram (Line A). Ash can negate it.

#### One for One — ×1

- Password **2295440** · **Normal Spell** · TCG release 2009-05-02 · TCG F&L: **Limited**

> Send 1 monster from your hand to the GY; Special Summon 1 Level 1 monster from your hand or Deck.

**Notes:**
- Normal Spell, **TCG Limited**. Send a monster from the hand (cost) → Special Summon a Level 1 from the hand or Deck: Rosalina, Laurel, Angelica or Rikka Petal.
- Sending Laurel as the cost gains 500 LP.

#### Periallis, Empress of Blossoms — ×1

- Password **72924435** · Synchro Effect · LIGHT · Plant · Level 7 · ATK 1600 / DEF 2400 · TCG release 2020-11-05 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> Gains 400 ATK for each Plant monster you control, except this card. During your Main Phase: You can Special Summon 1 Level 5 or higher Plant monster from your hand or GY in Defense Position, except "Periallis, Empress of Blossoms". You can only use this effect of "Periallis, Empress of Blossoms" once per turn.

**Notes:**
- LIGHT Plant Synchro Level 7, 1600/2400. +400 ATK per other Plant you control. Main Phase: Special Summon a Level 5+ Plant from hand or GY in Defense Position — Aromage Marjoram, or a properly Synchro Summoned Sweet Marjoram or Aromaseraphy Rosemary from the GY.

#### Sylvan Dancepione — ×1

- Password **21903613** · Link Effect · WIND · Plant · Link-2 · ATK 1200 · Arrows: Bottom-Left, Bottom-Right · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> 2 Plant monsters
> If this card is Link Summoned: You can choose a number from 1 to 3 and excavate that many cards from the top of your Deck, and if you do, you can Special Summon up to 2 excavated Plant monsters, but they cannot be used as Link Material, also send the remaining cards to the GY. You can target 1 Plant monster in your GY that has a Level; the Levels of monsters this card points to become that monster's Level, until the end of this turn. You can only use each effect of "Sylvan Dancepione" once per turn.

**Notes:**
- WIND Plant Link-2, 1200 (2 Plants). Link Summoned: excavate 1–3 cards, Special Summon up to 2 excavated Plants (they can't be Link Material), send the rest to the GY.
- Can set the Levels of the monsters it points to equal to a Plant in your GY.

#### Circle of the Fairies — ×1

- Password **12954226** · Synchro Effect · WIND · Plant · Level 7 · ATK 2200 / DEF 2500 · TCG release 2023-02-09 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> During your Main Phase, you can Normal Summon 1 Insect or Plant monster in addition to your Normal Summon/Set. (You can only gain this effect once per turn.) When a monster is destroyed by battle involving your Insect or Plant monster, and sent to the GY: You can target 1 of those destroyed monsters; inflict damage to your opponent equal to half its ATK, then gain LP equal to the damage inflicted to your opponent. You can only use this effect of "Circle of the Fairies" once per turn.

**Notes:**
- WIND Plant Synchro Level 7, 2200/2500. Gives 1 extra Normal Summon of an Insect or Plant. When a monster is destroyed by battle with your Plant: burn half its ATK and gain the same LP (once per turn).

#### Sacred Tree Beast, Hyperyton — ×1

- Password **9349094** · Xyz Effect · EARTH · Plant · Rank 9 · ATK 2600 / DEF 1900 · TCG release 2021-02-04 · TCG F&L: **Unlimited**

> 2 Level 9 monsters
> During your turn, when you activate a card or effect (Quick Effect): You can target 1 card of the same type (Monster, Spell, or Trap) in your GY; attach it to this card as material. During your opponent's turn, when a card or effect is activated (Quick Effect): You can detach 1 material of the same type (Monster, Spell, or Trap) from this card, and if you do, negate the activation, and if you do that, destroy that card. You can only use each effect of "Sacred Tree Beast, Hyperyton" once per turn.

**Notes:**
- EARTH Plant Xyz Rank 9, 2600/1900 (2 Level 9 monsters). Your turn: attach a card of the same type from your GY when you activate a card. Their turn: detach a material of the same type to negate an activation and destroy it.
- Reached through Strenna's Tribute effect (Rank 5 or higher Plant Xyz).

### 6.4 Generic Main Deck staples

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
- Negates a face-up opponent monster's effects until end of turn. Hand activation only if you control **no cards**.
- Column lock applies only if it was **Set before activation AND is still on the field when it resolves**. No ATK/DEF clause, no banish clause (both are common fabrications).

#### Ghost Ogre & Snow Rabbit — ×1

- Password **59438930** · Tuner Effect · LIGHT · Psychic · Level 3 · ATK 0 / DEF 1800 · TCG release 2015-05-14 · TCG F&L: **Unlimited**

> When a monster on the field activates its effect, or when a Spell/Trap that is already face-up on the field activates its effect (Quick Effect): You can send this card from your hand or field to the GY; destroy that card on the field. You can only use this effect of "Ghost Ogre & Snow Rabbit" once per turn.

**Notes:**
- LIGHT Psychic Tuner Level 3. Quick Effect from hand or field: destroy a monster that activates its effect on the field, or a Spell/Trap already face-up that activates its effect. Once per turn.
- It destroys rather than negates. Not a Plant, so Rosalina's lock stops it being Special Summoned — irrelevant, since it is used from the hand.

#### Dark Ruler No More — ×1

- Password **54693926** · **Normal Spell** · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> Negate the effects of face-up monsters your opponent currently controls, until the end of this turn, also for the rest of this turn after this card resolves, your opponent takes no damage. Neither player can activate monster effects in response to this card's activation.

**Notes:**
- Normal Spell. Negates their face-up monsters' effects until end of turn; neither player can respond with monster effects. **After it resolves, the opponent takes no damage this turn.**

#### Lightning Storm — ×1

- Password **14532163** · **Normal Spell** · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If you control no face-up cards: Activate 1 of these effects;
> ● Destroy all Attack Position monsters your opponent controls.
> ● Destroy all Spells and Traps your opponent controls.
> You can only activate 1 "Lightning Storm" per turn.

**Notes:**
- Normal Spell, 1 per turn. Only **if you control no face-up cards**: destroy all their Attack Position monsters, or all their Spells/Traps.

#### Harpie's Feather Duster — ×1

- Password **18144507** · **Normal Spell** · TCG release 2003-04-15 · TCG F&L: **Limited**

> Destroy all Spell and Trap Cards your opponent controls.

**Notes:**
- Normal Spell, **TCG Limited**. Destroys all Spells/Traps they control.

#### Evenly Matched — ×1

- Password **15693423** · **Normal Trap** · TCG release 2017-10-19 · TCG F&L: **Unlimited**

> At the end of the Battle Phase, if your opponent controls more cards than you do: You can make your opponent banish cards from their field face-down so they control the same number of cards as you do. If you control no cards, you can activate this card from your hand.

**Notes:**
- Normal Trap. At the end of the Battle Phase, if they control more cards than you: they banish face-down from their field until they control as many as you. From the hand only if you control no cards.

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Rosalina + Marjoram = Sweet Marjoram.** Rosalina (Tuner 1) Special Summons Marjoram (5) from the Deck; together they are Level 6. Lonefire Blossom Tributing itself for Rosalina makes this a one-card line.
- **One LP gain, many triggers.** Every "If you gain LP" effect on the field and in the hand triggers off the same gain and can go on the same chain: Dried Winds (destroy a monster), Sweet Marjoram (destroy a card), Aromaseraphy Rosemary (negate a face-up card), Jasmine (search a Plant), Marjoram (banish from their GY), Magnolia (ATK), Aromalilith Rosemary (Summon Aromas from the hand), Laurel (make a Tuner). Each works once per turn.
- **LP gains on the opponent's turn:** Angelica (discard from hand), Rosalina (discard from hand, needs an Aroma you control), face-up Blessed Winds (500), face-up Humid Winds (500 while behind), Aroma Garden (500, needs an Aroma). These are what make the Winds and Sweet Marjoram interrupt.
- **Laurel's own 500 LP** happens whenever it is sent to the GY — as One for One's cost, as Synchro material, or with Blessed Winds — and counts as an LP gain for every other payoff.
- **The LP lead switches protections on:** Sweet Marjoram (untargetable Plants), Jasmine (battle protection), Magnolia (destruction protection), Laurel's hand Summon, Angelica's GY Summon, Aroma Blend's GY materials, Marjoram's no battle damage. Gain LP early in the turn before relying on any of them.
- **Rikka Petal → Rikka Princess in the GY** is a ready negate for their turn: Princess shuffles itself from the GY and Tributes a Plant (Petal itself), while Petal is the "Rikka" monster you control. Petal can come back on their End Phase.
- **Aroma Blend places a Winds** face-up from the Deck, so Dried Winds can be live the turn you go first, and Magnolia's banish counts Winds you control. Blend's discard can pitch Angelica or Rosalina — they are better kept for their hand effects.
- **Aromalilith Rosemary** (2+ Plants) searches any "Aroma" card when it is Special Summoned: Aroma Garden, Aroma Gardening, Aroma Blend or an Aroma monster. The Winds are not "Aroma" cards (their names don't contain "Aroma"); Aroma Blend or Sweet Marjoram finds those.
- **Strenna → Teardrop / Hyperyton:** Strenna Tributed with material (Teardrop can Tribute it, or Rikka Princess's cost can) Summons a Rank 5+ Plant Xyz. Only one Level 4 (Rikka Princess) is in the Main Deck, so Strenna is rare here.
- **Lightning Storm, Evenly Matched (from hand)** need an empty or face-down board; Dark Ruler No More removes damage for the turn. Order going second: breaker first, then Aroma Garden/Gardening and the LP chain.

---

## 8. Game plans & sample lines

### Game plan

**One-line pitch:** Make Sweet Marjoram with a Winds behind it, keep an LP gain in hand for their turn, and let each gain destroy a card. Rikka Princess in the GY negates a monster effect on top.

**The brother's target end board (stated by the owner, for the 44-card list):** Bergamot or Laurel (Main Deck monster), Sweet Marjoram, Jasmine, Magnolia, Aroma Garden & Aroma Gardening, Dried Winds and Blessed Winds. In mk2 there is no Bergamot, so Laurel fills that slot; Garden and Gardening are 1 copy each (Terraforming finds Garden, Aromalilith Rosemary can add either).

**Going first:** Line A for Sweet Marjoram + a Winds, Line B for a Princess negate in the GY, Aroma Blend to put Dried Winds face-up. Hold Angelica, Rosalina or a face-up Blessed Winds as the LP gain for their turn.

**Going second:** 4 board breakers (Dark Ruler No More, Lightning Storm, Harpie's Feather Duster, Evenly Matched) plus Ash ×3, Impermanence ×3 and Ghost Ogre. Use Lightning Storm before you put any face-up card down. Then build the LP engine: Aroma Gardening face-up, then each Aroma you Summon gains 1000 LP and Sweet Marjoram destroys a card.

**Best opening cards:**

- **Lonefire Blossom** ×3 — one card to Sweet Marjoram (Line A).
- **Aromalilith Rosalina** ×3 — Normal Summon for the same line.
- **Rikka Petal** ×3 — Princess in the GY for a negate (Line B).
- **Aroma Blend** ×2 — Dried Winds face-up from the Deck.
- **Rikka Glamour** ×2 — finds Petal, plus a Level 1 Plant with a Tribute.

**What stops the plan:**

- **Ash Blossom** on Lonefire, Rosalina, Rikka Petal, Sweet Marjoram's search or Humid Winds. Aroma Blend's placement is untouchable.
- **Spell/Trap removal** (Harpie's, Lightning Storm) on the Winds and Garden — the LP payoffs live in the back row.
- **No LP lead:** at 8000–8000 the LP-higher protections are off. The deck needs one gain before they matter.

_Lines checked on 2026-12-12 against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested; practise them before relying on them._

### Line A — Lonefire Blossom into Sweet Marjoram (one card)

**What this combo is about:** Lonefire Tributes itself for Rosalina, Rosalina brings Marjoram, and the two Synchro Summon Sweet Marjoram, which adds a Winds.

**Starting hand:** Lonefire Blossom · **Normal Summon:** Lonefire Blossom

1. **Normal Summon Lonefire Blossom.**
2. Lonefire's effect: Tribute Lonefire itself (a face-up Plant); **Special Summon Aromalilith Rosalina** from the Deck.
3. Rosalina was Special Summoned: **Special Summon Aromage Marjoram** (non-Tuner Aroma) from the Deck. For the rest of the turn you can only Special Summon Plants.
4. **Synchro Summon Aromaseraphy Sweet Marjoram** (Level 6) with Rosalina (Tuner, Level 1) + Marjoram (Level 5).
5. Sweet Marjoram was Synchro Summoned: **add Dried Winds** (or Blessed Winds) from the Deck. Set it.

**End board:** Sweet Marjoram (2200) with a Winds Set. Any LP gain from now on lets Sweet Marjoram destroy a card they control.

**Key rules:**

- With Rosalina in hand instead, Normal Summon it and start at step 3.
- Ash Blossom can negate step 2 or step 3. Ash on step 3 leaves Rosalina alone on the field.
- Step 3's Plant lock is no cost here: every Extra Deck monster in this list is a Plant.
- A Set Continuous Trap can't be activated until the next turn. To have a Winds face-up this turn, use Aroma Blend instead (Line C).

### Line B — Rikka Petal: a negate waiting in the GY

**What this combo is about:** Rikka Petal sends Rikka Princess to the GY. On their turn, Princess negates a monster effect from the GY by Tributing Petal.

**Starting hand:** Rikka Petal · **Normal Summon:** Rikka Petal (or Special Summon it from the Deck with One for One)

1. **Normal Summon Rikka Petal.**
2. Petal's effect (Main Phase): take **Rikka Princess** from the Deck and **send it to the GY**. Plants-only Special Summons for the rest of the turn.
3. Opponent's turn, when they activate a monster effect: Rikka Princess's Quick Effect from the GY — shuffle it into the Deck and **Tribute Rikka Petal** (a Plant). **Negate that effect.** You control a "Rikka" monster (Petal) when you activate it.
4. Their End Phase: Petal is in the GY and you control no monsters (or only Plants), so **Petal Special Summons itself**.

**End board:** Petal on the field, Princess in the GY ready for one negate.

**Key rules:**

- Lines A and B together need two summons. One for One (send a monster from hand, Special Summon Petal from the Deck) covers the second one — sending Laurel as its cost also gains 500 LP.
- Ash Blossom can negate step 2 (it adds or sends from the Deck).
- Princess negates **monster** effects only.

### Line C — Aroma Blend: live Dried Winds the turn you go first

**What this combo is about:** Aroma Blend places Dried Winds face-up from the Deck, so it can destroy on their turn. Add Line A for Sweet Marjoram, and hold an LP gain.

**Starting hand:** Aroma Blend, Lonefire Blossom (or Rosalina), Aromaseraphy Angelica + 1 other card · **Normal Summon:** Lonefire Blossom

1. Activate **Aroma Blend**: discard the spare card; **place Dried Winds** face-up from the Deck.
2. Play **Line A**: Sweet Marjoram adds **Blessed Winds**. Set it.
3. Opponent's turn: when they make a play, **discard Angelica**, targeting Rosalina or Marjoram in your GY — **gain LP equal to its ATK** (Marjoram: 2000).
4. That single gain triggers both **Dried Winds** (destroy a face-up monster they control) and **Sweet Marjoram** (destroy any card they control).

**End board:** Sweet Marjoram, Dried Winds face-up, Blessed Winds Set, Angelica in hand.

**Key rules:**

- Rosalina in hand works as the LP gain too (discard it, half of Sweet Marjoram's ATK: 1100), but it must target an Aroma you **control**.
- Once your LP are higher, they can't target your Plants (Sweet Marjoram).
- From the next turn, face-up Blessed Winds is a repeatable 500 LP gain on either turn.

### Line D — Going second: break, then LP gains clear the rest

**What this combo is about:** A breaker removes their back row, Line A makes Sweet Marjoram, and an Aroma Summoned with Aroma Gardening face-up gains 1000 LP — Sweet Marjoram then destroys a card.

**Starting hand:** Lightning Storm, Lonefire Blossom, One for One, Aroma Gardening + 1 other monster · **Normal Summon:** Lonefire Blossom

1. With no face-up cards on your field, activate **Lightning Storm**: destroy all their Spells/Traps (or all their Attack Position monsters).
2. Play **Line A** steps 1–5: Sweet Marjoram, and add Dried Winds.
3. Activate **Aroma Gardening**.
4. Activate **One for One**: send the other monster from your hand to the GY; **Special Summon Aromage Laurel** (a Level 1 Aroma) from the Deck.
5. You Special Summoned an Aroma: Aroma Gardening — **gain 1000 LP**.
6. You gained LP: **Sweet Marjoram destroys 1 card they control.** Your LP are now higher (9000 vs 8000), so they can't target your Plants with card effects.

**Key rules:**

- Lightning Storm and Evenly Matched (from the hand) need your board empty of face-up cards / all cards — play them first.
- Dark Ruler No More stops all damage to them after it resolves — don't use it on a turn you plan to win with damage.
- Gardening's 1000 LP is once per turn: Summon the Aroma **after** Sweet Marjoram is on the field, or the gain fires nothing.
- Laurel's own LP-gain effect also triggers in step 6 and can make Sweet Marjoram a Tuner this turn **(ruling — verify)**; Sweet Marjoram (6) + Laurel (1) then makes a Level 7 Synchro (Periallis or Circle of the Fairies).

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations, attacks or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Aromalilith Rosalina | If this card is Normal or Special Summoned: You can Special Summon 1 non-Tuner "Aroma" monster from your Deck, also you cannot Special Summon for the rest of this turn, except Plant monsters. |
| Rikka Princess | During your Main Phase: You can Special Summon this card from your hand, but while it is face-up in the Monster Zone, you cannot Special Summon monsters, except Plant monsters. |
| Rikka Petal | During your Main Phase: You can take 1 "Rikka" monster from your Deck, except "Rikka Petal", and either add it to your hand or send it to the GY, also you cannot Special Summon for the rest of this turn, except Plant monsters. |
| Rikka Glamour | You can only activate 1 "Rikka Glamour" per turn. |
| Lightning Storm | You can only activate 1 "Lightning Storm" per turn. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 34 different cards (55 copies) in this build. **String matching only**: §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "Aroma" | Aromalilith Rosalina, Aromaseraphy Angelica, Aromage Marjoram, Aroma Garden, Aroma Gardening, Humid Winds, Dried Winds, Blessed Winds, Aromalilith Rosemary, Aromalilith Magnolia | name-string match — 21 copies across 12 cards: Aromalilith Rosalina, Aromage Laurel, Aromaseraphy Angelica, Aromage Marjoram, Aroma Blend, Aroma Garden, Aroma Gardening, Aromaseraphy Sweet Marjoram, Aromaseraphy Rosemary, Aromaseraphy Jasmine, Aromalilith Rosemary, Aromalilith Magnolia |
| "Rikka" | Rikka Princess, Rikka Petal, Rikka Glamour, Rikka Queen Strenna | name-string match — 11 copies across 5 cards: Rikka Princess, Rikka Petal, Rikka Glamour, Rikka Queen Strenna, Teardrop the Rikka Queen |
| "Humid Winds" | Aroma Blend, Aromaseraphy Sweet Marjoram, Aromalilith Magnolia | live — exact card: Humid Winds ×1 |
| "Dried Winds" | Aroma Blend, Aromaseraphy Sweet Marjoram, Aromalilith Magnolia | live — exact card: Dried Winds ×1 |
| "Blessed Winds" | Aroma Blend, Aromaseraphy Sweet Marjoram, Aromalilith Magnolia | live — exact card: Blessed Winds ×1 |

### Fusion Monster summon-legality check (automated)

| Fusion Monster | Materials (verbatim) | Fusion-Summon legality |
|---|---|---|
| Aromalilith Magnolia | 1 "Aroma" monster + 1 Plant monster | ✅ Fusion Summon legal (no summon restriction) |

No Polymerization card is in the Main Deck. Magnolia is reached through **Aroma Blend**'s GY effect (banish materials from hand or field; Plants from the GY too while your LP are higher).

---

## 11. Strengths

- One card (Lonefire Blossom or Rosalina) makes Sweet Marjoram and searches a Winds.
- Each LP gain is removal: Dried Winds and Sweet Marjoram can both destroy off the same gain, on either player's turn.
- Rikka Princess negates from the GY; Rikka Petal sets it up alone and returns itself on their End Phase.
- Four board breakers plus 7 hand traps: interaction in 90.2% of 6-card going-second hands (exact odds, site model).
- Low brick rate (1.3%) and 85.1% to open a one-card starter.

## 12. Weaknesses

- Its interruptions need an LP gain first; Ash Blossom on the opening Lonefire, Rosalina or Petal cuts the turn short.
- The payoffs sit in the back row (Winds, Garden, Gardening): Harpie's Feather Duster or Lightning Storm takes them apart.
- LP-higher protections are off at 8000–8000.
- Every "If you gain LP" effect is once per turn, so the deck has a limited number of answers per turn.
- Only one Level 4 in the Main Deck (Rikka Princess), so the Rank 4 → Rank 8/9 Xyz line rarely comes up.

## 13. Matchup notes

- Combo: Ash ×3, Imperm ×3, Ghost Ogre, Rikka Princess from the GY, plus Sweet Marjoram and Dried Winds on each LP gain.
- Backrow-heavy decks: Harpie's Feather Duster and Lightning Storm; Sweet Marjoram can destroy a Set card.
- Burn or LP-pressure decks undercut the LP-higher conditions; keep Angelica and Blessed Winds to stay ahead.

---

## 14. Common AI misconceptions — master list

1. Lonefire Blossom is an "Aroma" card — FALSE: it's a Plant only.
2. Rosalina + Laurel make Sweet Marjoram — FALSE: 1 + 1 = 2. Rosalina + Marjoram (1 + 5) does.
3. "Higher LP" effects work at the start of the Duel — FALSE: equal LP is not higher.
4. Ash Blossom can negate Aroma Blend — FALSE: it *places* a Winds; it doesn't add, Special Summon or send from the Deck.
5. Dried Winds destroys on every LP gain — FALSE: once per turn, and it targets a face-up monster only.
6. Sweet Marjoram stops all targeting — FALSE: only targeting of your Plants by card effects, and only while your LP are higher.
7. Rikka Princess negates Spells/Traps — FALSE: monster effects only.
8. Rikka Glamour adds Rikka Princess plus another Level 4 Plant — FALSE in this list: no other Level 4 Plant is in the Main Deck.
9. Dark Ruler No More + a big attack wins — FALSE: they take no damage after it resolves.
10. This build runs Bergamot, Aromage Rosemary, Aromage Jasmine, Ghost Sister, Aroma Healing, Nibiru, Veiler, Droll or Queen of Thorns — FALSE: all cut from the 44-card list (§17).

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Aromalilith Rosalina | 3 | Unlimited | 3 | ✅ | Unlimited |
| Aromage Laurel | 3 | Unlimited | 3 | ✅ | Unlimited |
| Aromaseraphy Angelica | 1 | Unlimited | 3 | ✅ | Unlimited |
| Lonefire Blossom | 3 | Unlimited | 3 | ✅ | Unlimited |
| Rikka Princess | 3 | Unlimited | 3 | ✅ | Unlimited |
| Rikka Petal | 3 | Unlimited | 3 | ✅ | Unlimited |
| Aromage Marjoram | 2 | Unlimited | 3 | ✅ | Unlimited |
| Ash Blossom & Joyous Spring | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Ghost Ogre & Snow Rabbit | 1 | Unlimited | 3 | ✅ | Unlimited |
| One for One | 1 | **Limited** | 1 | ✅ | Limited |
| Aroma Blend | 2 | Unlimited | 3 | ✅ | Unlimited |
| Terraforming | 1 | **Limited** | 1 | ✅ | Limited |
| Aroma Garden | 1 | Unlimited | 3 | ✅ | Unlimited |
| Aroma Gardening | 1 | Unlimited | 3 | ✅ | Unlimited |
| Rikka Glamour | 2 | Unlimited | 3 | ✅ | Unlimited |
| Dark Ruler No More | 1 | Unlimited | 3 | ✅ | Unlimited |
| Lightning Storm | 1 | Unlimited | 3 | ✅ | Unlimited |
| Harpie's Feather Duster | 1 | **Limited** | 1 | ✅ | Limited |
| Infinite Impermanence | 3 | Unlimited | 3 | ✅ | Unlimited |
| Humid Winds | 1 | Unlimited | 3 | ✅ | Unlimited |
| Dried Winds | 1 | Unlimited | 3 | ✅ | Unlimited |
| Blessed Winds | 1 | Unlimited | 3 | ✅ | Unlimited |
| Evenly Matched | 1 | Unlimited | 3 | ✅ | Unlimited |
| Aromaseraphy Sweet Marjoram | 2 | Unlimited | 3 | ✅ | Unlimited |
| Aromaseraphy Rosemary | 2 | Unlimited | 3 | ✅ | Unlimited |
| Aromaseraphy Jasmine | 2 | Unlimited | 3 | ✅ | Unlimited |
| Rikka Queen Strenna | 2 | Unlimited | 3 | ✅ | Unlimited |
| Aromalilith Rosemary | 1 | Unlimited | 3 | ✅ | Unlimited |
| Aromalilith Magnolia | 1 | Unlimited | 3 | ✅ | Unlimited |
| Teardrop the Rikka Queen | 1 | Unlimited | 3 | ✅ | Unlimited |
| Sacred Tree Beast, Hyperyton | 1 | Unlimited | 3 | ✅ | Unlimited |
| Periallis, Empress of Blossoms | 1 | Unlimited | 3 | ✅ | Unlimited |
| Sylvan Dancepione | 1 | Unlimited | 3 | ✅ | Unlimited |
| Circle of the Fairies | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | Scale | ATK | DEF |
|---|---|---|---|---|---|---|---|---|
| Aromalilith Rosalina | 24689197 | Tuner Effect | DARK | Plant | 1 | — | 0 | 0 |
| Aromage Laurel | 14169843 | Effect | WIND | Plant | 1 | — | 800 | 0 |
| Aromaseraphy Angelica | 16759958 | Tuner Effect | LIGHT | Plant | 1 | — | 0 | 0 |
| Lonefire Blossom | 48686504 | Effect | FIRE | Plant | 3 | — | 500 | 1400 |
| Rikka Princess | 132308 | Effect | WATER | Plant | 4 | — | 0 | 0 |
| Rikka Petal | 71734607 | Effect | WATER | Plant | 1 | — | 0 | 0 |
| Aromage Marjoram | 40663548 | Effect | DARK | Plant | 5 | — | 2000 | 1600 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner Effect | FIRE | Zombie | 3 | — | 0 | 1800 |
| Ghost Ogre & Snow Rabbit | 59438930 | Tuner Effect | LIGHT | Psychic | 3 | — | 0 | 1800 |
| Aromaseraphy Sweet Marjoram | 79656239 | Synchro Effect | LIGHT | Plant | 6 | — | 2200 | 2000 |
| Aromaseraphy Rosemary | 38148100 | Synchro Effect | LIGHT | Plant | 5 | — | 2000 | 900 |
| Aromaseraphy Jasmine | 21200905 | Link Effect | LIGHT | Plant | Link-2 | — | 1800 | — |
| Rikka Queen Strenna | 3828844 | Xyz Effect | WATER | Plant | Rank 4 | — | 2000 | 2000 |
| Aromalilith Rosemary | 30989084 | Link Effect | DARK | Plant | Link-3 | — | 2200 | — |
| Aromalilith Magnolia | 73167098 | Fusion Effect | DARK | Plant | 8 | — | 2600 | 1800 |
| Teardrop the Rikka Queen | 33779875 | Xyz Effect | WATER | Plant | Rank 8 | — | 2800 | 2800 |
| Sacred Tree Beast, Hyperyton | 9349094 | Xyz Effect | EARTH | Plant | Rank 9 | — | 2600 | 1900 |
| Periallis, Empress of Blossoms | 72924435 | Synchro Effect | LIGHT | Plant | 7 | — | 1600 | 2400 |
| Sylvan Dancepione | 21903613 | Link Effect | WIND | Plant | Link-2 | — | 1200 | — |
| Circle of the Fairies | 12954226 | Synchro Effect | WIND | Plant | 7 | — | 2200 | 2500 |

| Spell / Trap | Password | Type |
|---|---|---|
| One for One | 2295440 | Normal Spell |
| Aroma Blend | 25861589 | Normal Spell |
| Terraforming | 73628505 | Normal Spell |
| Aroma Garden | 5050644 | Field Spell |
| Aroma Gardening | 29189613 | Continuous Spell |
| Rikka Glamour | 69164989 | Normal Spell |
| Dark Ruler No More | 54693926 | Normal Spell |
| Lightning Storm | 14532163 | Normal Spell |
| Harpie's Feather Duster | 18144507 | Normal Spell |
| Infinite Impermanence | 10045474 | Normal Trap |
| Humid Winds | 92266279 | Continuous Trap |
| Dried Winds | 28265983 | Continuous Trap |
| Blessed Winds | 15177750 | Continuous Trap |
| Evenly Matched | 15693423 | Normal Trap |

---

## 17. NOT IN THIS BUILD registry

_Text kept verbatim for reference (pulled 2026-12-12). None of these cards are in the current list; all were cut when the brother's 44-card IRL list was rebuilt to mk2 (2026-12-11). This deck's .ydk has no Side Deck._

### Cut from the 44-card IRL list (2026-12-11)

#### Aromage Bergamot — cut (was ×1, Main) — named in the brother's original end board
- Password **85967160** · Effect · FIRE · Plant · Level 6 · ATK 2400 / DEF 1800 · TCG release 2015-08-06 · TCG F&L: **Unlimited**

> While your LP is higher than your opponent's, if a Plant-Type monster you control attacks a Defense Position monster, inflict piercing battle damage to your opponent. Once per turn, if you gain LP: This card gains 1000 ATK and DEF until the end of your opponent's turn.

#### Aromage Rosemary — cut (was ×2, Main)
- Password **58569561** · Effect · WATER · Plant · Level 4 · ATK 1800 / DEF 700 · TCG release 2015-08-06 · TCG F&L: **Unlimited**

> While your LP are higher than your opponent's, if a Plant monster you control attacks, your opponent cannot activate monster effects until the end of the Damage Step. Once per turn, if you gain LP: Target 1 face-up monster on the field; change its battle position.

#### Aromage Jasmine — cut (was ×1, Main)
- Password **96789758** · Effect · LIGHT · Plant · Level 2 · ATK 100 / DEF 1900 · TCG release 2015-08-06 · TCG F&L: **Unlimited**

> During your Main Phase, while your LP are higher than your opponent's, you can Normal Summon 1 Plant monster in addition to your Normal Summon/Set, except "Aromage Jasmine". (You can only gain this effect once per turn.) Once per turn, if you gain LP: Draw 1 card.

#### Ghost Sister & Spooky Dogwood — cut (was ×2, Main)
- Password **60643553** · Tuner Effect · WATER · Zombie · Level 3 · ATK 0 / DEF 1800 · TCG release 2019-05-02 · TCG F&L: **Unlimited**

> During either turn, except the End Phase (Quick Effect): You can discard this card; apply this effect this turn. You can only use this effect of "Ghost Sister & Spooky Dogwood" once per turn.
> ● Each time your opponent Special Summons an Effect Monster(s) during the Main Phase or Battle Phase, you gain LP equal to that monster's ATK. If you did not gain LP by this effect, your LP are halved during the End Phase.

#### Aroma Healing — cut (was ×1, Main)
- Password **12804701** · **Normal Trap** · TCG release 2024-02-08 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2024-02-08) — high fabrication risk, re-verify each session

> Gain 1000 LP for each "Aroma" monster you control with a different name. You can banish this card from your GY, then target 1 "Aroma" monster in your GY; Special Summon it (but banish it when it leaves the field), then gain 500 LP. You can only use 1 "Aroma Healing" effect per turn, and only once that turn.

#### Nibiru, the Primal Being — cut (was ×1, Main)
- Password **27204311** · Effect · LIGHT · Rock · Level 11 · ATK 3000 / DEF 600 · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> During the Main Phase, if your opponent Normal or Special Summoned 5 or more monsters this turn (Quick Effect): You can Tribute as many face-up monsters on the field as possible, and if you do, Special Summon this card from your hand, then Special Summon 1 "Primal Being Token" (Rock/LIGHT/Level 11/ATK ?/DEF ?) to your opponent's field. (This Token's ATK/DEF become the combined original ATK/DEF of the Tributed monsters.) You can only use this effect of "Nibiru, the Primal Being" once per turn.

#### Effect Veiler — cut (was ×1, Main)
- Password **97268402** · Tuner Effect · LIGHT · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-08-07 · TCG F&L: **Unlimited**

> During your opponent's Main Phase (Quick Effect): You can send this card from your hand to the GY, then target 1 Effect Monster your opponent controls; negate the effects of that face-up monster your opponent controls, until the end of this turn.

#### Droll & Lock Bird — cut (was ×1, Main)
- Password **94145021** · Effect · WIND · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-11-06 · TCG F&L: **Limited**

> If a card(s) is added from the Main Deck to your opponent's hand, except during the Draw Phase (Quick Effect): You can send this card from your hand to the GY; for the rest of this turn, cards cannot be added from either player's Main Deck to the hand.

#### Queen of Thorns — cut (was ×1, Extra)
- Password **45500495** · Synchro Effect · LIGHT · Plant · Level 6 · ATK 2200 / DEF 1800 · TCG release 2008-11-01 · TCG F&L: **Unlimited**

> 1 Tuner + 1 or more non-Tuner Plant-Type monsters
> Each player must pay 1000 LP for each monster Normal or Special Summoned from their hand, except for Plant-Type monsters.

---

## 18. AI error log (this deck lineage)

- 2026-12-12: all card data was pulled as raw JSON and written into §6 by script; no summarizing fetch was used. Five passcodes in the brother's three .ydk files are alternate-artwork printings (this deck: 14558129 = Ash Blossom); they were mapped to the base card before pulling.

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 1.0 | 2026-12-12 | First guide. Built from the brother's AI_ASSISTED_mk2 .ydk (same list as the 2026-12-11 chat rebuild of the 44-card IRL list). Lines A–D written from the verbatim text; site hand odds and score (7.07) included. |

---

**Version 1.0 · list of 2026-12-11 (AI_ASSISTED_mk2 .ydk) · Main 40 / Extra 15 verified · card data YGOPRODeck API 2026-12-12 · banlist via API (Konami 10/19/2026 list) · use this document as ground truth for this build in all future AI analyses.**
