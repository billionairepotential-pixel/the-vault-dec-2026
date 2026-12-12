# Scareclaw / Kashtira / Visas — AI-Consumable Reference Guide (v7.0)

| Field | Value |
|---|---|
| Version | **7.0** |
| Decklist date | 2026-12-07 (owner-submitted — **authoritative over any other source**) |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), which carries Konami's official TCG English text. Cards carried from v3.0 keep their 2026-10-26 / 2026-11-11 pulls verbatim. Cards added in v4.0 (Pressured Planet Wraitsoth, Terraforming, Harpie's Feather Duster, Underworld Goddess of the Closed World) were pulled from the same API on 2026-12-02. Cards returning in v6.0 (Effect Veiler, Droll & Lock Bird, Kashtira Unicorn, Kashtira Birth) carry their verbatim v3.0 text. The card added in v7.0 (Starving Venom Fusion Dragon, Four Heavenly Dragons, password 27118421) was pulled from the same API on 2026-12-07. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). |
| Banlist data | Konami's TCG Forbidden & Limited list effective **2026-10-19**, checked on 2026-12-02 for every card added in v4.0 (Terraforming, Set Rotation and Harpie's Feather Duster are **Limited**; Wraitsoth, Underworld Goddess and Mulcharmy Fuwalos are not listed). Where Konami and `banlist_info` disagree, Konami wins. v5.0: Nibiru re-checked 2026-12-02 — not listed (Unlimited). v6.0: re-checked 2026-12-06 — Droll & Lock Bird **Limited**; Effect Veiler, Kashtira Unicorn, Kashtira Birth and Ghost Ogre not listed. v7.0: Konami's TCG list still shows "Status Updated 10/19/2026" on 2026-12-07; Starving Venom Fusion Dragon, Four Heavenly Dragons (TCG release 2026-11-12, after that list) is not listed — Unlimited. Re-check the live list before events. |
| Lineage | Continues the Scareclaw/Kashtira lineage (last delivered: v6.0, 2026-12-06 list). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **Scareclaw self-Summons go only to a Main Monster Zone adjacent to a Scareclaw you control or in its column.** A Scareclaw Link in an Extra Monster Zone opens the zone directly below it. Without a Scareclaw on board, Acro/Belone/Astra/Reichheart cannot use their own Summon procedure.
2. **Scareclaw Light-Heart** can only use a monster in your **Main Monster Zone** as material, and its Reichphobia search triggers only if it is Link Summoned **into the Extra Monster Zone**.
3. **Visas Starfrost** needs a monster you control with a **different Type AND different Attribute** from it (it is LIGHT / Warrior). Scareclaw Reichheart (DARK **Warrior**) and Ghost Ogre (**LIGHT**) are not legal targets; Acro/Belone/Astra (EARTH Beast), the Kashtiras (EARTH/WIND Psychic) and Ash Blossom (FIRE Zombie) are.
4. **Vicious Astraloud** is a contact Fusion (banish Visas Starfrost + a 1500 ATK / 2100 DEF monster from field/GY). It is **not** a Super Polymerization target. With Visas Samsara cut, **Reichheart is the only 1500 / 2100 monster** in the deck.
5. **Kashtira Fenrir is Unlimited in TCG** (Forbidden only in OCG). 3 copies are legal here.
6. **Scareclaw Tri-Heart turns all face-up monsters to Defense Position** and its own revive/search clause locks you to Scareclaw Special Summons for the rest of the turn — finish Extra Deck plays (Super Polymerization, Four Heavenly Dragons' Fusion, Shangri-Ira, etc.) first.
7. **Kashtira Birth is back**: it Normal Summons Level 7s without Tributing and revives a **non-Xyz** Kashtira — it **cannot** revive Kashtira Shangri-Ira. It is also Unicorn's only search target (**Pressured Planet Wraitsoth is not a "Kashtira" card by name**).
8. **Nibiru Tributes as many face-up monsters as possible — yours too.** Use it on the opponent's turn before you have built a board you want to keep.
9. **Scareclaw Arrival is Reichheart's only search target** (Scareclaw Straddle cut in v6.0). After the one Arrival leaves the Deck, a later Reichheart adds nothing — and its draw (which comes after the search) is lost too.
10. **Starving Venom Fusion Dragon, Four Heavenly Dragons is a different card from Starving Venom Fusion Dragon.** Its materials are **"2 DARK monsters on the field"** with **no Token exclusion**. Its Special Summon effect makes 1 other face-up monster's ATK 0, negates it and makes it **DARK**; its Quick Effect (when the opponent activates a card or effect) Fusion Summons a **DARK** Fusion Monster using DARK monsters on **either field, including itself**. The two-removal chain is Super Polymerization → Four Heavenly Dragons (negate + make DARK) → Quick Effect into Starving Venom Fusion Dragon using Four Heavenly Dragons + that monster.

---

## 2. Lineage & changes

v7.0 applies the owner's list of 2026-12-07: one Extra Deck swap. Underworld Goddess of the Closed World (a Link-5 none of the combo lines used) makes way for **Starving Venom Fusion Dragon, Four Heavenly Dragons**, which turns Super Polymerization into a two-removal play. Mudragon of the Swamp stays (owner's call).

**Programmatic diff vs the v6.0 list (2026-12-06):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Extra | Underworld Goddess of the Closed World | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Starving Venom Fusion Dragon, Four Heavenly Dragons | 0 | 1 | NEW |
| Main | — | — | — | no change |

Net: Extra −1 / +1 (Fusion 5 → 6, Link 7 → 6); Main unchanged.

**Site-model hand odds (Dec 2026 Vault model):** unchanged from v6.0 — the model counts Main Deck cards only, and Underworld Goddess was not one of the 6 counted breakers (Super Polymerization ×3, Nibiru ×2, Harpie's Feather Duster). 21 one-card starters, 2 combo pieces, 17 interaction, 6 board breakers → 1.7% brick, 98.2% to open a starter, 93.2% play + interaction, 82.5% for 2+ interaction in 6, 65.0% to see a breaker in 6.

**Site weighted score:** listed **7.94 (A)** for v6.0. Projected for v7.0 under the site's weights (cons .18, ceil .12, floor .12, g1 .14, g2 .14, res .10, int .08, meta .12): going second 8.5 → 8.8 and going first 8.0 → 8.2 (Super Polymerization into Four Heavenly Dragons off two of your own DARK Scareclaws on the opponent's turn) → **8.01 (A)**, still #1. This is a projection until the site is updated.

### v6.0 changes (2026-12-06)

v6.0 applied the owner's list of 2026-12-06. It swapped the Fuwalos / Set Rotation going-second shell for classic hand traps and restored the full Kashtira package (Unicorn + Birth).

**Programmatic diff vs the v5.0 list (2026-12-02, second list):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Mulcharmy Fuwalos | 3 | 0 | CUT → NOT IN THIS BUILD |
| Main | Scareclaw Straddle | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Set Rotation | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Ghost Ogre & Snow Rabbit | 2 | 3 | ↑ |
| Main | Effect Veiler | 0 | 1 | RETURNED (cut in v4.0) |
| Main | Droll & Lock Bird | 0 | 1 | RETURNED (cut in v5.0) |
| Main | Kashtira Unicorn | 0 | 1 | RETURNED (cut in v5.0) |
| Main | Kashtira Birth | 0 | 1 | RETURNED (cut in v4.0) |
| Extra | — | — | — | no change |

Net: Main −5 / +5 (monsters 24 → 25, Spells 13 → 12, Traps 3); Extra unchanged.


---

## 3. Deck overview

**Archetype:** Defense-Position beatdown/OTK (Scareclaw) with a Kashtira banish-disruption package, Field Spell consistency, Visas Starfrost glue, and a Super Polymerization removal toolbox.

**How the deck wins:**
- **Scareclaw core.** The Level 3 EARTH Beasts (Acro, Belone, Astra) and Reichheart Special Summon themselves next to (or under) another Scareclaw. Primitive Planet Reichphobia (3) searches a Scareclaw monster or Visas Starfrost, shrinks the opponent's monsters by 100 per Defense Position monster on the field, and destroys an opponent's card once per turn while 3+ Defense Position monsters exist. Scareclaw Tri-Heart forces everything into Defense Position, which powers Reichphobia, Acro (+300 per DEF monster to your Extra Monster Zone Scareclaw), Astra (multiple attacks) and Belone (piercing).
- **Field Spell access.** Terraforming (Limited) reaches Reichphobia, adding another one-card route into the Scareclaw line. Pressured Planet Wraitsoth is the second Field Spell: it searches a Kashtira monster and destroys a card when Shangri-Ira activates an effect.
- **Kashtira disruption.** Fenrir (3) and Unicorn come down free on an empty field; Fenrir searches a Kashtira monster and Unicorn searches Kashtira Birth. Whenever the opponent activates a monster effect, they banish face-down — a face-up card (Fenrir) or an Extra Deck card (Unicorn). Kashtira Birth gives late Level 7s a Tribute-free Normal Summon, revives non-Xyz Kashtiras and banishes 3 GY cards face-down. Scareclaw Kashtira is a Quick-Effect hand Summon that attacks from Defense Position and negates monsters it battles. Any two of Fenrir, Unicorn and Scareclaw Kashtira make Kashtira Shangri-Ira.
- **Visas glue.** Visas Starfrost (Tuner, Level 6) connects to Reichphobia's search, Light-Heart's material, Scareclaw Arrival's revival, Chaos Angel and Vicious Astraloud (with Reichheart).
- **Removal toolbox.** Super Polymerization (3) fuses away opposing monsters into Garura, Mudragon, Starving Venom, Flame Wingman or **Starving Venom Fusion Dragon, Four Heavenly Dragons**. Four Heavenly Dragons negates a second monster and turns it DARK, then on the opponent's next activation fuses itself with that monster into Starving Venom. Harpie's Feather Duster clears backrow.

**Going first vs. second:** First: Tri-Heart + Reichphobia, Fenrir and a held Scareclaw Kashtira behind Ash/Imperm/Ogre/Veiler/Droll. Second: Nibiru ×2, Veiler and Droll on their turn, then Super Polymerization ×3 (with the Four Heavenly Dragons chain) and Harpie's Feather Duster to break the board into a Tri-Heart OTK. Going first, a Set Super Polymerization can also make Four Heavenly Dragons on their turn from two of your own DARK Scareclaws.

---

## 4. Decklist & count verification

**Main Deck: 40** = 25 Monsters + 12 Spells + 3 Traps ✅  
**Extra Deck: 15** = 6 Fusion + 2 Xyz + 6 Link + 1 Synchro ✅  
_Counts computed programmatically from the v7.0 list._

### Main Deck (40)

**Monsters (25)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 3 | Scareclaw Reichheart | Effect | DARK / Warrior | 4 | 1500 / 2100 |
| 2 | Scareclaw Astra | Effect | EARTH / Beast | 3 | 0 / 1300 |
| 2 | Scareclaw Acro | Effect | EARTH / Beast | 3 | 0 / 2000 |
| 2 | Scareclaw Belone | Effect | EARTH / Beast | 3 | 0 / 1700 |
| 1 | Scareclaw Kashtira | Effect | EARTH / Psychic | 7 | 0 / 2600 |
| 1 | Visas Starfrost | Tuner | LIGHT / Warrior | 6 | 2100 / 1500 |
| 3 | Kashtira Fenrir | Effect | EARTH / Psychic | 7 | 2400 / 2400 |
| 1 | Kashtira Unicorn | Effect | WIND / Psychic | 7 | 2500 / 2100 |
| 3 | Ash Blossom & Joyous Spring | Tuner | FIRE / Zombie | 3 | 0 / 1800 |
| 2 | Nibiru, the Primal Being | Effect | LIGHT / Rock | 11 | 3000 / 600 |
| 3 | Ghost Ogre & Snow Rabbit | Tuner | LIGHT / Psychic | 3 | 0 / 1800 |
| 1 | Effect Veiler | Tuner | LIGHT / Spellcaster | 1 | 0 / 0 |
| 1 | Droll & Lock Bird | Effect | WIND / Spellcaster | 1 | 0 / 0 |

**Spells (12)**

| Qty | Card | Type |
|---|---|---|
| 3 | Primitive Planet Reichphobia | **Field Spell** |
| 1 | Pressured Planet Wraitsoth | **Field Spell** |
| 1 | Terraforming | **Normal Spell** |
| 1 | Kashtira Birth | **Continuous Spell** |
| 1 | Reinforcement of the Army | **Normal Spell** |
| 1 | Harpie's Feather Duster | **Normal Spell** |
| 1 | Scareclaw Arrival | **Normal Spell** |
| 3 | Super Polymerization | **Quick-Play Spell** |

**Traps (3)**

| Qty | Card | Type |
|---|---|---|
| 3 | Infinite Impermanence | **Normal Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 2 | Scareclaw Tri-Heart | Link | DARK / Beast-Warrior | Link-3 | 3000 / — | 3 Effect Monsters |
| 2 | Scareclaw Light-Heart | Link | DARK / Beast-Warrior | Link-1 | 500 / — | 1 "Scareclaw" monster or 1 "Visas Starfrost" |
| 1 | Kashtira Shangri-Ira | Xyz | FIRE / Psychic | Rank 7 | 0 / 3000 | 2+ Level 7 monsters |
| 1 | S:P Little Knight | Link | DARK / Warrior | Link-2 | 1600 / — | 2 Effect Monsters |
| 1 | Accesscode Talker | Link | DARK / Cyberse | Link-4 | 2300 / — | 2+ Effect Monsters |
| 1 | Chaos Angel | Synchro | DARK / Fiend | Lv 10 | 3500 / 2800 | 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters |
| 1 | Super Starslayer TY-PHON - Sky Crisis | Xyz | DARK / Fiend | Rank 12 | 2900 / 2900 | 2 Level 12 monsters |
| 1 | Starving Venom Fusion Dragon | Fusion | DARK / Dragon | Lv 8 | 2800 / 2000 | 2 DARK monsters on the field, except Tokens |
| 1 | Starving Venom Fusion Dragon, Four Heavenly Dragons | Fusion | DARK / Dragon | Lv 8 | 2800 / 2000 | 2 DARK monsters on the field |
| 1 | Mudragon of the Swamp | Fusion | WATER / Wyrm | Lv 4 | 1900 / 1600 | 2 monsters with the same Attribute but different Types |
| 1 | Garura, Wings of Resonant Life | Fusion | DARK / Winged Beast | Lv 6 | 1500 / 2400 | 2 monsters with the same Type and Attribute, but different names |
| 1 | Vicious Astraloud | Fusion | DARK / Fairy | Lv 8 | 3000 / 3000 | "Visas Starfrost" + 1 monster with 1500 ATK/2100 DEF |
| 1 | Favorite HERO Flame Wingman | Fusion | WIND / Warrior | Lv 6 | 2100 / 1200 | 2 monsters with the same Type but different Attributes |

---

## 5. Engine map

**Scareclaw core** — Scareclaw Reichheart ×3, Scareclaw Acro ×2, Scareclaw Belone ×2, Scareclaw Astra ×2, Primitive Planet Reichphobia ×3, Scareclaw Arrival ×1, Reinforcement of the Army ×1
: Self-Summoning Defense-Position bodies, the Reichphobia Field Spell, and Scareclaw Spells.

**Field Spell search** — Terraforming ×1
: Extra access to Reichphobia (or Wraitsoth).

**Scareclaw Link payoffs** — Scareclaw Light-Heart ×2, Scareclaw Tri-Heart ×2
: Light-Heart opens Extra Monster Zone columns and searches Reichphobia; Tri-Heart is the Defense-Position lock and recursion engine.

**Kashtira package** — Kashtira Fenrir ×3, Kashtira Unicorn ×1, Scareclaw Kashtira ×1, Kashtira Birth ×1, Pressured Planet Wraitsoth ×1, Kashtira Shangri-Ira ×1
: Empty-field Summons, Kashtira monster searches, face-down banishing, zone locks.

**Visas line** — Visas Starfrost ×1, Vicious Astraloud ×1
: LIGHT Tuner glue for Reichphobia, Light-Heart, Arrival, Chaos Angel and Astraloud.

**Super Polymerization package** — Super Polymerization ×3, Garura, Wings of Resonant Life ×1, Mudragon of the Swamp ×1, Starving Venom Fusion Dragon ×1, Starving Venom Fusion Dragon, Four Heavenly Dragons ×1, Favorite HERO Flame Wingman ×1
: Quick-Play steal-fuse removal into five generic Fusions; Four Heavenly Dragons chains into Starving Venom for a second removal.

**Generic Main Deck staples** — Ash Blossom & Joyous Spring ×3, Infinite Impermanence ×3, Ghost Ogre & Snow Rabbit ×3, Nibiru, the Primal Being ×2, Effect Veiler ×1, Droll & Lock Bird ×1, Harpie's Feather Duster ×1

**Generic Extra Deck toolbox** — Super Starslayer TY-PHON - Sky Crisis ×1, S:P Little Knight ×1, Accesscode Talker ×1, Chaos Angel ×1

### Engine roles

**Scareclaw** — Reichheart starts everything. Light-Heart finds the Field Spell, the Level 3 Beasts Summon themselves from hand, and three Effect Monsters become Tri-Heart. Each Level 3 gives a bonus to your Scareclaw in the **Extra Monster Zone**.

- **Scareclaw Reichheart** ×3 — Level 4. Summoned: add a Scareclaw Spell/Trap (only Scareclaw Arrival in this list). Can Summon itself from hand next to a Scareclaw.
- **Scareclaw Light-Heart** — Link-1 made from 1 Scareclaw in a Main Monster Zone. Link Summoned to the Extra Monster Zone: add Reichphobia.
- **Primitive Planet Reichphobia** ×3 — Field Spell. Adds a Scareclaw monster. Their monsters lose 100 ATK/DEF per Defense Position monster. With 3+ in Defense: destroy 1 of their cards, once per turn.
- **Terraforming** — reaches Reichphobia, so it starts the Reichheart line.
- **Scareclaw Tri-Heart** — Link-3, 3000 ATK. All face-up monsters become Defense Position. Unaffected by activated effects of Defense Position monsters. Revives a Level 3 Scareclaw and adds a Scareclaw monster.
- **Scareclaw Acro** ×2 — Your Extra Monster Zone Scareclaw gains 300 ATK for each Defense Position monster you control.
- **Scareclaw Astra** ×2 — It can attack once for each Defense Position Scareclaw you control with a different name.
- **Scareclaw Belone** ×2 — It deals piercing damage when it attacks a Defense Position monster.
- **Scareclaw Arrival** — Spell. Special Summons a Scareclaw monster or Visas Starfrost from your GY in Defense Position.

**Kashtira** — Level 7 Psychics that need no Normal Summon on an empty field (and need no Tribute with Kashtira Birth). They answer the opponent's monster effects by banishing face-down, which very few decks can undo.

- **Kashtira Fenrir** ×3 — Adds a Kashtira monster. When it attacks, or when they activate a monster effect: banish 1 of their face-up cards face-down.
- **Kashtira Unicorn** — Adds Kashtira Birth. When it attacks, or when they activate a monster effect: banish 1 monster from their Extra Deck face-down.
- **Kashtira Birth** — Continuous Spell. Normal Summon Level 7s without Tributing; Special Summon a banished or GY non-Xyz Kashtira once per turn; banish 3 of their GY cards face-down when they activate a Spell.
- **Scareclaw Kashtira** — Counts as both names. Quick Effect: Summons itself from hand in either Main Phase. Attacks from Defense Position using its 2600 DEF, and negates the monster it battles.
- **Pressured Planet Wraitsoth** — Field Spell. Adds a Kashtira monster; destroys 1 card when your Shangri-Ira activates an effect.
- **Kashtira Shangri-Ira** — Rank 7 Xyz from two Level 7s. Each time their card is banished face-down, you lock one of their unused zones.

**Visas & Extra Deck** — **Visas Starfrost** Summons itself by destroying one of your own monsters of a different Type and Attribute. With Reichheart (1500 ATK / 2100 DEF) it makes **Vicious Astraloud**, which destroys a monster when Summoned. S:P Little Knight, Accesscode Talker, Chaos Angel and TY-PHON cover the rest.

**Hand traps & going-second cards** — Ash Blossom ×3, Infinite Impermanence ×3, Ghost Ogre ×3, Nibiru ×2, Effect Veiler and Droll & Lock Bird. **Super Polymerization** ×3 with five Fusion targets (including the Four Heavenly Dragons → Starving Venom chain) and **Harpie's Feather Duster**.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text._

### 6.1 Scareclaw core

#### Scareclaw Reichheart — ×3

- Password **82361809** · Effect · DARK · Warrior · Level 4 · ATK 1500 / DEF 2100 · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> You can Special Summon this card (from your hand) to your Main Monster Zone, adjacent to a "Scareclaw" monster you control or in its column. You can only Special Summon "Scareclaw Reichheart" once per turn this way. If this card is Normal or Special Summoned: You can add 1 "Scareclaw" Spell/Trap from your Deck to your hand, then, if 3 or more Defense Position monsters are on the field, you can draw 1 card. You can only use this effect of "Scareclaw Reichheart" once per turn.

**Notes:**
- DARK / **Warrior** / Level 4 / 1500 / 2100 — the 1500/2100 stat line makes it a legal second material for Vicious Astraloud.
- Its on-summon effect searches a "Scareclaw" Spell/Trap — in this list only **Scareclaw Arrival** (Straddle cut in v6.0), so only the first Reichheart search of a game has a target. Primitive Planet Reichphobia is **not** a "Scareclaw" card by name (only YGOPRODeck tags it that way), so Reichheart cannot search it (its searchers in this list are Terraforming and Light-Heart). Draws 1 if 3+ Defense Position monsters are on the field (both sides).
- Reinforcement of the Army can search it (Level 4 Warrior).

#### Scareclaw Acro — ×2

- Password **46877100** · Effect · EARTH · Beast · Level 3 · ATK 0 / DEF 2000 · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> You can Special Summon this card (from your hand) to your Main Monster Zone, adjacent to a "Scareclaw" monster you control or in its column. You can only Special Summon "Scareclaw Acro" once per turn this way. Your "Scareclaw" monsters in the Extra Monster Zone(s) gain 300 ATK for each Defense Position monster you control.

**Notes:**
- Buff applies only to Scareclaw monsters in the **Extra Monster Zone(s)**, +300 per Defense Position monster **you** control.

#### Scareclaw Belone — ×2

- Password **19882096** · Effect · EARTH · Beast · Level 3 · ATK 0 / DEF 1700 · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> You can Special Summon this card (from your hand) to your Main Monster Zone, adjacent to a "Scareclaw" monster you control or in its column. You can only Special Summon "Scareclaw Belone" once per turn this way. If your "Scareclaw" monster in the Extra Monster Zone attacks a Defense Position monster, inflict piercing battle damage to your opponent.

**Notes:**
- Piercing applies only to your Scareclaw in the Extra Monster Zone.

#### Scareclaw Astra — ×2

- Password **83488497** · Effect · EARTH · Beast · Level 3 · ATK 0 / DEF 1300 · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> You can Special Summon this card (from your hand) to your Main Monster Zone, adjacent to a "Scareclaw" monster you control or in its column. You can only Special Summon "Scareclaw Astra" once per turn this way. Your "Scareclaw" monsters in the Extra Monster Zone(s) can attack a number of times each Battle Phase, up to the number of Defense Position "Scareclaw" monsters you control with different names.

**Notes:**
- Extra attacks = number of **differently-named** Defense Position Scareclaw monsters you control — Acro, Belone, Astra, Reichheart and Scareclaw Kashtira (a "Scareclaw" by name) all count once each.

#### Primitive Planet Reichphobia — ×3

- Password **56063182** · **Field Spell** · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> When this card is activated: You can add 1 "Scareclaw" monster or "Visas Starfrost" from your Deck to your hand. Monsters your opponent controls lose 100 ATK/DEF for each Defense Position monster on the field. If 3 or more Defense Position monsters are on the field: You can target 1 card your opponent controls; destroy it. You can only use this effect of "Primitive Planet Reichphobia" once per turn. You can only activate 1 "Primitive Planet Reichphobia" per turn.

**Notes:**
- Field Spell. Activation search hits any Scareclaw monster (incl. Scareclaw Kashtira) **or Visas Starfrost**.
- Destruction needs 3+ Defense Position monsters on the field (either side) — Tri-Heart makes this automatic.
- Searchable by **Terraforming** and Scareclaw Light-Heart.
- Shares your Field Zone with Pressured Planet Wraitsoth — only one of the two can be active on your side at a time.

#### Scareclaw Arrival — ×1

- Password **83558891** · **Normal Spell** · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> Target 1 "Scareclaw" monster or "Visas Starfrost" in your GY; Special Summon it in Defense Position. If a "Scareclaw" Link Monster(s) you control would be destroyed by battle or card effect, you can banish this card from your GY instead. You can only use this effect of "Scareclaw Arrival" once per turn.

**Notes:**
- Revives a Scareclaw or "Visas Starfrost" in Defense Position. Its GY banish protects Scareclaw **Link** Monsters only.

#### Reinforcement of the Army — ×1

- Password **32807846** · **Normal Spell** · TCG release 2003-06-06 · TCG F&L: **Limited**

> Add 1 Level 4 or lower Warrior monster from your Deck to your hand.

**Standing notes (all decks):**
- Adds a Level 4 or lower **Warrior** from Deck. TCG: **Limited**.

### 6.2 Scareclaw Link payoffs

#### Scareclaw Light-Heart — ×2

- Password **53776969** · Link · DARK · Beast-Warrior · Link-1 · ATK 500 · Arrows: Left · TCG release 2022-08-04 · TCG F&L: **Unlimited**

> 1 "Scareclaw" monster or 1 "Visas Starfrost"
> For this card's Link Summon, you can only use monsters in your Main Monster Zone as material. If this card is Link Summoned in the Extra Monster Zone: You can add 1 "Primitive Planet Reichphobia" from your Deck to your hand. If you control "Visas Starfrost": You can Special Summon this card from your GY. You can only use this effect of "Scareclaw Light-Heart" once per Duel.

**Notes:**
- Material: 1 Scareclaw or 1 "Visas Starfrost" **from your Main Monster Zone** only.
- Its GY self-revive (needs you to control "Visas Starfrost") is **once per Duel**.

#### Scareclaw Tri-Heart — ×2

- Password **59120809** · Link · DARK · Beast-Warrior · Link-3 · ATK 3000 · Arrows: Bottom-Left, Bottom, Bottom-Right · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> 3 Effect Monsters
> Must be Link Summoned. All face-up monsters on the field are changed to Defense Position. Unaffected by the activated effects of Defense Position monsters. Once per turn, if this card is in the Extra Monster Zone: You can target 1 Level 3 "Scareclaw" monster in your GY; Special Summon it, and if you do, add 1 "Scareclaw" monster from your Deck to your hand, also you cannot Special Summon monsters for the rest of this turn, except "Scareclaw" monsters.

**Notes:**
- "Must be Link Summoned" — no other way to Special Summon it.
- Unaffected by activated effects of Defense Position monsters — after its own position change, most opposing monsters on the field are in Defense Position.
- Revive/search effect only while in an Extra Monster Zone; locks you to "Scareclaw" Special Summons for the rest of the turn.

### 6.3 Kashtira package

#### Kashtira Fenrir — ×3

- Password **32909498** · Effect · EARTH · Psychic · Level 7 · ATK 2400 / DEF 2400 · TCG release 2022-10-20 · TCG F&L: **Unlimited** (OCG: Forbidden — do not import)

> If you control no monsters, you can Special Summon this card (from your hand). You can only use each of the following effects of "Kashtira Fenrir" once per turn. During your Main Phase: You can add 1 "Kashtira" monster from your Deck to your hand. When this card declares an attack, or if your opponent activates a monster effect (except during the Damage Step): You can target 1 face-up card your opponent controls; banish it, face-down.

**Notes:**
- Empty-field Summon only ("If you control no monsters") — play it before building the board.
- Search hits any "Kashtira" monster: Unicorn, Scareclaw Kashtira, or another Fenrir. Pressured Planet Wraitsoth's activation search finds the same targets.
- With a monster already on your field, Fenrir needs Kashtira Birth (Tribute-free Normal Summon).
- TCG Unlimited; OCG Forbidden.

#### Scareclaw Kashtira — ×1

- Password **78534861** · Effect · EARTH · Psychic · Level 7 · ATK 0 / DEF 2600 · TCG release 2023-02-09 · TCG F&L: **Unlimited**

> During the Main Phase (Quick Effect): You can Special Summon this card from your hand, and if you do, banish 1 "Kashtira" or "Scareclaw" card from your hand or GY. You can only use this effect of "Scareclaw Kashtira" once per turn. This card can attack while in face-up Defense Position. If it does, apply its DEF for damage calculation. If your "Kashtira" or "Scareclaw" monster battles an opponent's monster, that opponent's monster's effects are negated until the end of this turn.

**Notes:**
- Both a "Scareclaw" and a "Kashtira" card by name. Quick-Effect hand Summon during **either** Main Phase; its banish cost-like clause can banish a Kashtira/Scareclaw card from hand **or GY** (Kashtira Birth can later revive a banished non-Xyz Kashtira monster).
- Attacks from Defense Position using DEF 2600.

#### Kashtira Unicorn — ×1

- Password **68304193** · Effect · WIND · Psychic · Level 7 · ATK 2500 / DEF 2100 · TCG release 2022-10-20 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> If you control no monsters, you can Special Summon this card (from your hand). You can only use each of the following effects of "Kashtira Unicorn" once per turn. During your Main Phase: You can add 1 "Kashtira" Spell from your Deck to your hand. When this card declares an attack, or if your opponent activates a monster effect (except during the Damage Step): You can look at your opponent's Extra Deck, and if you do, banish 1 monster from it, face-down.

**Notes:**
- Searches a "Kashtira" Spell — the only one in this list is **Kashtira Birth** (Pressured Planet Wraitsoth is not a "Kashtira" card by name).
- Empty-field Summon only; once Fenrir is on your field it needs Kashtira Birth's Tribute-free Normal Summon.
- Returned in v6.0 (cut in v5.0). OCG Limited, TCG Unlimited.

#### Kashtira Birth — ×1

- Password **69540484** · **Continuous Spell** · TCG release 2022-10-20 · TCG F&L: **Unlimited**

> You can Normal Summon Level 7 monsters without Tributing. During your Main Phase: You can Special Summon 1 of your non-Xyz "Kashtira" monsters that is banished or in your GY. If your opponent activates a Spell Card or effect, and you control a "Kashtira" monster: You can target 3 cards in your opponent's GY; banish them, face-down. You can only use each effect of "Kashtira Birth" once per turn.

**Notes:**
- Returned in v6.0 (cut in v4.0). TCG: not on Konami's 2026-10-19 list (Unlimited). Unicorn's search target.
- Lets you Normal Summon Level 7s without Tributing (Fenrir, Unicorn, Scareclaw Kashtira) — the answer to a late-drawn Fenrir or Unicorn.
- Main Phase: Special Summon a non-Xyz Kashtira from GY **or banishment** — e.g. a Scareclaw Kashtira banished by its own effect cost, or a Fenrir used as Xyz material. **Kashtira Shangri-Ira is a Kashtira Xyz, so Birth cannot revive it** (the v3.0 note said otherwise — corrected, see §18).
- GY banish (once per turn, opponent activates a Spell Card or effect while you control a Kashtira monster): 3 cards in their GY, **face-down** — each such banish also triggers Shangri-Ira's zone lock.
- Continuous Spell: a card you control, so it shuts off hand-activated Infinite Impermanence.

#### Pressured Planet Wraitsoth — ×1

- Password **71832012** · **Field Spell** · TCG release 2023-02-09 · TCG F&L: **Unlimited**

> When this card is activated: You can add 1 "Kashtira" monster from your Deck to your hand. Monsters you control gain 100 ATK/DEF for each different Attribute on the field. If a "Kashtira Shangri-Ira" you control activates an effect (except during the Damage Step): You can target 1 card on the field; destroy it. You can only use this effect of "Pressured Planet Wraitsoth" once per turn. You can only activate 1 "Pressured Planet Wraitsoth" per turn.

**Notes:**
- New in v4.0. **Not a "Kashtira" card by name** (YGOPRODeck tags it "Broken World") — Kashtira Unicorn cannot search it; Terraforming can.
- Activation search: any "Kashtira" monster (Fenrir, Unicorn, Scareclaw Kashtira).
- Your monsters gain 100 ATK/DEF per **different Attribute on the field** (both sides).
- Destroy (once per turn): only when a Kashtira Shangri-Ira **you control** activates an effect.
- Shares your Field Zone with Primitive Planet Reichphobia; only one can be active on your side at a time.

#### Kashtira Shangri-Ira — ×1

- Password **73542331** · Xyz · FIRE · Psychic · Rank 7 · ATK 0 / DEF 3000 · TCG release 2022-10-20 · TCG F&L: **Unlimited**

> 2+ Level 7 monsters
> During each Standby Phase: You can Special Summon 1 "Kashtira" monster from your Deck. You can only use the previous effect of "Kashtira Shangri-Ira" once per turn. Each time a card(s) your opponent owns and possesses is banished face-down (except during the Damage Step): You can choose 1 unused Main Monster Zone or Spell & Trap Zone; it cannot be used while this monster is face-up on the field. If this card on the field would be destroyed by battle or card effect, you can detach 1 material from this card instead.

**Notes:**
- Rank 7, 2+ Level 7 monsters: Kashtira Fenrir, Kashtira Unicorn and Scareclaw Kashtira are all Level 7. Routes: Fenrir (empty-field Summon) + Scareclaw Kashtira (Quick-Effect hand Summon), or Fenrir + a second Level 7 Normal Summoned through Kashtira Birth.
- Zone lock: each time an opponent's card is banished **face-down** — Fenrir's and Unicorn's banish effects and Kashtira Birth's GY banish all qualify — choose 1 unused Main Monster Zone or Spell & Trap Zone; it can't be used while Shangri-Ira is face-up.
- Standby Phase (either player's): Special Summon 1 "Kashtira" monster from the Deck — Fenrir, Unicorn or Scareclaw Kashtira.
- Each activation of its effects (Standby Summon, zone lock) lets an active **Pressured Planet Wraitsoth** destroy 1 card on the field (once per turn).
- Kashtira Birth revives only **non-Xyz** Kashtiras — it cannot bring Shangri-Ira back.
- FIRE Psychic Xyz: not a Scareclaw, so Summon it **before** Tri-Heart's Scareclaw-only lock. New in v3.0 (replaces Chengying).

### 6.4 Field Spell search

#### Terraforming — ×1

- Password **73628505** · **Normal Spell** · TCG release 2005-03-19 · TCG F&L: **Limited**

> Add 1 Field Spell from your Deck to your hand.

**Notes:**
- New in v4.0. Adds Primitive Planet Reichphobia (→ Reichheart → Line A) or Pressured Planet Wraitsoth (→ a Kashtira monster). TCG: **Limited** (Konami list 2026-10-19).

### 6.5 Visas line

#### Visas Starfrost — ×1

- Password **56099748** · Tuner · LIGHT · Warrior · Level 6 · ATK 2100 / DEF 1500 · TCG release 2022-05-14 · TCG F&L: **Unlimited**

> If this card is in your hand: You can target 1 monster you control with a different Type and Attribute than this card; destroy that monster, and if you do, Special Summon this card. You can only use this effect of "Visas Starfrost" once per turn. When this card destroys an opponent's monster by battle: You can make this card gain ATK equal to half the original ATK or DEF of that monster (whichever is higher, your choice if tied).

**Notes:**
- LIGHT / Warrior / Tuner / Level 6 / 2100 / 1500.
- Legal destroy targets in this list: Acro, Belone, Astra (EARTH Beast); Fenrir, Scareclaw Kashtira (EARTH Psychic); Kashtira Unicorn (WIND Psychic); Ash Blossom (FIRE Zombie); Droll & Lock Bird (WIND Spellcaster). Not legal: Reichheart (Warrior); Ghost Ogre & Snow Rabbit, Effect Veiler and Nibiru (LIGHT).
- Only 1 "Visas Starfrost" in the deck since Visas Samsara was cut (v4.0).

#### Vicious Astraloud — ×1

- Password **65815684** · Fusion · DARK · Fairy · Level 8 · ATK 3000 / DEF 3000 · TCG release 2023-05-04 · TCG F&L: **Unlimited**

> "Visas Starfrost" + 1 monster with 1500 ATK/2100 DEF
> Must be Special Summoned (from your Extra Deck) by banishing the above cards from your field and/or GY. Cannot be destroyed by battle. If this card is Special Summoned: You can target 1 other monster on the field; destroy it, and if you do, this card gains ATK equal to half of that monster's original ATK or DEF (whichever is higher).

**Notes:**
- Contact Fusion: banish "Visas Starfrost" + 1 monster with 1500 ATK / 2100 DEF from your **field and/or GY**. Live pair: Visas Starfrost + Scareclaw Reichheart (the only 1500 / 2100 monster since Visas Samsara was cut in v4.0).
- Not a Super Polymerization target.

### 6.6 Super Polymerization package

#### Super Polymerization — ×3

- Password **48130397** · **Quick-Play Spell** · TCG release 2008-01-26 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)

> Discard 1 card; Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from either field as Fusion Material. Neither player can activate cards or effects in response to this card's activation.

**Standing notes (all decks):**
- **Quick-Play Spell with a 1-card discard cost** (password 48130397). Uses monsters on **either** field; neither player can respond to its activation. Not a Normal Spell, not cost-free (both are recorded fabrications in this project).
- Fusion Monsters whose text says they *must be Special Summoned by sending/banishing* the listed cards (contact procedure, "You do not use Polymerization") are **not** legal targets — check §10's automated legality table.
- TCG: Unlimited (OCG Semi-Limited — do not import).

#### Garura, Wings of Resonant Life — ×1

- Password **11765832** · Fusion · DARK · Winged Beast · Level 6 · ATK 1500 / DEF 2400 · TCG release 2022-08-04 · TCG F&L: **Unlimited**

> 2 monsters with the same Type and Attribute, but different names
> Any battle damage your opponent takes from battles involving this card is doubled. If this card is sent to the GY: You can draw 1 card. You can only use this effect of "Garura, Wings of Resonant Life" once per turn.

**Standing notes (all decks):**
- **Fusion** (not Synchro). DARK / Winged Beast / Level 6 / 1500 / 2400. Materials: 2 monsters with the **same Type AND same Attribute** but different names.
- Only two effects: battle damage the opponent takes from battles involving it is doubled; if sent to the GY, draw 1 (once per turn). No battle-protection or recursion clause exists (common fabrication).

#### Mudragon of the Swamp — ×1

- Password **54757758** · Fusion · WATER · Wyrm · Level 4 · ATK 1900 / DEF 1600 · TCG release 2018-08-30 · TCG F&L: **Unlimited**

> 2 monsters with the same Attribute but different Types
> Your opponent cannot target this card, or monsters on the field with the same Attribute as this card, with card effects. Once per turn (Quick Effect): You can declare 1 Attribute; this card becomes that Attribute until the end of this turn.

**Standing notes (all decks):**
- WATER / **Wyrm** / Fusion / Level 4 / 1900 / 1600 (not Sea Serpent, not 500/2000). Materials: same Attribute, **different Types**. Opponent can't target it or monsters with its Attribute; can change its own Attribute once per turn (Quick Effect).

#### Starving Venom Fusion Dragon — ×1

- Password **41209827** · Fusion · DARK · Dragon · Level 8 · ATK 2800 / DEF 2000 · TCG release 2016-11-03 · TCG F&L: **Unlimited**

> 2 DARK monsters on the field, except Tokens
> If this card is Fusion Summoned: You can make this card gain ATK equal to 1 opponent's Special Summoned monster, until the end of this turn. Once per turn: You can target 1 Level 5 or higher monster your opponent controls; until the End Phase, this card's name becomes that monster's original name, and replace this effect with that monster's original effects. If this Fusion Summoned card is destroyed: You can destroy all your opponent's Special Summoned monsters.

**Standing notes (all decks):**
- Password **41209827**. DARK / Dragon / Fusion / Level 8 / ATK 2800 / **DEF 2000**. Materials: **2 DARK monsters on the field, except Tokens** — so only field materials (Super Polymerization / Albaz-type effects), never hand.
- Name collisions: not "Starving Venom Fusion Dragon, Four Heavenly Dragons" (a different 2026 card — **also in this Extra Deck since v7.0**, see its own entry) and not "Supreme King Dragon Starving Venom" (a different, Forbidden card). This card is unrestricted.
- In this build it is also the main **Quick-Effect Fusion target of Four Heavenly Dragons**: Four Heavenly Dragons + the DARK monster it just negated (not a Token) are both DARK monsters on the field.
- On destruction it destroys **all** of the opponent's Special Summoned monsters (if it was Fusion Summoned).

#### Starving Venom Fusion Dragon, Four Heavenly Dragons — ×1

- Password **27118421** · Fusion · DARK · Dragon · Level 8 · ATK 2800 / DEF 2000 · TCG release 2026-11-12 (Magnificent Maestros, MAMS-EN013) · TCG F&L: **Unlimited** (not on Konami's list of 2026-10-19)
- ⚠ recent print (TCG 2026-11-12) — high fabrication risk, re-verify each session

> 2 DARK monsters on the field
> (This card is always treated as a "Predaplant" card.)
> If this card is Special Summoned: You can target 1 other face-up monster on the field; change its ATK to 0, negate its effects, also it becomes DARK. When your opponent activates a card or effect (Quick Effect): You can Fusion Summon 1 DARK Fusion Monster from your Extra Deck using DARK monsters on either field, including this card. You can only use each effect of "Starving Venom Fusion Dragon, Four Heavenly Dragons" once per turn.

**Notes:**
- New in v7.0 (replaces Underworld Goddess of the Closed World). DARK / Dragon / Fusion / Level 8 / 2800 / 2000. Always treated as a "Predaplant" card (no Predaplant support in this build).
- Materials: **2 DARK monsters on the field** — no "except Tokens" clause (unlike Starving Venom Fusion Dragon). Field-only materials, so in this deck it is made with **Super Polymerization**.
- **Your own DARK pairs:** any two of Reichheart, Light-Heart and Tri-Heart (also S:P Little Knight, Accesscode Talker, Chaos Angel or TY-PHON if on the field). One of yours + one DARK monster of theirs also works.
- On Special Summon: target 1 **other** face-up monster on **the field** (theirs, normally); its ATK becomes 0, its effects are negated, and it becomes DARK. The text gives no end point for these changes.
- Quick Effect (when the **opponent** activates a card or effect): Fusion Summon 1 **DARK** Fusion Monster using DARK monsters on either field, **including this card**. Legal targets in this Extra Deck:
  - **Starving Venom Fusion Dragon** — Four Heavenly Dragons + any other DARK non-Token monster (e.g. the one it just made DARK). The main play: a second opposing monster leaves the field as material, without being targeted.
  - **Garura, Wings of Resonant Life** — only with another DARK **Dragon** with a different name (same Type and Attribute).
  - Not Vicious Astraloud (contact Fusion only, and needs Visas Starfrost).
- The Quick-Effect Fusion is not a Special Summon by a Scareclaw, so on **your** turn it is blocked after Tri-Heart's revive lock; on the opponent's turn the lock is over.
- Both effects are once per turn each.

#### Favorite HERO Flame Wingman — ×1

- Password **13243124** · Fusion · WIND · Warrior · Level 6 · ATK 2100 / DEF 1200 · TCG release 2026-09-04 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-09-04) — high fabrication risk, re-verify each session

> 2 monsters with the same Type but different Attributes
> (This card is always treated as an "Elemental HERO" card.)
> When an attack is declared involving this card and a monster with 2200 or more ATK: You can make this card gain 1000 ATK, then you can Special Summon 1 Level 4 or lower monster from your hand in Defense Position. If a monster(s) was destroyed by battle this turn (Quick Effect): You can Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from your hand or field. You can only use each effect of "Favorite HERO Flame Wingman" once per turn.

**Standing notes (all decks):**
- Recent print (TCG 2026-09-04): re-verify each session. WIND / Warrior / Fusion / Level 6 / 2100 / 1200, always treated as "Elemental HERO".
- Materials: 2 monsters with the **same Type but different Attributes**. Its Quick-Effect Fusion Summon (hand/field materials) is live only on a turn when a monster was destroyed by battle.

### 6.7 Generic Main Deck staples

#### Effect Veiler — ×1

- Password **97268402** · Tuner · LIGHT · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-08-07 · TCG F&L: **Unlimited**

> During your opponent's Main Phase (Quick Effect): You can send this card from your hand to the GY, then target 1 Effect Monster your opponent controls; negate the effects of that face-up monster your opponent controls, until the end of this turn.

**Standing notes (all decks):**
- Opponent's Main Phase only. Negates the targeted face-up monster's effects until end of turn; the text negates the monster's effects, not a card activation.
- Returned in v6.0 (cut in v4.0).

#### Ash Blossom & Joyous Spring — ×3

- Password **14558127** · Tuner · FIRE · Zombie · Level 3 · ATK 0 / DEF 1800 · TCG release 2017-05-04 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)

> When a card or effect is activated that includes any of these effects (Quick Effect): You can discard this card; negate that effect.
> ● Add a card from the Deck to the hand.
> ● Special Summon from the Deck.
> ● Send a card from the Deck to the GY.
> You can only use this effect of "Ash Blossom & Joyous Spring" once per turn.

**Standing notes (all decks):**
- Negates the *effect* (not the activation) of a card/effect that adds from Deck to hand, Special Summons from Deck, or sends from Deck to GY. Once per turn.
- TCG: Unlimited. The Semi-Limited status in the data is OCG-only — do not import it.

#### Nibiru, the Primal Being — ×2

- Password **27204311** · Effect · LIGHT · Rock · Level 11 · ATK 3000 / DEF 600 · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> During the Main Phase, if your opponent Normal or Special Summoned 5 or more monsters this turn (Quick Effect): You can Tribute as many face-up monsters on the field as possible, and if you do, Special Summon this card from your hand, then Special Summon 1 "Primal Being Token" (Rock/LIGHT/Level 11/ATK ?/DEF ?) to your opponent's field. (This Token's ATK/DEF become the combined original ATK/DEF of the Tributed monsters.) You can only use this effect of "Nibiru, the Primal Being" once per turn.

**Standing notes (all decks):**
- Needs the opponent to have Normal/Special Summoned 5+ monsters this turn, during the Main Phase. Tributes **as many face-up monsters on the field as possible — yours included**, then gives the opponent a Primal Being Token. LIGHT / Rock / Level 11 / 3000 / 600.
- Returned in v5.0 (2 copies; cut in v4.0). TCG: not on Konami's 2026-10-19 list (Unlimited).

#### Infinite Impermanence — ×3

- Password **10045474** · **Normal Trap** · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> Target 1 face-up monster your opponent controls; negate its effects (until the end of this turn), then, if this card was Set before activation and is on the field at resolution, for the rest of this turn all other Spell/Trap effects in this column are negated. If you control no cards, you can activate this card from your hand.

**Standing notes (all decks):**
- Negates a face-up opponent monster's effects until end of turn. Hand activation only if you control **no cards**.
- Column lock applies only if it was **Set before activation AND is still on the field when it resolves** — hand activation never gives the lock, and the lock also negates **your own** Spell/Trap effects in that column. No ATK/DEF clause, no banish clause (both are common fabrications).

#### Ghost Ogre & Snow Rabbit — ×3

- Password **59438930** · Tuner · LIGHT · Psychic · Level 3 · ATK 0 / DEF 1800 · TCG release 2015-05-14 · TCG F&L: **Unlimited**

> When a monster on the field activates its effect, or when a Spell/Trap that is already face-up on the field activates its effect (Quick Effect): You can send this card from your hand or field to the GY; destroy that card on the field. You can only use this effect of "Ghost Ogre & Snow Rabbit" once per turn.

**Standing notes (all decks):**
- Destroys (does not negate) a monster activating its effect on the field, or an already face-up Spell/Trap activating its effect. Usable from hand or field. Once per turn.

#### Droll & Lock Bird — ×1

- Password **94145021** · Effect · WIND · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-11-06 · TCG F&L: **Limited**

> If a card(s) is added from the Main Deck to your opponent's hand, except during the Draw Phase (Quick Effect): You can send this card from your hand to the GY; for the rest of this turn, cards cannot be added from either player's Main Deck to the hand.

**Standing notes (all decks):**
- Triggers only after a card is added from the Main Deck to the opponent's hand outside the Draw Phase; then locks Main-Deck-to-hand adds for **both** players for the rest of the turn.
- TCG: **Limited** (moved from Semi-Limited on the 2026-10-19 list). WIND / Spellcaster / Level 1 / 0 / 0.
- Returned in v6.0 (cut in v5.0).
- Activating it also stops **your** Deck-to-hand adds (Reichphobia, Light-Heart, Reichheart, Fenrir) for the rest of that turn — fine on their turn, costly on yours.

#### Harpie's Feather Duster — ×1

- Password **18144507** · **Normal Spell** · TCG release 2003-04-15 · TCG F&L: **Limited**

> Destroy all Spell and Trap Cards your opponent controls.

**Notes:**
- New in v4.0. Going-second backrow breaker; non-targeting. Hits Field Spells too (Field Spells are Spell Cards). TCG: **Limited**.

### 6.8 Generic Extra Deck toolbox

#### Super Starslayer TY-PHON - Sky Crisis — ×1

- Password **93039339** · Xyz · DARK · Fiend · Rank 12 · ATK 2900 / DEF 2900 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> 2 Level 12 monsters
> During the turn, or turn after, your opponent Special Summoned 2 or more monsters from the Extra Deck, you can also Xyz Summon this card by using 1 monster you control with the highest ATK (your choice, if tied). (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. Once per turn: You can detach 1 material from this card; return 1 monster from the field to the hand.

**Standing notes (all decks):**
- DARK / **Fiend** / **Xyz** Rank 12 / 2900 / 2900; standard materials **2 Level 12 monsters** (not 3; not a Dragon; not 4000/4000).
- Alternate Xyz Summon: during the turn (or the turn after) the opponent Special Summoned 2+ monsters from the Extra Deck, using **your single highest-ATK monster**; then you can't Normal/Special Summon the rest of that turn.
- While this Xyz-Summoned card is face-up, **neither player** can activate effects of monsters with 3000+ ATK — that includes your own 3000+ ATK monsters. It does not stop Extra Deck summons; it only reacts to them. Detach 1: return 1 monster to the hand (once per turn).

#### S:P Little Knight — ×1

- Password **29301450** · Link · DARK · Warrior · Link-2 · ATK 1600 · Arrows: Left, Right · TCG release 2023-10-19 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> 2 Effect Monsters
> If this card is Link Summoned using a Fusion, Synchro, Xyz, or Link Monster as material: You can target 1 card on the field or in either GY; banish it, also your monsters cannot attack directly this turn. When your opponent activates a card or effect (Quick Effect): You can target 2 face-up monsters on the field, including a monster you control; banish both until the End Phase. You can only use each effect of "S:P Little Knight" once per turn.

**Standing notes (all decks):**
- DARK / Warrior / Link-2 / ATK 1600 / Arrows **Left, Right**; materials **2 Effect Monsters** (not Tuner + non-Tuner).
- On-summon banish (1 card on the field **or in either GY**) only if Link Summoned using a Fusion/Synchro/Xyz/Link Monster; your monsters then can't attack directly that turn. Quick Effect when the opponent activates something: banish 2 face-up monsters (one must be yours) until the End Phase. Each once per turn. TCG Unlimited (OCG Limited — do not import).

#### Accesscode Talker — ×1

- Password **86066372** · Link · DARK · Cyberse · Link-4 · ATK 2300 · Arrows: Top, Left, Right, Bottom · TCG release 2020-04-30 · TCG F&L: **Unlimited**

> 2+ Effect Monsters
> Your opponent cannot activate cards or effects in response to this card's effect activations. If this card is Link Summoned: You can target 1 Link Monster that was used as material for its Link Summon; this card gains ATK equal to that monster's Link Rating x 1000. You can banish 1 Link Monster from your field or GY; destroy 1 card your opponent controls, also for the rest of this turn, you cannot banish monsters with that same Attribute to activate this effect of "Accesscode Talker".

**Standing notes (all decks):**
- DARK / Cyberse / Link-4 / ATK 2300; materials **2+ Effect Monsters**. Opponent can't respond to its effect activations. On Link Summon gains Link Rating × 1000 of 1 Link material. Banish 1 Link Monster from field or GY to destroy 1 opponent's card (can't reuse the same Attribute that turn). **No Equip-stacking effect exists on this card** (common fabrication).

#### Chaos Angel — ×1

- Password **22850702** · Synchro · DARK · Fiend · Level 10 · ATK 3500 / DEF 2800 · TCG release 2023-05-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters
> For this card's Synchro Summon, you can treat 1 LIGHT or DARK monster you control as a Tuner. If this card is Special Summoned: You can target 1 card on the field; banish it. This card gains these effects based on the original Attributes of materials used for its Synchro Summon.
> ● LIGHT: Synchro Monsters you control are unaffected by monster effects activated by your opponent.
> ● DARK: Monsters you control cannot be destroyed by battle.

**Standing notes (all decks):**
- DARK / **Fiend** / Synchro Level 10 / 3500 / 2800. 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters; you may treat 1 LIGHT or DARK monster you control as a Tuner for its Synchro Summon. On Special Summon banish 1 card on the field. Gains protections from the original Attributes of its materials (LIGHT: your Synchros unaffected by opponent's activated monster effects; DARK: your monsters can't be destroyed by battle).

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Column rule.** A Scareclaw Link in an Extra Monster Zone (Light-Heart, Tri-Heart) lets you place self-Summoning Scareclaws in the Main Monster Zone of that column; each placed Scareclaw then opens its neighbors.
- **Defense-Position count** (Reichphobia, Reichheart draw) counts monsters on **both** fields. Tri-Heart's position change usually satisfies it on its own.
- **Tri-Heart material** is "3 Effect Monsters" — any Scareclaw, Kashtira or hand trap on the field qualifies; Tokens do not.
- **Tri-Heart lock**: after its GY revive + Deck search you can only Special Summon "Scareclaw" monsters — Super Polymerization Fusions (Four Heavenly Dragons included), Accesscode Talker, S:P Little Knight, Chaos Angel and Kashtira Shangri-Ira must come first. The lock lasts only for the rest of **your** turn, so Four Heavenly Dragons' Quick-Effect Fusion is live again on the opponent's turn.
- **Kashtira Fenrir/Unicorn** need an empty field to Special Summon themselves; Kashtira Birth instead lets you Normal Summon them without Tributes on a crowded field. Shangri-Ira's Standby effect can also Summon one from the Deck.
- **Kashtira Birth's revive is non-Xyz only** — Shangri-Ira can't be revived; a Fenrir/Unicorn used as its material can.
- **Nibiru** (Main Phase, opponent has Normal/Special Summoned 5+ monsters this turn) Tributes as many face-up monsters on the field as possible, **yours included**, then gives the opponent a Primal Being Token. It is a going-second / opponent's-turn card; on your own turn it would wipe your Tri-Heart board.
- **Super Polymerization in-deck pairs** (Type/Attribute read on the field): Garura — Acro + Belone (EARTH Beast, different names); Mudragon — Acro + Fenrir (EARTH, Beast vs Psychic); Starving Venom — Reichheart + another DARK on the field (often an opponent's); Four Heavenly Dragons — any two of Reichheart, Light-Heart and Tri-Heart, or one of them + a DARK monster of theirs; Flame Wingman — Fenrir (EARTH Psychic) + Unicorn (WIND Psychic), or Reichheart (DARK Warrior) + Visas Starfrost (LIGHT Warrior).
- **Chaos Angel** (Level 10) can treat 1 LIGHT or DARK monster as a Tuner: Visas Starfrost (6, LIGHT) + Reichheart (4, DARK) = 10.
- **Kashtira Shangri-Ira** (Rank 7) takes any 2 of Fenrir, Unicorn and Scareclaw Kashtira (all Level 7). Fenrir Special Summons itself on an empty field; Scareclaw Kashtira then Summons itself from your hand as a Quick Effect, or Kashtira Birth gives the second Level 7 a Tribute-free Normal Summon. Unicorn cannot Special Summon itself once Fenrir is on the field.
- **Pressured Planet Wraitsoth + Shangri-Ira**: each time Shangri-Ira activates an effect (Standby Summon, zone lock), an active Wraitsoth can destroy 1 card on the field (once per turn). Wraitsoth and Reichphobia share your Field Zone, so you run one or the other at a time.
- **Accesscode Talker** off Tri-Heart material gains 3000 (Link-3 × 1000).
- **Four Heavenly Dragons chain.** Super Polymerization → Four Heavenly Dragons; its Special Summon effect targets 1 opposing monster: ATK 0, effects negated, now DARK. When the opponent next activates a card or effect, its Quick Effect Fusion Summons Starving Venom Fusion Dragon using Four Heavenly Dragons + that monster (both DARK, neither a Token) — a second removal that doesn't target. Starving Venom's own on-Fusion ATK gain and Level 5+ copy then apply as normal.
- **Four Heavenly Dragons vs Tokens**: its own materials allow Tokens (no exclusion), but Starving Venom's don't — a negated Token can't be the second Starving Venom material.
- **Primitive Planet Reichphobia is not a "Scareclaw" card** (no "Scareclaw" in its name). Its searchers in this list are Scareclaw Light-Heart and Terraforming.
- **Reichheart's search** has one target (Scareclaw Arrival). Arrival is the line's revive step, so the first Reichheart should always fetch it; later Reichhearts are bodies only.
- **Droll & Lock Bird** locks Deck-to-hand adds for **both** players for the rest of the turn — use it on their turn; on yours it would stop your own Reichphobia/Light-Heart/Fenrir searches.
- **Kashtira Birth and Infinite Impermanence**: a face-up Birth (or a Field Spell) means you control a card, so Imperm can't be activated from the hand.
- **Scareclaw Light-Heart's search** only fires if it is Link Summoned into the Extra Monster Zone, not if it lands in a Main Monster Zone (e.g. via a Link arrow).
- **Reichphobia's destroy effect** counts Defense Position monsters on both sides of the field, and Tri-Heart puts their monsters in Defense too.

---

## 8. Game plans & sample lines

### Game plan

**One-line pitch:** An attack deck built around Defense Position. **Scareclaw Tri-Heart** turns every face-up monster on the field to Defense Position and ignores the effects of Defense Position monsters. Your small Scareclaws then give it more ATK, extra attacks and piercing damage. The **Kashtira** monsters add free Level 7s that banish cards face-down.

**Going first:** One Reichheart (or Reichphobia, Terraforming, Reinforcement of the Army) becomes **Tri-Heart** with two Scareclaws and the Field Spell Reichphobia. If you also open Fenrir, Summon it first. Their monsters arrive in Defense Position and can't affect Tri-Heart.

**Going second:** Nibiru, Veiler and Droll on their turn; then Super Polymerization (into Four Heavenly Dragons when two DARK monsters are on the field), Harpie's Feather Duster and Infinite Impermanence open the way. Build the same board, destroy 1 card with Reichphobia, then Tri-Heart attacks up to three times with piercing damage.

**How it wins:** Tri-Heart at 3600 to 3900 ATK attacking once for each different Scareclaw you control in Defense Position, with Belone making every attack pierce.

**Best opening cards:**

- **Scareclaw Reichheart** ×3 — The one-card combo. Normal Summon it to add Scareclaw Arrival, then Link it into Light-Heart.
- **Primitive Planet Reichphobia** ×3 — Field Spell. Adds Reichheart (or any Scareclaw monster or Visas Starfrost) when activated.
- **Terraforming** — reaches Reichphobia, so it plays as a fourth Reichphobia.
- **Kashtira Fenrir** ×3 / **Kashtira Unicorn** — Special Summon themselves while you control no monsters. Fenrir adds another Kashtira, Unicorn adds Kashtira Birth. Play them before anything else.
- **Super Polymerization** ×3 — Going second: fuses away two of their monsters with no response. Into Four Heavenly Dragons it removes a third later in the turn.

**What stops the plan:**

- **The first Scareclaw.** Acro, Belone, Astra and Reichheart only Summon themselves next to, or in the column of, a Scareclaw you already control. If Reichheart or Light-Heart is stopped, the rest stay in your hand.
- **Tri-Heart's lock.** After its revive effect you can only Special Summon Scareclaw monsters that turn. Use Super Polymerization, S:P Little Knight, Shangri-Ira or Visas plays before it.
- **Fenrir and Unicorn need an empty field.** Drawn late, they need Kashtira Birth, which lets you Normal Summon Level 7s without Tributing.
- **One Arrival.** Reichheart's only search target is Scareclaw Arrival; if it's already gone, Reichheart searches nothing.

_Updated 2026-12-07 for the v7.0 list. Lines re-checked against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested — practise them before relying on them._

### Line A — Reichheart into Tri-Heart

**What this combo is about:** A full board from one card. Reichheart finds the Spell Arrival and becomes Light-Heart, which finds the Field Spell. Reichphobia adds Acro, Arrival brings Reichheart back, and the three monsters Link into Tri-Heart. Tri-Heart then revives Acro and adds Astra.

**Starting hand:** Scareclaw Reichheart · **Normal Summon:** Scareclaw Reichheart

1. **Normal Summon Reichheart.** It adds Scareclaw Arrival from your Deck.
2. **Link Summon Light-Heart** to the Extra Monster Zone using Reichheart. It adds Primitive Planet Reichphobia.
3. **Activate Reichphobia**: add Scareclaw Acro from your Deck.
4. Activate Arrival: **Special Summon Reichheart** from your GY in Defense Position.
5. **Special Summon Acro** from your hand to the zone below Light-Heart or next to Reichheart.
6. **Link Summon Tri-Heart** to the Extra Monster Zone using Light-Heart + Reichheart + Acro. Every face-up monster becomes Defense Position.
7. Tri-Heart's effect: **Special Summon Acro** from your GY and add Scareclaw Astra. You can only Special Summon Scareclaws for the rest of the turn.
8. **Special Summon Astra** from your hand next to Acro.

**End board:** Tri-Heart (3600 ATK) + Acro + Astra + Reichphobia, and you still hold your other 4 cards. Anything they Summon face-up goes to Defense Position, and Tri-Heart ignores those monsters' activated effects. Their monsters lose 100 ATK/DEF per Defense Position monster.

**Key rules:**

- Reichphobia (adds Reichheart), Reinforcement of the Army and Terraforming (adds Reichphobia) all start the same line.
- If Light-Heart adds a Reichphobia while one is already active, the second can't be activated that turn ("1 per turn") — plan which copy you activate.
- Reichheart's search is once per turn, so the copy Arrival brings back doesn't search again.
- Make any non-Scareclaw Extra Deck monster before step 7.

### Line B — Fenrir first

**What this combo is about:** Kashtira Fenrir Summons itself only while you control no monsters, so it comes before the Scareclaws. It adds Scareclaw Kashtira, a monster you keep in hand and Summon as a Quick Effect on their turn. Then Line A goes ahead as normal. Fenrir doesn't restrict it.

**Starting hand:** Kashtira Fenrir, Scareclaw Reichheart · **Normal Summon:** Scareclaw Reichheart

1. You control no monsters: **Special Summon Kashtira Fenrir** from your hand.
2. Fenrir's effect: **add Scareclaw Kashtira** from your Deck.
3. Play Line A with Reichheart, ending on **Tri-Heart** + Acro + Astra. Fenrir moves to Defense Position but keeps its effects.
4. Their Main Phase: **Special Summon Scareclaw Kashtira** from your hand (Quick Effect), then banish 1 Scareclaw card from your GY.
5. When they activate a monster effect, Fenrir **banishes 1 face-up card they control, face-down**.

**End board:** Tri-Heart + Fenrir + Acro + Astra, with Scareclaw Kashtira arriving on their turn. Any monster that battles your Scareclaw or Kashtira monsters has its effects negated for the turn.

**Key rules:**

- Don't add Kashtira Unicorn in step 2 unless you have Kashtira Birth. It can't Summon itself while Fenrir is on your field.
- Fenrir counts as a Defense Position monster for Acro's ATK boost and Reichphobia.
- Two Level 7s (Fenrir + Scareclaw Kashtira Summoned during your Main Phase, or a Birth Normal Summon) can overlay into Kashtira Shangri-Ira — do it before Tri-Heart's lock.

### Line C — Tri-Heart attack (going second)

**What this combo is about:** The same board, used to win the turn you build it. With three different Scareclaws in Defense Position, Tri-Heart attacks three times. Acro gives it 300 ATK for each of your Defense Position monsters, and Belone makes its attacks pierce. Tri-Heart has already turned their monsters to Defense Position, so they have no ATK to hit back with.

**Starting hand:** Scareclaw Reichheart, Scareclaw Belone · **Normal Summon:** Scareclaw Reichheart

1. Play Line A: **Tri-Heart** in the Extra Monster Zone with Acro and Astra in Defense Position.
2. **Special Summon Belone** from your hand next to a Scareclaw. It is a Scareclaw, so Tri-Heart's lock allows it.
3. 3 or more Defense Position monsters are on the field: Reichphobia **destroys 1 card they control**.
4. **Attack with Tri-Heart**: 3000 + 900 from Acro = 3900 ATK, up to 3 attacks (Acro, Astra and Belone are three names).
5. Each attack into a Defense Position monster **pierces** because of Belone. When their monsters run out, it attacks directly.

**End board:** Three attacks at 3900 ATK. Their monsters are in Defense Position and have lost 100 DEF for every Defense Position monster on the field, so most of each attack goes through as damage.

**Key rules:**

- Use Harpie's Feather Duster, Super Polymerization and Infinite Impermanence before you start. A negated Reichheart ends the turn.
- Astra counts different **names**: two Acros are still one attack.
- Reichphobia's destroy is once per turn.

### Going second — Super Polymerization & Four Heavenly Dragons

**What this combo is about:** **Super Polymerization** is a Quick-Play Spell: discard 1 card, then Fusion Summon using monsters from **either** field. Neither player can respond to it. Two of their best monsters (or one of theirs and one of yours) become one Fusion Monster on your side. The materials are sent to the GY without being targeted or destroyed, so their protection doesn't help. Pick the Fusion by what the two monsters share:

- **Two DARK monsters, and you want two removals:** Starving Venom Fusion Dragon, Four Heavenly Dragons (Tokens allowed). See the chain below.
- **Two DARK monsters (no Tokens):** Starving Venom Fusion Dragon. Gains the ATK of one of their Special Summoned monsters this turn, and can copy the name and effects of a Level 5+ monster they control. **Your own:** Reichheart, Light-Heart and Tri-Heart are all DARK.
- **Same Type and same Attribute:** Garura, Wings of Resonant Life. Any 2 monsters with different names. Garura doubles the battle damage it deals and draws you 1 card when it goes to the GY. **Your own pair:** two different Level 3 Scareclaws (EARTH Beasts), or Fenrir + Scareclaw Kashtira (EARTH Psychics).
- **Same Attribute, different Types:** Mudragon of the Swamp. Your opponent can't target Mudragon, or any monster sharing its Attribute, with card effects. **Your own pair:** a Level 3 Scareclaw (Beast) + Fenrir (Psychic), both EARTH.
- **Same Type, different Attributes:** Favorite HERO Flame Wingman. Gains 1000 ATK when it battles a monster with 2200+ ATK, and can Fusion Summon again after a monster is destroyed by battle. **Your own pair:** Reichheart (DARK) + Visas Starfrost (LIGHT), both Warrior.

**The Four Heavenly Dragons chain:**

1. Activate **Super Polymerization** (discard 1) using two DARK monsters on the field — one of theirs + Reichheart/Light-Heart/Tri-Heart, two of theirs, or two of yours.
2. **Fusion Summon Four Heavenly Dragons.** Its Special Summon effect: target 1 other face-up monster they control — ATK 0, effects negated, it becomes DARK.
3. When they next activate a card or effect: its **Quick Effect Fusion Summons Starving Venom Fusion Dragon** using Four Heavenly Dragons + the monster you turned DARK. That monster leaves their field as material.

**End result:** up to three of their monsters gone or neutralized from one Super Polymerization — two as material (Super Polymerization, then the Quick-Effect Fusion) plus one negated at 0 ATK — and Starving Venom on your field.

**Going first:** Set Super Polymerization. On their turn, with two of Reichheart, Light-Heart and Tri-Heart on your field, make Four Heavenly Dragons in the middle of their combo (they can't respond to Super Polymerization) and negate their best monster. Using Tri-Heart as material costs you your board, so prefer Reichheart + Light-Heart.

**Key rules:**

- You choose the Fusion when Super Polymerization resolves, so check each monster's Type and Attribute before you activate it.
- On your turn, use Super Polymerization before Tri-Heart's revive effect: that lock stops non-Scareclaw Special Summons, Fusions included. Four Heavenly Dragons' Quick-Effect Fusion is normally used on **their** turn, when the lock is over.
- Four Heavenly Dragons' Quick Effect only triggers when the **opponent** activates a card or effect.
- You can also Set Super Polymerization and activate it on your opponent's turn, in the middle of their combo.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Super Starslayer TY-PHON - Sky Crisis | (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. |
| Super Starslayer TY-PHON - Sky Crisis | While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. |
| Scareclaw Tri-Heart | Special Summon it, and if you do, add 1 "Scareclaw" monster from your Deck to your hand, also you cannot Special Summon monsters for the rest of this turn, except "Scareclaw" monsters. |
| Droll & Lock Bird | for the rest of this turn, cards cannot be added from either player's Main Deck to the hand. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 55 cards in this build. **String matching only** — §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "Scareclaw" | Scareclaw Acro, Scareclaw Belone, Scareclaw Astra, Scareclaw Kashtira, Scareclaw Reichheart, Primitive Planet Reichphobia, Scareclaw Arrival, Scareclaw Tri-Heart, Scareclaw Light-Heart | name-string match — 15 copies across 8 cards: Scareclaw Acro, Scareclaw Belone, Scareclaw Astra, Scareclaw Kashtira, Scareclaw Reichheart, Scareclaw Arrival, Scareclaw Tri-Heart, Scareclaw Light-Heart. ⚠ Reichheart's "Scareclaw" Spell/Trap search: **1 copy** (Scareclaw Arrival). |
| "Kashtira" | Scareclaw Kashtira, Kashtira Fenrir, Kashtira Unicorn, Kashtira Birth, Kashtira Shangri-Ira, Pressured Planet Wraitsoth | name-string match — 7 copies across 5 cards: Scareclaw Kashtira, Kashtira Fenrir, Kashtira Unicorn, Kashtira Birth (the only "Kashtira" Spell — Unicorn's search target), Kashtira Shangri-Ira (Xyz — not a Kashtira Birth revive target) |
| "Kashtira Shangri-Ira" | Pressured Planet Wraitsoth | live — exact card: Kashtira Shangri-Ira ×1 (Extra Deck) |
| "Visas Starfrost" | Primitive Planet Reichphobia, Scareclaw Arrival, Vicious Astraloud, Scareclaw Light-Heart | live — exact card: Visas Starfrost ×1 |
| "Primitive Planet Reichphobia" | Scareclaw Light-Heart | live — exact card: Primitive Planet Reichphobia ×3 |
| "Pressured Planet Wraitsoth" | Pressured Planet Wraitsoth (self, once-per-turn clauses) | live — exact card ×1 |
| "Predaplant" | Starving Venom Fusion Dragon, Four Heavenly Dragons (treated-as clause) | no other Predaplant card in this list — the clause has no effect here |
| "Starving Venom Fusion Dragon, Four Heavenly Dragons" | Starving Venom Fusion Dragon, Four Heavenly Dragons (self, once-per-turn clause) | live — exact card ×1 (Extra Deck) |
| Field Spell (unquoted card type) | Terraforming | 4 copies across 2 cards: Primitive Planet Reichphobia ×3, Pressured Planet Wraitsoth ×1 |

### Fusion Monster summon-legality check (automated)

| Fusion Monster | Materials (verbatim) | Fusion-Summon legality |
|---|---|---|
| Vicious Astraloud | "Visas Starfrost" + 1 monster with 1500 ATK/2100 DEF | ❌ Contact/alternate procedure only — NOT a legal target for Fusion Summon effects (Super Polymerization, Albaz, etc.) |
| Favorite HERO Flame Wingman | 2 monsters with the same Type but different Attributes | ✅ Fusion Summon legal (no summon restriction) |
| Garura, Wings of Resonant Life | 2 monsters with the same Type and Attribute, but different names | ✅ Fusion Summon legal (no summon restriction) |
| Mudragon of the Swamp | 2 monsters with the same Attribute but different Types | ✅ Fusion Summon legal (no summon restriction) |
| Starving Venom Fusion Dragon | 2 DARK monsters on the field, except Tokens | ✅ Fusion Summon legal (no summon restriction) |
| Starving Venom Fusion Dragon, Four Heavenly Dragons | 2 DARK monsters on the field | ✅ Fusion Summon legal (no summon restriction) |

---

## 11. Strengths

- Reichheart, Reichphobia, Reinforcement of the Army and Terraforming are all one-card routes into Tri-Heart (8 copies plus Light-Heart's Reichphobia search); with Fenrir/Unicorn/Birth the site model counts 21 one-card starters (1.7% brick).
- Tri-Heart ignores the effects of almost every monster, because it puts them in Defense Position.
- Kashtira is a second opening that doesn't use the Normal Summon.
- 17 hand traps and breakers (Ash ×3, Imperm ×3, Ogre ×3, Nibiru ×2, Veiler, Droll, Super Polymerization ×3, Harpie's Feather Duster).
- Super Polymerization into Four Heavenly Dragons chains into Starving Venom: one card can take two monsters as material and negate another, and it works going first too, from two of your own DARK Scareclaws.

## 12. Weaknesses

- If the first Scareclaw is stopped, the rest of the hand can't Summon itself.
- Tri-Heart's revive effect locks you to Scareclaws for the turn.
- Fenrir and Unicorn are weak draws once you already control a monster unless you also have Kashtira Birth.
- Reichheart has a single search target (Scareclaw Arrival).
- Nibiru also Tributes your own monsters, so it is only live on the opponent's turn or going second.
- Light-Heart's revival from the GY works once per Duel.

## 13. Matchup notes

- Extra-Deck combo: Kashtira banishes, Nibiru ×2 and Super Polymerization (with the Four Heavenly Dragons chain) remove key pieces; Veiler and Imperm stop key monster effects; Tri-Heart ignores Defense-Position activated effects.
- GY decks: S:P Little Knight can banish from either GY. (Underworld Goddess, which negated GY Special Summons, was cut in v7.0.) Kashtira Birth's GY banish punishes Spell activations. Droll stops search-heavy turns. (Ghost Belle was cut in v3.0.)
- Spell & Trap heavy decks: Harpie's Feather Duster clears backrow and Field Spells; Ghost Ogre ×3 destroys a face-up Spell/Trap that activates its effect.
- Board-wipe heavy decks: Scareclaw Arrival and Light-Heart's once-per-Duel revive rebuild.

---

## 14. Common AI misconceptions — master list

1. Scareclaws can be Special Summoned to any zone — FALSE: adjacent to a Scareclaw you control or in its column only.
2. Visas Starfrost can destroy Reichheart to Summon itself — FALSE: Reichheart is a Warrior (same Type).
3. Vicious Astraloud can be made with Super Polymerization — FALSE: contact Fusion (banish from field/GY).
4. Kashtira Fenrir is Forbidden — FALSE in TCG (OCG only).
5. Scareclaw Light-Heart's revive is once per turn — FALSE: once per Duel.
6. Reichheart can search Primitive Planet Reichphobia — FALSE: Reichphobia is not a "Scareclaw" card by name; in v6.0 Reichheart only finds Scareclaw Arrival.
7. Tri-Heart only changes the opponent's monsters to Defense — FALSE: all face-up monsters on the field.
8. Super Polymerization is a Normal Spell with no cost — FALSE: Quick-Play, discard 1.
9. Kashtira Unicorn can search Pressured Planet Wraitsoth — FALSE: Wraitsoth is not a "Kashtira" card by name (YGOPRODeck tags it "Broken World"); Unicorn's only target is Kashtira Birth.
10. Kashtira Birth can revive Kashtira Shangri-Ira — FALSE: Birth revives **non-Xyz** Kashtira monsters only.
11. Terraforming / Harpie's Feather Duster / Droll & Lock Bird are Unlimited — FALSE: all three are **Limited** in TCG (list of 2026-10-19).
12. Nibiru only Tributes the opponent's monsters — FALSE: as many face-up monsters on the field as possible, yours included.
13. Starving Venom Fusion Dragon, Four Heavenly Dragons has the same materials and effects as Starving Venom Fusion Dragon — FALSE: different card (password 27118421), materials "2 DARK monsters on the field" with no Token exclusion, and its own two effects (negate/ATK 0/make DARK; Quick-Effect DARK Fusion).
14. Four Heavenly Dragons' Quick Effect can be used whenever you like — FALSE: only when the **opponent** activates a card or effect, once per turn.
15. Four Heavenly Dragons can Fusion Summon Vicious Astraloud — FALSE: Astraloud is a contact Fusion and needs Visas Starfrost.

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Scareclaw Reichheart | 3 | Unlimited | 3 | ✅ | Unlimited |
| Scareclaw Astra | 2 | Unlimited | 3 | ✅ | Unlimited |
| Scareclaw Acro | 2 | Unlimited | 3 | ✅ | Unlimited |
| Scareclaw Belone | 2 | Unlimited | 3 | ✅ | Unlimited |
| Scareclaw Kashtira | 1 | Unlimited | 3 | ✅ | Unlimited |
| Visas Starfrost | 1 | Unlimited | 3 | ✅ | Unlimited |
| Kashtira Fenrir | 3 | Unlimited | 3 | ✅ | Forbidden |
| Kashtira Unicorn | 1 | Unlimited | 3 | ✅ | Limited |
| Ash Blossom & Joyous Spring | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Nibiru, the Primal Being | 2 | Unlimited | 3 | ✅ | Unlimited |
| Ghost Ogre & Snow Rabbit | 3 | Unlimited | 3 | ✅ | Unlimited |
| Effect Veiler | 1 | Unlimited | 3 | ✅ | Unlimited |
| Droll & Lock Bird | 1 | **Limited** | 1 | ✅ | Limited |
| Primitive Planet Reichphobia | 3 | Unlimited | 3 | ✅ | Unlimited |
| Pressured Planet Wraitsoth | 1 | Unlimited | 3 | ✅ | Unlimited |
| Terraforming | 1 | **Limited** | 1 | ✅ | Limited |
| Kashtira Birth | 1 | Unlimited | 3 | ✅ | Unlimited |
| Reinforcement of the Army | 1 | **Limited** | 1 | ✅ | Limited |
| Harpie's Feather Duster | 1 | **Limited** | 1 | ✅ | Limited |
| Scareclaw Arrival | 1 | Unlimited | 3 | ✅ | Unlimited |
| Super Polymerization | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Infinite Impermanence | 3 | Unlimited | 3 | ✅ | Unlimited |
| Scareclaw Tri-Heart | 2 | Unlimited | 3 | ✅ | Unlimited |
| Scareclaw Light-Heart | 2 | Unlimited | 3 | ✅ | Unlimited |
| Kashtira Shangri-Ira | 1 | Unlimited | 3 | ✅ | Unlimited |
| S:P Little Knight | 1 | Unlimited | 3 | ✅ | Limited |
| Accesscode Talker | 1 | Unlimited | 3 | ✅ | Unlimited |
| Chaos Angel | 1 | Unlimited | 3 | ✅ | Unlimited |
| Super Starslayer TY-PHON - Sky Crisis | 1 | Unlimited | 3 | ✅ | Unlimited |
| Starving Venom Fusion Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Starving Venom Fusion Dragon, Four Heavenly Dragons | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mudragon of the Swamp | 1 | Unlimited | 3 | ✅ | Unlimited |
| Garura, Wings of Resonant Life | 1 | Unlimited | 3 | ✅ | Unlimited |
| Vicious Astraloud | 1 | Unlimited | 3 | ✅ | Unlimited |
| Favorite HERO Flame Wingman | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Scareclaw Reichheart | 82361809 | Effect | DARK | Warrior | 4 | 1500 | 2100 |
| Scareclaw Astra | 83488497 | Effect | EARTH | Beast | 3 | 0 | 1300 |
| Scareclaw Acro | 46877100 | Effect | EARTH | Beast | 3 | 0 | 2000 |
| Scareclaw Belone | 19882096 | Effect | EARTH | Beast | 3 | 0 | 1700 |
| Scareclaw Kashtira | 78534861 | Effect | EARTH | Psychic | 7 | 0 | 2600 |
| Visas Starfrost | 56099748 | Tuner | LIGHT | Warrior | 6 | 2100 | 1500 |
| Kashtira Fenrir | 32909498 | Effect | EARTH | Psychic | 7 | 2400 | 2400 |
| Kashtira Unicorn | 68304193 | Effect | WIND | Psychic | 7 | 2500 | 2100 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner | FIRE | Zombie | 3 | 0 | 1800 |
| Nibiru, the Primal Being | 27204311 | Effect | LIGHT | Rock | 11 | 3000 | 600 |
| Ghost Ogre & Snow Rabbit | 59438930 | Tuner | LIGHT | Psychic | 3 | 0 | 1800 |
| Effect Veiler | 97268402 | Tuner | LIGHT | Spellcaster | 1 | 0 | 0 |
| Droll & Lock Bird | 94145021 | Effect | WIND | Spellcaster | 1 | 0 | 0 |
| Scareclaw Tri-Heart | 59120809 | Link | DARK | Beast-Warrior | Link-3 | 3000 | — |
| Scareclaw Light-Heart | 53776969 | Link | DARK | Beast-Warrior | Link-1 | 500 | — |
| Kashtira Shangri-Ira | 73542331 | Xyz | FIRE | Psychic | Rank 7 | 0 | 3000 |
| S:P Little Knight | 29301450 | Link | DARK | Warrior | Link-2 | 1600 | — |
| Accesscode Talker | 86066372 | Link | DARK | Cyberse | Link-4 | 2300 | — |
| Chaos Angel | 22850702 | Synchro | DARK | Fiend | 10 | 3500 | 2800 |
| Super Starslayer TY-PHON - Sky Crisis | 93039339 | Xyz | DARK | Fiend | Rank 12 | 2900 | 2900 |
| Starving Venom Fusion Dragon | 41209827 | Fusion | DARK | Dragon | 8 | 2800 | 2000 |
| Starving Venom Fusion Dragon, Four Heavenly Dragons | 27118421 | Fusion | DARK | Dragon | 8 | 2800 | 2000 |
| Mudragon of the Swamp | 54757758 | Fusion | WATER | Wyrm | 4 | 1900 | 1600 |
| Garura, Wings of Resonant Life | 11765832 | Fusion | DARK | Winged Beast | 6 | 1500 | 2400 |
| Vicious Astraloud | 65815684 | Fusion | DARK | Fairy | 8 | 3000 | 3000 |
| Favorite HERO Flame Wingman | 13243124 | Fusion | WIND | Warrior | 6 | 2100 | 1200 |

| Spell / Trap | Password | Type |
|---|---|---|
| Primitive Planet Reichphobia | 56063182 | Field Spell |
| Pressured Planet Wraitsoth | 71832012 | Field Spell |
| Terraforming | 73628505 | Normal Spell |
| Kashtira Birth | 69540484 | Continuous Spell |
| Reinforcement of the Army | 32807846 | Normal Spell |
| Harpie's Feather Duster | 18144507 | Normal Spell |
| Scareclaw Arrival | 83558891 | Normal Spell |
| Super Polymerization | 48130397 | Quick-Play Spell |
| Infinite Impermanence | 10045474 | Normal Trap |

---

## 17. NOT IN THIS BUILD registry

#### Underworld Goddess of the Closed World — cut in v7.0 (was ×1, Extra)

- Password **98127546** · Link · LIGHT · Fiend · Link-5 · ATK 3000 · Arrows: Top, Top-Right, Right, Bottom, Bottom-Right · TCG release 2021-02-04 · TCG F&L: **Unlimited**

> 4+ Effect Monsters
> You can also use 1 monster your opponent controls as material to Link Summon this card. If this card is Link Summoned: You can negate the effects of all face-up monsters your opponent currently controls. This Link Summoned card is unaffected by your opponent's activated effects, unless they target this card. Once per turn, when your opponent activates a card or effect that Special Summons a monster(s) from the GY (Quick Effect): You can negate the activation.

- Cut for Starving Venom Fusion Dragon, Four Heavenly Dragons. It was a removal Link-5 that none of the combo lines used.

#### Mulcharmy Fuwalos — cut in v6.0 (was ×3, Main)
- Password **42141493** · Effect · WIND · Winged Beast · Level 4 · ATK 100 / DEF 600 · TCG release 2024-07-27 · TCG F&L: **Unlimited**

> If you control no cards (Quick Effect): You can discard this card; apply these effects this turn.
> ● Each time your opponent Special Summons a monster(s) from the Deck and/or Extra Deck, immediately draw 1 card.
> ● Once, during this End Phase, if the number of cards in your hand is more than the number of cards your opponent controls +6, you must randomly shuffle cards from your hand into the Deck so the number in your hand equals the number your opponent controls +6.
> You can only activate 1 other "Mulcharmy" monster effect, the turn you activate this effect.

#### Scareclaw Straddle — cut in v6.0 (was ×1, Main)
- Password **41619242** · **Quick-Play Spell** · TCG release 2022-08-04 · TCG F&L: **Unlimited**

> You can activate 1 of the following effects.
> ● Target 1 "Scareclaw" monster or 1 "Visas Starfrost" in your Monster Zone, and 1 face-up monster your opponent controls; your monster gains ATK/DEF equal to your opponent's monster's ATK or DEF (whichever is higher).
> ● When a card or effect is activated that targets a "Scareclaw" monster or "Visas Starfrost" you control: Negate that effect.
> You can only activate 1 "Scareclaw Straddle" per turn.

#### Set Rotation — cut in v6.0 (was ×1, Main)
- Password **73468603** · **Quick-Play Spell** · TCG release 2017-05-04 · TCG F&L: **Limited**

> Set 2 Field Spells with different names from your Deck on the field (1 on your field, and 1 on your opponent's field). While either of those cards remain Set on the field, neither player can activate or Set other Field Spells.

_Returned in v6.0 (entries in §6): Effect Veiler, Kashtira Birth (both cut in v4.0), Kashtira Unicorn and Droll & Lock Bird (both cut in v5.0). Ghost Ogre & Snow Rabbit is back to ×3._

#### Visas Samsara — cut in v4.0 (was ×1, Main)
- Password **14391625** · Tuner · LIGHT · Fairy · Level 4 · ATK 1500 / DEF 2100 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> This card's name becomes "Visas Starfrost" while on the field or in the GY. You can target any number of your "Visas" monsters that are banished, in your GY, and/or on your field; shuffle those "Visas" monsters into the Deck, and if you do, Special Summon this card from your hand, and if you do that, it gains 400 ATK for each monster you shuffled with a different original name. You can only use this effect of "Visas Samsara" once per turn. If this card you control would be used as Synchro Material, you can treat it as a non-Tuner.

#### I:P Masquerena — cut in v4.0 (was ×1, Extra)
- Password **65741786** · Link · DARK · Cyberse · Link-2 · ATK 800 · Arrows: Bottom-Left, Bottom-Right · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> 2 non-Link Monsters
> During your opponent's Main Phase, you can (Quick Effect): Immediately after this effect resolves, Link Summon 1 Link Monster using materials you control, including this card. You can only use this effect of "I:P Masquerena" once per turn. A Link Monster that used this card as material cannot be destroyed by your opponent's card effects.

#### Ghost Belle & Haunted Mansion — cut in v3.0 (was ×2, Main)
- Password **73642296** · Tuner · EARTH · Zombie · Level 3 · ATK 0 / DEF 1800 · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> When a card or effect is activated that includes any of these effects (Quick Effect): You can discard this card; negate that activation.
> ● Add a card(s) from the GY to the hand, Deck, and/or Extra Deck.
> ● Special Summon a Monster Card(s) from the GY.
> ● Banish a card(s) from the GY.
> You can only use this effect of "Ghost Belle & Haunted Mansion" once per turn.

#### Swordsoul Supreme Sovereign - Chengying — cut in v3.0 (was ×1, Extra)
- Password **96633955** · Synchro · WATER · Wyrm · Level 10 · ATK 3000 / DEF 3000 · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> For each banished card, this card gains 100 ATK/DEF and monsters your opponent controls lose 100 ATK/DEF. If this card would be destroyed by card effect, you can banish 1 card from your GY instead. If a card(s) is banished (except during the Damage Step): You can banish 1 card each from both your opponent's field and GY. You can only use this effect of "Swordsoul Supreme Sovereign - Chengying" once per turn.

---

## 18. AI error log (this deck lineage)

| Source | Error | Verified value |
|---|---|---|
| v2.0 draft (this session, caught before delivery) | Reichheart listed as able to search Primitive Planet Reichphobia | Reichphobia has no "Scareclaw" in its name — not a legal Reichheart search target |
| v7.0 planning (chat, 2026-12-07), caught before this guide | Four Heavenly Dragons described as having "the same materials as regular Starving Venom" | Its text is "2 DARK monsters on the field" — no "except Tokens" clause |
| v3.0 (Kashtira Birth notes), caught in v6.0 | "No Kashtira Xyz in this Extra Deck, so the 'non-Xyz' wording never restricts you" | Kashtira Shangri-Ira (Rank 7 Xyz, in the Extra Deck since v3.0) is a Kashtira Xyz — Birth cannot revive it |

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 7.0 | 2026-12-07 | Extra: Underworld Goddess of the Closed World cut; Starving Venom Fusion Dragon, Four Heavenly Dragons added (YGOPRODeck pull 2026-12-07; Konami TCG list still 2026-10-19, card Unlimited). Main unchanged. Every Underworld Goddess reference removed or moved to §17; Super Polymerization section, lock notes, legality table, misconceptions and banlist updated for the new card. Site-model odds unchanged; projected weighted score 8.01. |
| 6.0 | 2026-12-06 | Main: Mulcharmy Fuwalos ×3, Scareclaw Straddle ×1, Set Rotation ×1 cut; Ghost Ogre 2→3; Effect Veiler, Droll & Lock Bird, Kashtira Unicorn, Kashtira Birth returned (verbatim v3.0 text; Konami list re-checked 2026-12-06). Extra unchanged. Reichheart's search now has one target (Arrival); Kashtira Birth's v3.0 "no Kashtira Xyz" note corrected (Shangri-Ira). Site-model odds and 7.94 overall recorded in §2. |
| 5.0 | 2026-12-02 (2nd list) | Main: Kashtira Unicorn ×1 and Droll & Lock Bird ×1 cut; Nibiru, the Primal Being ×2 returned (Konami list re-checked: Unlimited). Extra unchanged. All Unicorn/Droll references removed; Flame Wingman's in-deck pair is now Reichheart + Visas Starfrost only. |
| 4.0 | 2026-12-02 | Main: Effect Veiler ×1, Nibiru ×2, Visas Samsara ×1, Kashtira Birth ×1 cut; Ghost Ogre 3→2; Mulcharmy Fuwalos 1→3; Pressured Planet Wraitsoth, Terraforming, Set Rotation, Harpie's Feather Duster added. Extra: I:P Masquerena cut, Underworld Goddess of the Closed World added. New cards pulled from YGOPRODeck 2026-12-02; banlist checked on Konami (list of 2026-10-19). Every downstream reference to the cut cards updated; Kashtira Unicorn's search flagged as having no target. |
| 3.0 | 2026-11-11 | Ghost Belle ×2 cut; Ghost Ogre 2→3; Mulcharmy Fuwalos added. Extra: Chengying cut, Kashtira Shangri-Ira added. |
| 2.0 | 2026-10-26 | Full regeneration from bulk YGOPRODeck pull for the 2026-10-26 list; every card re-verified by password; automated restriction index, name-reference audit and Fusion legality check added. |

---

**Version 7.0 · list of 2026-12-07 · Main 40 / Extra 15 verified · card data YGOPRODeck API (v7.0 addition 2026-12-07) · banlist Konami 2026-10-19 · use this document as ground truth for this build in all future AI analyses.**
