# Swordsoul / Tenyi (Adventurer & Bystial build) — AI-Consumable Reference Guide (v5.0)

| Field | Value |
|---|---|
| Version | **5.0** |
| Decklist date | 2026-11-30 (Adventurer build, owner-requested update of the 2026-11-17 list — **authoritative over any other source**) |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), raw JSON pulled 2026-10-26 for every card in this list; line-by-line SHA-256 check against the source confirmed no transcription drift. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). Cards added in v3.0 (Pot of Prosperity, Swordsoul Sinister Sovereign - Qixing Longyuan) were pulled from the same API on 2026-11-11 or carried verbatim from sibling guides of this suite (2026-10-26 pull). Cards added in v4.0 were pulled from the same API on 2026-11-17 (or carried verbatim from a sibling guide in this suite) and checked against Konami's Forbidden & Limited page (effective 10/19/2026) on 2026-11-17. Cards added in v5.0 (Rite of Aramesir, Fateful Adventure, Water Enchantress of the Temple, Wandering Gryphon Rider) were pulled from the same API on 2026-11-30; none appears on Konami's Forbidden & Limited page effective 10/19/2026 (checked 2026-11-29), so all are Unlimited. |
| Banlist data | `banlist_info` field from the same API pull (2026-10-26); consistent with the TCG F&L list effective 2026-10-19 for every card cross-checked against this project's notes. Re-check the live Konami list before events. v3.0: every added card was checked against Konami's Forbidden & Limited page (status updated 10/19/2026) on 2026-11-11; where that page and `banlist_info` disagree, Konami wins. |
| Lineage | Continues the Swordsoul/Tenyi lineage (last delivered: v4.0, list of 2026-11-17). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **Swordsoul Tokens are WATER / Wyrm / Tuner / Level 4 / 0 / 0 and have no effects** — they count as face-up non-Effect Monsters, which turns on every Tenyi "If you control a face-up non-Effect Monster" effect. Monk of the Tenyi (no effects) does the same.
2. **While a Swordsoul Token is in the Monster Zone, its summoner can only Special Summon Synchro Monsters from the Extra Deck** — S:P Little Knight, I:P Masquerena, Accesscode Talker, Monk of the Tenyi (Link) and TY-PHON (Xyz) wait until Tokens are used.
3. **Rite of Aramesir:** the turn you activate it, you **cannot activate the effects of monsters on the field, except Special Summoned monsters'**. A **Normal Summoned** Mo Ye or Taia can't use its Token effect that turn. Hand and GY effects (Longyuan's self-Summon, Tenyi banishes, Mo Ye's draw, Bystials) and Synchro Monsters still work.
4. **The Adventurer Token is Fairy / EARTH / Level 4 / 2000 / 2000, not a Tuner and not a Wyrm, with no effects.** It turns on the Tenyi exactly like a Swordsoul Token, but it can't be the non-Tuner for Chixiao, Baxia or Qixing Longyuan (Wyrm non-Tuners only) or Chaos Angel (LIGHT/DARK only). It can be the non-Tuner for **Draco Berserker** and **Chengying**.
5. **Tenyi self-Summons need you to control no Effect Monsters** — Bystials, Water Enchantress, Wandering Gryphon Rider and Mo Ye/Taia/Longyuan on the field shut them off; Swordsoul Tokens, the Adventurer Token and Monk don't.
6. **Wandering Gryphon Rider's negate needs you to control an Adventurer Token** at the time it is activated. Don't use the Adventurer Token as Synchro Material if you plan to negate with Gryphon Rider that turn cycle.
7. **Tenyi Spirit - Suruya** Summons a Tenyi **Link** (Monk of the Tenyi) when used as material for a **Wyrm** Synchro; that Link can't be used as Link Material and costs 1000 LP.

---

## 2. Lineage & changes

v5.0 adds the **Adventurer engine** (3 Rite of Aramesir, 1 Fateful Adventure, 1 Water Enchantress of the Temple, 1 Wandering Gryphon Rider). To make room it cuts all 3 Incredible Ecclesia, Pot of Prosperity, 1 Suruya and 1 Ghost Ogre. The Extra Deck is unchanged.

The Adventurer Token is a face-up non-Effect Monster, so it does the same job for the Tenyi that a Swordsoul Token does, without needing a Swordsoul monster first. Projection on the site's weighted model (projected, not measured): consistency 7.0 → 8.0, ceiling 7.0 → 7.5, going first 6.0 → 7.0, resilience 6.5 → 7.0, meta 4.0 → 4.5; overall **6.80 → 7.29**. Calculated hand odds (site build script): one-card starters 6 → 11, open a starter in 5 cards 57.7% → 82.0%, brick 5.6% → 3.4%, interaction pieces 17 → 17.

**Programmatic diff vs the v4.0 list (2026-11-17):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Rite of Aramesir | 0 | 3 | NEW |
| Main | Fateful Adventure | 0 | 1 | NEW |
| Main | Water Enchantress of the Temple | 0 | 1 | NEW |
| Main | Wandering Gryphon Rider | 0 | 1 | NEW |
| Main | Incredible Ecclesia, the Virtuous | 3 | 0 | CUT → NOT IN THIS BUILD |
| Main | Pot of Prosperity | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Tenyi Spirit - Suruya | 2 | 1 | ↓ |
| Main | Ghost Ogre & Snow Rabbit | 2 | 1 | ↓ |

**Earlier history (kept for reference):**

v4.0 applied the owner-approved 2026-11-17 change: **Icejade Gymir Aegirine became Chaos Angel** in the Extra Deck (Main Deck unchanged). Site projection at the time: consistency 7.0, overall 6.69 → 6.80.

**Diff vs the v3.0 list (2026-11-11):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Extra | Icejade Gymir Aegirine | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Chaos Angel | 0 | 1 | NEW |

v3.0 applied the owner-approved 2026-11-11 changes: Pot of Desires becomes Pot of Prosperity, one Suruya becomes the third Taia, one Evenly Matched becomes a second Ghost Ogre, and Knightmare Unicorn becomes Swordsoul Sinister Sovereign - Qixing Longyuan.

**Diff vs the v2.0 list (2026-10-26):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Pot of Desires | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Pot of Prosperity | 0 | 1 | NEW |
| Main | Tenyi Spirit - Suruya | 3 | 2 | ↓ |
| Main | Swordsoul of Taia | 2 | 3 | ↑ |
| Main | Evenly Matched | 3 | 2 | ↓ |
| Main | Ghost Ogre & Snow Rabbit | 1 | 2 | ↑ |
| Extra | Knightmare Unicorn | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Swordsoul Sinister Sovereign - Qixing Longyuan | 0 | 1 | NEW |

---

## 3. Deck overview

**Archetype:** Wyrm Synchro (Swordsoul) with the Tenyi non-Effect sub-engine, an Adventurer engine that gives the Tenyi a non-Effect Monster without a Swordsoul card, two Bystials, and a heavy going-second suite (Evenly Matched ×2, Harpie's Feather Duster, Nibiru, 3 Ash, 3 Impermanence, Ghost Ogre, Wandering Gryphon Rider).

**Engines:**
- **Swordsoul Token makers:** Mo Ye (on Summon, reveal a Swordsoul/Wyrm), Taia (banish a Swordsoul/Wyrm from GY), Longyuan (discard a Swordsoul/Wyrm), Swordsoul Blackout (when banished). Each Token is a Level 4 WATER Tuner.
- **Payoffs on Synchro material:** Mo Ye draws, Taia mills a Swordsoul/Wyrm, Longyuan burns 1200.
- **Searches:** Swordsoul Emergence ×3 (Swordsoul monster, or any Wyrm once you control a Synchro); Chixiao adds/banishes a Swordsoul card on Synchro Summon.
- **Tenyi:** Adhara, Vishuda, Ashuna (free Summons with no Effect Monsters; banish from hand/GY for value while you control a non-Effect Monster), Suruya (Summons Monk of the Tenyi off Wyrm Synchro material).
- **Adventurer:** Rite of Aramesir ×3 (Adventurer Token + places Fateful Adventure from the Deck), Fateful Adventure (searches Water Enchantress or Gryphon Rider), Water Enchantress (banish to add Rite), Wandering Gryphon Rider (negate while you control the Adventurer Token).
- **Synchro payoffs:** Chixiao / Baxia / Draco Berserker (Level 8), Chengying / Chaos Angel (Level 10), Psychic End Punisher (Level 11).

---

## 4. Decklist & count verification

**Main Deck: 40** = 25 Monsters + 8 Spells + 7 Traps ✅  
**Extra Deck: 15** = 10 Synchro + 4 Link + 1 Xyz ✅  
_Counts computed programmatically from the v5.0 list._

### Main Deck (40)

**Monsters (25)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 1 | Tenyi Spirit - Adhara | Tuner | EARTH / Wyrm | 1 | 0 / 0 |
| 3 | Ash Blossom & Joyous Spring | Tuner | FIRE / Zombie | 3 | 0 / 1800 |
| 1 | Bystial Magnamhut | Effect | DARK / Dragon | 6 | 2500 / 2000 |
| 3 | Swordsoul of Mo Ye | Effect | WATER / Wyrm | 4 | 1700 / 1800 |
| 3 | Swordsoul of Taia | Effect | WIND / Wyrm | 4 | 1800 / 1500 |
| 1 | Bystial Druiswurm | Effect | DARK / Dragon | 6 | 2500 / 2000 |
| 3 | Swordsoul Strategist Longyuan | Effect | FIRE / Wyrm | 6 | 1200 / 2300 |
| 2 | Tenyi Spirit - Vishuda | Effect | DARK / Wyrm | 7 | 1500 / 2500 |
| 2 | Tenyi Spirit - Ashuna | Effect | LIGHT / Wyrm | 7 | 1600 / 2600 |
| 1 | Tenyi Spirit - Suruya | Tuner | LIGHT / Wyrm | 4 | 1600 / 0 |
| 1 | Ghost Ogre & Snow Rabbit | Tuner | LIGHT / Psychic | 3 | 0 / 1800 |
| 1 | Water Enchantress of the Temple | Effect | WATER / Spellcaster | 3 | 1500 / 1200 |
| 1 | Wandering Gryphon Rider | Effect | WIND / Winged Beast | 7 | 2000 / 2800 |
| 1 | Droll & Lock Bird | Effect | WIND / Spellcaster | 1 | 0 / 0 |
| 1 | Nibiru, the Primal Being | Effect | LIGHT / Rock | 11 | 3000 / 600 |

**Spells (8)**

| Qty | Card | Type |
|---|---|---|
| 1 | Harpie's Feather Duster | **Normal Spell** |
| 3 | Swordsoul Emergence | **Normal Spell** |
| 3 | Rite of Aramesir | **Normal Spell** |
| 1 | Fateful Adventure | **Continuous Spell** |

**Traps (7)**

| Qty | Card | Type |
|---|---|---|
| 3 | Infinite Impermanence | **Normal Trap** |
| 2 | Swordsoul Blackout | **Normal Trap** |
| 2 | Evenly Matched | **Normal Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 1 | Super Starslayer TY-PHON - Sky Crisis | Xyz | DARK / Fiend | Rank 12 | 2900 / 2900 | 2 Level 12 monsters |
| 1 | Draco Berserker of the Tenyi | Synchro | DARK / Wyrm | Lv 8 | 3000 / 0 | 1 Tuner + 1+ non-Tuner monsters |
| 2 | Swordsoul Grandmaster - Chixiao | Synchro | LIGHT / Wyrm | Lv 8 | 2800 / 1000 | 1 Tuner + 1+ non-Tuner Wyrm monsters |
| 2 | Swordsoul Supreme Sovereign - Chengying | Synchro | WATER / Wyrm | Lv 10 | 3000 / 3000 | 1 Tuner + 1+ non-Tuner monsters |
| 2 | Baxia, Brightness of the Yang Zing | Synchro | LIGHT / Wyrm | Lv 8 | 2300 / 2600 | 1 Tuner + 1 or more non-Tuner Wyrm-Type monsters |
| 1 | Monk of the Tenyi | Link | EARTH / Wyrm | Link-1 | 1000 / — | 1 non-Link "Tenyi" monster |
| 1 | Psychic End Punisher | Synchro | LIGHT / Psychic | Lv 11 | 3500 / 3500 | 1 Tuner + 1+ non-Tuner monsters |
| 1 | S:P Little Knight | Link | DARK / Warrior | Link-2 | 1600 / — | 2 Effect Monsters |
| 1 | I:P Masquerena | Link | DARK / Cyberse | Link-2 | 800 / — | 2 non-Link Monsters |
| 1 | Accesscode Talker | Link | DARK / Cyberse | Link-4 | 2300 / — | 2+ Effect Monsters |
| 1 | Swordsoul Sinister Sovereign - Qixing Longyuan | Synchro | FIRE / Wyrm | Lv 10 | 2900 / 2300 | 1 Tuner + 1+ non-Tuner Wyrm monsters |
| 1 | Chaos Angel | Synchro | DARK / Fiend | Lv 10 | 3500 / 2800 | 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters |

---

## 5. Engine map

**Swordsoul core** — Swordsoul of Mo Ye ×3, Swordsoul of Taia ×3, Swordsoul Strategist Longyuan ×3, Swordsoul Emergence ×3, Swordsoul Blackout ×2
: Token makers, search and Blackout.

**Adventurer** — Rite of Aramesir ×3, Fateful Adventure ×1, Water Enchantress of the Temple ×1, Wandering Gryphon Rider ×1
: Adventurer Token (non-Effect Monster for the Tenyi), searches and a Token-conditional negate.

**Tenyi** — Tenyi Spirit - Adhara ×1, Tenyi Spirit - Vishuda ×2, Tenyi Spirit - Ashuna ×2, Tenyi Spirit - Suruya ×1, Monk of the Tenyi ×1
: Non-Effect-Monster sub-engine.

**Bystial** — Bystial Magnamhut ×1, Bystial Druiswurm ×1
: GY-banish self-Summoners (LIGHT/DARK targets).

**Synchro Extra Deck** — Swordsoul Grandmaster - Chixiao ×2, Baxia, Brightness of the Yang Zing ×2, Draco Berserker of the Tenyi ×1, Swordsoul Supreme Sovereign - Chengying ×2, Chaos Angel ×1, Psychic End Punisher ×1, Swordsoul Sinister Sovereign - Qixing Longyuan ×1
: Wyrm and generic Synchro payoffs.

**Going-second package** — Evenly Matched ×2, Harpie's Feather Duster ×1, Nibiru, the Primal Being ×1
: Board breakers.

**Generic Main Deck staples** — Ash Blossom & Joyous Spring ×3, Infinite Impermanence ×3, Ghost Ogre & Snow Rabbit ×1, Droll & Lock Bird ×1

**Generic Extra Deck toolbox** — Super Starslayer TY-PHON - Sky Crisis ×1, S:P Little Knight ×1, I:P Masquerena ×1, Accesscode Talker ×1

### Engine roles (from the visual guide)

**Swordsoul** — Each one makes a Token in a different way and gives a different bonus when sent to the GY as Synchro Material. Each effect is once per turn.

- **Swordsoul of Mo Ye** ×3 — Level 4. Summoned: reveal a Swordsoul card or Wyrm for a Token. As material: draw 1.
- **Swordsoul of Taia** ×3 — Level 4. Banish a Swordsoul card or Wyrm from your GY for a Token. As material: send a Swordsoul card or Wyrm from your Deck to the GY.
- **Swordsoul Strategist Longyuan** ×3 — Level 6. Discard a Swordsoul card or Wyrm to Summon it and a Token. As material: 1200 damage.
- **Swordsoul Emergence** ×3 — Spell. Adds a Swordsoul monster (or any Wyrm if you control a Synchro). If banished: change a Wyrm's Level by 1.
- **Swordsoul Blackout** ×2 — Trap. Destroy 1 of your Wyrms and 2 of their cards. If banished: Special Summon a Token.

**Tenyi** — Wyrms that Special Summon themselves from hand while you control no Effect Monsters. Later, with a Token or Monk on the field, they can be banished from your hand or GY for a second effect.

- **Tenyi Spirit - Vishuda** ×2 — Level 7. Banish it: return 1 card they control to the hand.
- **Tenyi Spirit - Ashuna** ×2 — Level 7. Banish it: Special Summon a Tenyi from your Deck (Wyrms only for the rest of the turn).
- **Tenyi Spirit - Adhara** — Level 1 Tuner. Banish it: add 1 of your banished Wyrms to your hand.
- **Tenyi Spirit - Suruya** ×1 — Level 4 Tuner. Summons itself if you control a Wyrm or a face-up non-Effect Monster. Used for a Wyrm Synchro, it Summons Monk of the Tenyi.
- **Monk of the Tenyi** — Link-1 with no effect. Its job is to be the non-Effect Monster that turns the Tenyi effects on.

**Adventurer** — A Normal Spell that makes a non-Effect Token, a Continuous Spell that searches, and two monsters that need that Token.

- **Rite of Aramesir** ×3 — Normal Spell. If you control no Adventurer Token: Summon one (Fairy/EARTH/Level 4/2000/2000) and place Fateful Adventure from your Deck. That turn, monsters on the field can't activate effects unless they were Special Summoned. One activation per turn.
- **Fateful Adventure** ×1 — Continuous Spell. Main Phase: add Water Enchantress or Gryphon Rider from your Deck, then send 1 card from your hand to the GY.
- **Water Enchantress of the Temple** ×1 — Level 3. Banish it from hand or GY: add Rite of Aramesir from your Deck or GY. Summons itself while you control the Adventurer Token.
- **Wandering Gryphon Rider** ×1 — Level 7. Quick Effect in either Main Phase: Summons itself if you control no monsters or the Adventurer Token. While you control the Token, shuffle it into the Deck to negate and destroy a card or effect.

**Synchro Monsters** — Level 8 = Swordsoul Token + a Level 4 (Adventurer Token + Suruya for Draco Berserker only). Level 10 = Swordsoul Token + Longyuan, or Swordsoul Token + a Bystial for Chaos Angel. Level 11 = Swordsoul Token + a Level 7 Tenyi or Gryphon Rider.

- **Swordsoul Grandmaster - Chixiao** — Level 8. Synchro Summoned: add or banish a Swordsoul card from your Deck. Quick Effect: banish a Swordsoul card or Wyrm from hand or GY to negate a monster. One effect per turn.
- **Swordsoul Supreme Sovereign - Chengying** — Level 10. Whenever a card is banished: banish 1 card from their field and 1 from their GY. Gains ATK for each banished card.
- **Swordsoul Sinister Sovereign - Qixing Longyuan** — Level 10. Banishes a monster they Special Summon, and a Spell/Trap they activate, dealing 1200 damage each time.
- **Chaos Angel** — Level 10, needs LIGHT or DARK non-Tuners. Summoned: banish 1 card on the field. With a LIGHT material your Synchros are unaffected by monster effects they activate.
- **Baxia, Brightness of the Yang Zing** — Level 8. Synchro Summoned: shuffle cards on the field into the Deck, 1 per Attribute among the Wyrms used.
- **Draco Berserker of the Tenyi** — Level 8. Quick Effect: when they activate a monster effect, banish that monster.
- **Psychic End Punisher** — Level 11. Unaffected by their activated effects while your LP are equal to or lower than theirs. Pay 1000 LP to banish 1 of your monsters and 1 of their cards.

**Going second & hand traps** — **Evenly Matched** ×2 makes them banish their field down to your card count. **Harpie's Feather Duster** clears Spells and Traps. Ash Blossom ×3, Infinite Impermanence ×3, Ghost Ogre, Nibiru and Droll interrupt. Wandering Gryphon Rider negates once you have the Adventurer Token. Bystial Druiswurm and Magnamhut are free Level 6 Dragons.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text._

### 6.1 Swordsoul core

#### Swordsoul of Mo Ye — ×3

- Password **20001443** · Effect · WATER · Wyrm · Level 4 · ATK 1700 / DEF 1800 · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> If this card is Normal or Special Summoned: You can reveal 1 "Swordsoul" card or 1 Wyrm monster in your hand; Special Summon 1 "Swordsoul Token" (Wyrm/Tuner/WATER/Level 4/ATK 0/DEF 0). While that Token is in the Monster Zone, the player who Summoned it cannot Special Summon monsters from the Extra Deck, except Synchro Monsters. If this card is sent to the GY as Synchro Material: You can draw 1 card. You can only use each effect of "Swordsoul of Mo Ye" once per turn.

**Notes:**
- WATER Wyrm Level 4. Token needs a Swordsoul card **or any Wyrm** revealed from hand (Tenyi monsters are Wyrms). Synchro material → draw 1.

#### Swordsoul of Taia — ×3

- Password **56495147** · Effect · WIND · Wyrm · Level 4 · ATK 1800 / DEF 1500 · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> You can banish 1 "Swordsoul" card or 1 Wyrm monster from your GY; Special Summon 1 "Swordsoul Token" (Wyrm/Tuner/WATER/Level 4/ATK 0/DEF 0). While that Token is in the Monster Zone, the player who Summoned it cannot Special Summon monsters from the Extra Deck, except Synchro Monsters. If this card is sent to the GY as Synchro Material: You can send 1 "Swordsoul" card or 1 Wyrm monster from your Deck to the GY. You can only use each effect of "Swordsoul of Taia" once per turn.

**Notes:**
- WIND Wyrm Level 4. Token cost: banish a Swordsoul card or Wyrm from your GY — banishing Swordsoul Emergence or Swordsoul Blackout triggers their own "If this card is banished" effects. Synchro material → send a Swordsoul card or Wyrm from Deck to GY.

#### Swordsoul Strategist Longyuan — ×3

- Password **93490856** · Effect · FIRE · Wyrm · Level 6 · ATK 1200 / DEF 2300 · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> You can discard 1 other "Swordsoul" card or 1 other Wyrm monster; Special Summon this card from your hand, then you can Special Summon 1 "Swordsoul Token" (Wyrm/Tuner/WATER/Level 4/ATK 0/DEF 0). While that Token is in the Monster Zone, the player who Summoned it cannot Special Summon monsters from the Extra Deck, except Synchro Monsters. If this card is sent to the GY as Synchro Material: You can inflict 1200 damage to your opponent. You can only use each effect of "Swordsoul Strategist Longyuan" once per turn.

**Notes:**
- FIRE Wyrm Level 6. Discard a Swordsoul card or Wyrm (e.g. a Tenyi) → Summon itself + a Token. Longyuan (6) + Token (4) = Level 10.

#### Swordsoul Emergence — ×3

- Password **56465981** · **Normal Spell** · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> Add 1 "Swordsoul" monster from your Deck to your hand, or if you control a Synchro Monster, you can add 1 Wyrm monster instead. If this card is banished: You can target 1 "Swordsoul" monster, or Wyrm monster, you control; increase or decrease its Level by 1 until the end of this turn. You can only use each effect of "Swordsoul Emergence" once per turn.

**Notes:**
- Adds a Swordsoul monster, or **any Wyrm** (Tenyi, Mo Ye…) if you control a Synchro. Banished → ±1 Level to a Swordsoul/Wyrm you control.

#### Swordsoul Blackout — ×2

- Password **14821890** · **Normal Trap** · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> Target 1 Wyrm monster you control and 2 cards your opponent controls; destroy them. If this card is banished: You can Special Summon 1 "Swordsoul Token" (Wyrm/Tuner/WATER/Level 4/ATK 0/DEF 0). While that Token is in the Monster Zone, the player who Summoned it cannot Special Summon monsters from the Extra Deck, except Synchro Monsters. You can only use each effect of "Swordsoul Blackout" once per turn.

**Notes:**
- Normal Trap: target 1 Wyrm you control + 2 opponent cards → destroy them (your Wyrm included). Banished → Token.

### 6.2 Tenyi

#### Tenyi Spirit - Adhara — ×1

- Password **98159737** · Tuner · EARTH · Wyrm · Level 1 · ATK 0 / DEF 0 · TCG release 2019-07-25 · TCG F&L: **Unlimited**

> If you control no Effect Monsters: You can Special Summon this card from your hand. If you control a face-up non-Effect Monster: You can banish this card from your hand or GY, then target 1 of your banished Wyrm monsters, except this card; add it to your hand. You can only use each effect of "Tenyi Spirit - Adhara" once per turn.

**Notes:**
- Level 1 EARTH Wyrm Tuner. Banish from hand/GY (needs a face-up non-Effect Monster) → add one of your **face-up** banished Wyrms (Taia/Emergence/Vishuda etc.).

#### Tenyi Spirit - Vishuda — ×2

- Password **23431858** · Effect · DARK · Wyrm · Level 7 · ATK 1500 / DEF 2500 · TCG release 2019-07-25 · TCG F&L: **Unlimited**

> If you control no Effect Monsters: You can Special Summon this card from your hand. If you control a face-up non-Effect Monster: You can banish this card from your hand or GY, then target 1 card your opponent controls; return it to the hand. You can only use each effect of "Tenyi Spirit - Vishuda" once per turn.

**Notes:**
- Level 7 DARK Wyrm. Banish from hand/GY with a face-up non-Effect Monster → bounce 1 opponent card.

#### Tenyi Spirit - Ashuna — ×2

- Password **87052196** · Effect · LIGHT · Wyrm · Level 7 · ATK 1600 / DEF 2600 · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> If you control no Effect Monsters: You can Special Summon this card from your hand. If you control a face-up non-Effect Monster: You can banish this card from your hand or GY; Special Summon 1 "Tenyi" monster from your Deck, except "Tenyi Spirit - Ashuna", also you cannot Special Summon monsters for the rest of this turn, except Wyrm monsters. You can only use each effect of "Tenyi Spirit - Ashuna" once per turn.

**Notes:**
- Level 7 LIGHT Wyrm. Banish from hand/GY → Summon a Tenyi from Deck; then Wyrm-only Special Summons for the turn.

#### Tenyi Spirit - Suruya — ×1

- Password **52854600** · Tuner · LIGHT · Wyrm · Level 4 · ATK 1600 / DEF 0 · TCG release 2025-01-23 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-01-23) — high fabrication risk, re-verify each session

> If you control a Wyrm monster, or a face-up non-Effect Monster: You can Special Summon this card from your hand. If this card is sent to the GY as material for a Wyrm Synchro Monster: You can Special Summon 1 "Tenyi" Link Monster from your Extra Deck (but it cannot be used as Link Material), then you lose LP equal to its Link Rating x 1000. You can only use each effect of "Tenyi Spirit - Suruya" once per turn.

**Notes:**
- LIGHT Wyrm Tuner Level 4 (TCG 2025-01-23). Summons itself if you control a Wyrm or a face-up non-Effect Monster. Wyrm Synchro material → Summon Monk of the Tenyi (can't be Link Material), lose 1000 LP.

#### Monk of the Tenyi — ×1

- Password **32519092** · Link · EARTH · Wyrm · Link-1 · ATK 1000 · Arrows: Bottom · TCG release 2019-07-25 · TCG F&L: **Unlimited**

> 1 non-Link "Tenyi" monster

**Notes:**
- EARTH Wyrm Link-1, no effects (non-Effect Monster). Material: 1 non-Link Tenyi.

### 6.3 Bystial

#### Bystial Magnamhut — ×1

- Password **33854624** · Effect · DARK · Dragon · Level 6 · ATK 2500 / DEF 2000 · TCG release 2022-10-20 · TCG F&L: **Limited**

> You can target 1 LIGHT or DARK monster in either GY; banish it, and if you do, Special Summon this card from your hand. This is a Quick Effect if your opponent controls a monster. If this card is Special Summoned: You can activate this effect; during the End Phase of this turn, add 1 Dragon monster from your Deck or GY to your hand, except "Bystial Magnamhut". You can only use each effect of "Bystial Magnamhut" once per turn.

**Notes:**
- End Phase search after it is Special Summoned: a Dragon from Deck/GY except itself — **Bystial Druiswurm** is the only other Dragon here.

#### Bystial Druiswurm — ×1

- Password **6637331** · Effect · DARK · Dragon · Level 6 · ATK 2500 / DEF 2000 · TCG release 2022-10-20 · TCG F&L: **Limited**

> You can target 1 LIGHT or DARK monster in either GY; banish it, and if you do, Special Summon this card from your hand. This is a Quick Effect if your opponent controls a monster. If this card is sent from the field to the GY: You can target 1 Special Summoned monster your opponent controls; send it to the GY. You can only use each effect of "Bystial Druiswurm" once per turn.

**Notes:**
- Sent from the field to GY → send an opponent's Special Summoned monster to the GY.

### 6.4 Synchro Extra Deck

#### Swordsoul Grandmaster - Chixiao — ×2

- Password **69248256** · Synchro · LIGHT · Wyrm · Level 8 · ATK 2800 / DEF 1000 · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner Wyrm monsters
> If this card is Synchro Summoned: You can add to your hand or banish 1 "Swordsoul" card from your Deck. (Quick Effect): You can banish 1 "Swordsoul" card or 1 Wyrm monster from your hand or GY, then target 1 other Effect Monster on the field; negate its effects until the end of this turn. You can only use 1 "Swordsoul Grandmaster - Chixiao" effect per turn, and only once that turn.

**Notes:**
- Level 8, 1 Tuner + 1+ non-Tuner **Wyrms** (Mo Ye/Taia/Tenyi + Token). Quick-Effect negate costs banishing a Swordsoul card/Wyrm from hand/GY — again can trigger Emergence/Blackout banish effects.

#### Baxia, Brightness of the Yang Zing — ×2

- Password **83755611** · Synchro · LIGHT · Wyrm · Level 8 · ATK 2300 / DEF 2600 · TCG release 2014-08-14 · TCG F&L: **Unlimited**

> 1 Tuner + 1 or more non-Tuner Wyrm-Type monsters
> When this card is Synchro Summoned: You can target cards on the field, up to the number of different original Attributes of the Wyrm-Type monsters used for the Synchro Summon of this card; shuffle them into the Deck. Once per turn: You can target 1 card you control and 1 Level 4 or lower monster in your Graveyard; destroy that card on the field, and if you do, Special Summon that other monster from the Graveyard.

**Notes:**
- Level 8, Tuner + Wyrm non-Tuners. On Synchro Summon shuffles up to (different original Attributes among its **Wyrm** materials) cards — e.g. Token (WATER) + Taia (WIND) = 2.

#### Draco Berserker of the Tenyi — ×1

- Password **5041348** · Synchro · DARK · Wyrm · Level 8 · ATK 3000 / DEF 0 · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> When your opponent activates a monster's effect (Quick Effect): You can banish it. If this attacking card destroys an Effect Monster by battle and sends it to the GY: This card gains ATK equal to the destroyed monster's original ATK, also it can make a second attack on a monster during this Battle Phase. You can only use each effect of "Draco Berserker of the Tenyi" once per turn.

**Notes:**
- Level 8 generic Synchro; Quick-Effect banishes an opponent's activating monster.

#### Swordsoul Supreme Sovereign - Chengying — ×2

- Password **96633955** · Synchro · WATER · Wyrm · Level 10 · ATK 3000 / DEF 3000 · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> For each banished card, this card gains 100 ATK/DEF and monsters your opponent controls lose 100 ATK/DEF. If this card would be destroyed by card effect, you can banish 1 card from your GY instead. If a card(s) is banished (except during the Damage Step): You can banish 1 card each from both your opponent's field and GY. You can only use this effect of "Swordsoul Supreme Sovereign - Chengying" once per turn.

**Standing notes (all decks):**
- WATER / Wyrm / Synchro Level 10 / 3000 / 3000; generic 1 Tuner + 1+ non-Tuner. +100 ATK/DEF per banished card (and opponent's monsters −100). Destruction substitute: banish 1 card from your GY. When a card is banished: banish 1 card each from opponent's field and GY (once per turn).

#### Psychic End Punisher — ×1

- Password **60465049** · Synchro · LIGHT · Psychic · Level 11 · ATK 3500 / DEF 3500 · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> While your LP are less than or equal to your opponent's, this Synchro Summoned card is unaffected by your opponent's activated effects. Once per turn: You can pay 1000 LP, then target 1 monster you control and 1 card your opponent controls; banish them. At the start of the Battle Phase: You can make this card gain ATK equal to the difference in your LP and your opponent's.

**Standing notes (all decks):**
- LIGHT / Psychic / Synchro Level 11 / 3500 / 3500. Pay 1000 LP: banish 1 monster you control + 1 opponent's card (once per turn). Unaffected by opponent's activated effects while your LP ≤ opponent's.

#### Swordsoul Sinister Sovereign - Qixing Longyuan — ×1

- Password **47710198** · Synchro · FIRE · Wyrm · Level 10 · ATK 2900 / DEF 2300 · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner Wyrm monsters
> If you Synchro Summon another Wyrm monster, while this monster is on the field: You can draw 1 card. If your opponent Special Summons a monster(s) (except during the Damage Step): You can banish 1 of those monster(s), and if you do, inflict 1200 damage to your opponent. When your opponent activates a Spell/Trap Card or effect (Quick Effect): You can banish that card, and if you do, inflict 1200 damage to your opponent. You can only use each effect of "Swordsoul Sinister Sovereign - Qixing Longyuan" once per turn.

**Notes:**
- Level 10, 1 Tuner + 1+ non-Tuner **Wyrm** monsters: Longyuan (6) + Swordsoul Token (4).
- Banishes 1 monster the opponent Special Summons, and banishes a Spell/Trap Card or effect they activate (Quick Effect); each also inflicts 1200 damage. Draws 1 when you Synchro Summon another Wyrm while it is on the field. Each effect once per turn.
- New in v3.0 (replaces Knightmare Unicorn).

#### Chaos Angel — ×1

- Password **22850702** · Synchro · DARK · Fiend · Level 10 · ATK 3500 / DEF 2800 · TCG release 2023-05-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters
> For this card's Synchro Summon, you can treat 1 LIGHT or DARK monster you control as a Tuner. If this card is Special Summoned: You can target 1 card on the field; banish it. This card gains these effects based on the original Attributes of materials used for its Synchro Summon.
> ● LIGHT: Synchro Monsters you control are unaffected by monster effects activated by your opponent.
> ● DARK: Monsters you control cannot be destroyed by battle.

**Notes:**
- Level 10 DARK Fiend Synchro: **1 Tuner + 1+ non-Tuner LIGHT or DARK monsters**; you may treat 1 LIGHT or DARK monster you control as the Tuner.
- Swordsoul routes: Swordsoul Token (Level 4 Tuner) + Bystial Magnamhut or Druiswurm (Level 6 DARK); Ghost Ogre (Level 3 LIGHT Tuner) + Vishuda (Level 7 DARK) or Ashuna (Level 7 LIGHT). Longyuan is FIRE, Mo Ye WATER and the Adventurer Token EARTH, so none of them can be a non-Tuner for it.
- On Special Summon banish 1 card on the field. With a LIGHT material your Synchros (Chixiao, Chengying, Qixing Longyuan) are unaffected by monster effects the opponent activates; with a DARK material your monsters can't be destroyed by battle.
- Legal under the Swordsoul Token lock (it is a Synchro Monster).

**Standing notes (all decks):**
- DARK / **Fiend** / Synchro Level 10 / 3500 / 2800. 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters; you may treat 1 LIGHT or DARK monster you control as a Tuner for its Synchro Summon. On Special Summon banish 1 card on the field. Gains protections from the original Attributes of its materials (LIGHT: your Synchros unaffected by opponent's activated monster effects; DARK: your monsters can't be destroyed by battle).

### 6.5 Adventurer

#### Rite of Aramesir — ×3

- Password **3285551** · **Normal Spell** · TCG release 2022-01-27 · TCG F&L: **Unlimited**

> If you control no "Adventurer Token": Special Summon 1 "Adventurer Token" (Fairy/EARTH/Level 4/ATK 2000/DEF 2000), then if you do not control "Fateful Adventure", you can place 1 "Fateful Adventure" from your Deck face-up in your Spell & Trap Zone. You cannot activate the effects of monsters on the field the turn you activate this card, except Special Summoned monsters'. You can only activate 1 "Rite of Aramesir" per turn.

**Notes:**
- New in v5.0. The Adventurer Token is a **face-up non-Effect Monster**: with only Tokens on your field you still control no Effect Monsters, so Adhara, Vishuda and Ashuna can Summon themselves, and their banish effects go live. Suruya can Summon itself off it too.
- The Token is **not a Tuner and not a Wyrm**. Swordsoul Synchros that need Wyrm non-Tuners (Chixiao, Baxia, Qixing Longyuan) can't use it; Chaos Angel can't either (EARTH). Draco Berserker and Chengying (generic) can.
- Restriction: the turn you activate Rite, monsters **on the field** can't activate effects unless they were Special Summoned. A Normal Summoned Mo Ye or Taia can't make its Token. Longyuan (activates in hand), Tenyi banishes (hand/GY), Mo Ye's draw (GY), Bystials (hand) and your Synchros are unaffected.
- Places Fateful Adventure only if you don't already control one.

#### Fateful Adventure — ×1

- Password **39568067** · **Continuous Spell** · TCG release 2022-01-27 · TCG F&L: **Unlimited**

> Once per turn, the first time a monster you control equipped with an Equip Spell would be destroyed by battle, it is not destroyed. You can only use each of the following effects of "Fateful Adventure" once per turn. During your Main Phase: You can add 1 monster that mentions "Adventurer Token" from your Deck to your hand, then send 1 card from your hand to the GY. If a monster(s) is Normal or Special Summoned: You can take 1 Equip Spell that mentions "Adventurer Token" from your Deck, and either add it to your hand or equip it to 1 "Adventurer Token" you control.

**Notes:**
- New in v5.0. Main Phase search: **Water Enchantress of the Temple** or **Wandering Gryphon Rider**, then send 1 card from your hand to the GY (sending Water Enchantress sets up its GY banish; sending a Tenyi sets up its GY banish).
- The battle-protection clause and the Equip Spell search are **dead text** here: this build runs no Equip Spells.
- Drawn naturally, activate it from your hand and use the search: Fateful → Water Enchantress → banish it → add Rite. That makes it a one-card starter.

#### Water Enchantress of the Temple — ×1

- Password **30680659** · Effect · WATER · Spellcaster · Level 3 · ATK 1500 / DEF 1200 · TCG release 2022-01-27 · TCG F&L: **Unlimited**

> If you control an "Adventurer Token": You can Special Summon this card from your hand. You can banish this card from your hand or GY; add 1 "Rite of Aramesir" from your Deck or GY to your hand. If you control an "Adventurer Token": You can place 1 Field Spell that mentions "Adventurer Token" from your Deck face-up in your Field Zone. You can only use each effect of "Water Enchantress of the Temple" once per turn.

**Notes:**
- New in v5.0. Main job: banish from hand or GY → add Rite of Aramesir from Deck **or GY** (so a used Rite can come back for next turn).
- It is an **Effect Monster**: Summoning it switches off Tenyi self-Summons. Usually leave it in the hand/GY.
- The Field Spell placement is **dead text** here: this build runs no Field Spells.

#### Wandering Gryphon Rider — ×1

- Password **2563463** · Effect · WIND · Winged Beast · Level 7 · ATK 2000 / DEF 2800 · TCG release 2022-01-27 · TCG F&L: **Unlimited**

> During the Main Phase, if you control no monsters, or control an "Adventurer Token" (Quick Effect): You can Special Summon this card from your hand. When a card or effect is activated while you control an "Adventurer Token" (Quick Effect): You can shuffle this card into the Deck, and if you do, negate that activation, and if you do that, destroy that card. You can only use each effect of "Wandering Gryphon Rider" once per turn.

**Notes:**
- New in v5.0. Summons itself as a Quick Effect **in either player's Main Phase**, so it can wait in your hand and come out on their turn.
- The negate shuffles **this card** into the Deck and names no location, so it is used from the **field**: you need Gryphon Rider **and** the Adventurer Token on your field. Text confirmed on Konami's card database (cid 16751) on 2026-11-30. No Konami FAQ entry on the location was found; GameSpot's and Cardmarket's Adventurer guides and Pojo's reviews all describe it as a field effect. Its TCG status is Unlimited (its Forbidden history is OCG-only — do not import).
- Level 7 WIND Winged Beast, an Effect Monster: Summon it after any Tenyi self-Summons. Swordsoul Token (4) + Gryphon Rider (7) = Level 11 → Psychic End Punisher.

### 6.6 Going-second package

#### Evenly Matched — ×2

- Password **15693423** · **Normal Trap** · TCG release 2017-10-19 · TCG F&L: **Unlimited**

> At the end of the Battle Phase, if your opponent controls more cards than you do: You can make your opponent banish cards from their field face-down so they control the same number of cards as you do. If you control no cards, you can activate this card from your hand.

**Standing notes (all decks):**
- End of the Battle Phase only; the opponent chooses which cards to keep and banishes the rest face-down. Hand activation only if you control no cards.

#### Harpie's Feather Duster — ×1

- Password **18144507** · **Normal Spell** · TCG release 2003-04-15 · TCG F&L: **Limited**

> Destroy all Spell and Trap Cards your opponent controls.

**Standing notes (all decks):**
- Destroys all Spells/Traps your opponent controls. TCG: **Limited**.

#### Nibiru, the Primal Being — ×1

- Password **27204311** · Effect · LIGHT · Rock · Level 11 · ATK 3000 / DEF 600 · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> During the Main Phase, if your opponent Normal or Special Summoned 5 or more monsters this turn (Quick Effect): You can Tribute as many face-up monsters on the field as possible, and if you do, Special Summon this card from your hand, then Special Summon 1 "Primal Being Token" (Rock/LIGHT/Level 11/ATK ?/DEF ?) to your opponent's field. (This Token's ATK/DEF become the combined original ATK/DEF of the Tributed monsters.) You can only use this effect of "Nibiru, the Primal Being" once per turn.

**Standing notes (all decks):**
- Needs the opponent to have Normal/Special Summoned 5+ monsters this turn, during the Main Phase. Tributes **as many face-up monsters on the field as possible — yours included**, then gives the opponent a Primal Being Token. LIGHT / Rock / Level 11 / 3000 / 600.

### 6.7 Generic Main Deck staples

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

#### Infinite Impermanence — ×3

- Password **10045474** · **Normal Trap** · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> Target 1 face-up monster your opponent controls; negate its effects (until the end of this turn), then, if this card was Set before activation and is on the field at resolution, for the rest of this turn all other Spell/Trap effects in this column are negated. If you control no cards, you can activate this card from your hand.

**Standing notes (all decks):**
- Negates a face-up opponent monster's effects until end of turn. Hand activation only if you control **no cards**.
- Column lock applies only if it was **Set before activation AND is still on the field when it resolves** — hand activation never gives the lock, and the lock also negates **your own** Spell/Trap effects in that column. No ATK/DEF clause, no banish clause (both are common fabrications).

#### Ghost Ogre & Snow Rabbit — ×1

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

#### I:P Masquerena — ×1

- Password **65741786** · Link · DARK · Cyberse · Link-2 · ATK 800 · Arrows: Bottom-Left, Bottom-Right · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> 2 non-Link Monsters
> During your opponent's Main Phase, you can (Quick Effect): Immediately after this effect resolves, Link Summon 1 Link Monster using materials you control, including this card. You can only use this effect of "I:P Masquerena" once per turn. A Link Monster that used this card as material cannot be destroyed by your opponent's card effects.

**Standing notes (all decks):**
- DARK / Cyberse / Link-2 / ATK 800 / Arrows Bottom-Left, Bottom-Right; materials **2 non-Link Monsters**. Opponent's Main Phase Quick Effect: Link Summon immediately using materials you control including this card. A Link Monster that used it as material can't be destroyed by opponent's card effects. There is no targeting/negate clause on this card (common fabrication).

#### Accesscode Talker — ×1

- Password **86066372** · Link · DARK · Cyberse · Link-4 · ATK 2300 · Arrows: Top, Left, Right, Bottom · TCG release 2020-04-30 · TCG F&L: **Unlimited**

> 2+ Effect Monsters
> Your opponent cannot activate cards or effects in response to this card's effect activations. If this card is Link Summoned: You can target 1 Link Monster that was used as material for its Link Summon; this card gains ATK equal to that monster's Link Rating x 1000. You can banish 1 Link Monster from your field or GY; destroy 1 card your opponent controls, also for the rest of this turn, you cannot banish monsters with that same Attribute to activate this effect of "Accesscode Talker".

**Standing notes (all decks):**
- DARK / Cyberse / Link-4 / ATK 2300; materials **2+ Effect Monsters**. Opponent can't respond to its effect activations. On Link Summon gains Link Rating × 1000 of 1 Link material. Banish 1 Link Monster from field or GY to destroy 1 opponent's card (can't reuse the same Attribute that turn). **No Equip-stacking effect exists on this card** (common fabrication).

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Token + Tenyi synergy:** a Swordsoul Token **or the Adventurer Token** is a face-up non-Effect Monster → Vishuda/Ashuna/Adhara banish effects go live; and with only Tokens on board you still "control no Effect Monsters" for Tenyi self-Summons. Rite of Aramesir gives you that Token without a Swordsoul card.
- **Banish triggers:** Taia's cost, Chixiao's cost and Adhara's own banish all interact with Swordsoul Emergence (Level ±1) and Swordsoul Blackout (Token) when those are the cards banished.
- **Level 10:** Longyuan (6) + Token (4) → Chengying / Qixing Longyuan. **Chaos Angel** (Level 10) needs LIGHT or DARK non-Tuners: Swordsoul Token (4) + Bystial (6), or Ghost Ogre (3) + Vishuda/Ashuna (7). **Level 8:** Mo Ye/Taia (4) + Token (4) → Chixiao / Baxia / Draco. **Level 11:** Vishuda/Ashuna/Gryphon Rider (7) + Swordsoul Token (4) → Psychic End Punisher. **Adventurer Token (4, Fairy):** only with a Tuner into a generic Synchro — Suruya (4) → Draco Berserker (8); Swordsoul Token is a Tuner too, so Swordsoul Token + Adventurer Token → Draco Berserker.
- **Token lock** blocks Link/Xyz Summons while a Token is in your Monster Zone (§1).
- **Bystials** are Dragons with effects — they block Tenyi self-Summons but give Level 6 bodies (Bystial 6 + Token 4 = 10 for Chengying / Chaos Angel; not Chixiao/Baxia/Qixing Longyuan, which need Wyrm non-Tuners). LIGHT/DARK GY targets in this list: Ashuna, Suruya, Vishuda, Chixiao, Baxia, Draco, Psychic End Punisher, Nibiru, Ghost Ogre.
- **Evenly Matched ×2** wants you going second with few cards; most of the engine is Quick/ignition from hand, so it pairs naturally.
- **Rite of Aramesir restriction:** applies to monsters **on the field** that weren't Special Summoned. On a Rite turn, don't Normal Summon Mo Ye or Taia for their Token effect; start with Longyuan, the Tenyi or Gryphon Rider instead. Monsters' effects in hand or GY are not affected.
- **Ashuna's Wyrm-only lock vs Adventurer:** after Ashuna's banish effect you can only Special Summon Wyrms for the rest of the turn. The Adventurer Token (Fairy), Water Enchantress (Spellcaster) and Gryphon Rider (Winged Beast) must be Summoned **before** it.
- **Gryphon Rider vs Synchro Material:** its negate needs the Adventurer Token on your field. Using the Token as material turns the negate off.
- **Swordsoul Token lock** doesn't affect the Adventurer engine (Rite's Token comes from a Spell, not the Extra Deck).

### Additional facts (synced from the visual guide, 2026-11-17)

- **Chaos Angel needs LIGHT or DARK materials.** Swordsoul Token (4) + a Bystial (6, DARK), or Ghost Ogre (3) + a Level 7 Tenyi, makes it. The Adventurer Token is EARTH and can't be used. Longyuan is FIRE and Mo Ye is WATER, so they can't be its non-Tuner. The Bystials are Dragons, so they can't make Chixiao, Baxia or Qixing Longyuan, which need Wyrms.
- **Chixiao gets one effect per turn**, either the search or the negate. Search on your turn, negate on theirs: the limit resets each turn.
- **Chixiao's negate banishes a card as its cost, and that triggers Chengying.** One activation negates a monster and banishes a card from their field and their GY.
- **Evenly Matched from your hand needs you to control no cards.** Enter the Battle Phase with an empty field, then play your turn in Main Phase 2.

---

## 8. Game plans & sample lines

### Game plan (from the visual guide)

**One-line pitch:** A Synchro deck with very simple arithmetic. Each **Swordsoul** monster creates a Swordsoul Token, a Level 4 Tuner. Token + monster becomes a Level 8 or Level 10 Wyrm Synchro, and the monster used as material gives a bonus. The **Tenyi** Spirits add free Summons, and **Rite of Aramesir**'s Adventurer Token turns them on without a Swordsoul card. The deck carries a heavy set of going-second cards.

**Going first:** Make **Chixiao** (Level 8) and a Level 10: **Chengying** or **Qixing Longyuan**. On their turn Chixiao negates a monster, and banishing a card for that negate triggers Chengying to banish 2 more of theirs.

**Going second:** Harpie's Feather Duster or Evenly Matched first. Then make Synchros: **Baxia** shuffles their cards into the Deck, Chixiao negates what remains, and Vishuda (banished with a non-Effect Monster on your field) returns another card to the hand.

**How it wins:** Two or three Synchros with 2800 to 3500 ATK. Longyuan deals 1200 damage each time it is used as Synchro Material, which adds up quickly.

**Best opening cards:**

- **Swordsoul of Mo Ye** ×3 — Normal Summon it and reveal a Swordsoul card or Wyrm from your hand: you get a Token, and Mo Ye draws when used as material.
- **Swordsoul Emergence** ×3 — Adds any Swordsoul monster. Once you control a Synchro Monster it adds any Wyrm, including the Tenyi.
- **Swordsoul Strategist Longyuan** ×3 — Discard another Swordsoul card or Wyrm to Summon it **and** a Token: a Level 10 Synchro with no Normal Summon.
- **Swordsoul of Taia** ×3 — Banish a Swordsoul card or Wyrm from your GY for a Token. Best as your second play of the turn.
- **Rite of Aramesir** ×3 — Adventurer Token + Fateful Adventure from the Deck. The Token lets a Tenyi in hand Summon itself or banish for value. Don't Normal Summon Mo Ye/Taia for their effects the same turn.
- **Fateful Adventure** / **Water Enchantress** — each one finds Rite (Fateful → Water Enchantress → banish it → Rite).

**What stops the plan:**

- **The Token lock.** While a Swordsoul Token is on the field you can only Special Summon Synchro Monsters from the Extra Deck. Use the Token before making a Link or TY-PHON.
- **Mo Ye and Longyuan need a second card.** Mo Ye must reveal a Swordsoul card or Wyrm, and Longyuan must discard one. A hand of one Swordsoul and four hand traps makes only a 1700 ATK monster.
- **Tenyi need no Effect Monsters on your field** to Summon themselves, so they go first. Their second effects need a **non-Effect** monster: a Swordsoul Token, the Adventurer Token or Monk of the Tenyi.
- **Rite of Aramesir's restriction.** The turn you activate it, monsters on the field can't activate effects unless they were Special Summoned. A Normal Summoned Mo Ye or Taia does nothing that turn.

_Updated 2026-11-30 (v5.0): Line C rewritten for the Adventurer engine; Lines A and B unchanged. Previously synced with the site's visual guide for the 2026-11-17 list. Lines re-checked against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested — practise them before relying on them._

### Line A — Mo Ye + Longyuan into Chixiao and Chengying

**What this combo is about:** The standard two-card play. Mo Ye reveals Longyuan to get a Token, and the two make Chixiao (4 + 4 = 8). Chixiao searches Taia, which becomes Longyuan's discard. Longyuan brings its own Token and they make a Level 10 (4 + 6). You draw a card and deal 1200 damage along the way.

**Starting hand:** Swordsoul of Mo Ye, Swordsoul Strategist Longyuan · **Normal Summon:** Swordsoul of Mo Ye

1. **Normal Summon Mo Ye.** Reveal Longyuan in your hand to Special Summon a **Swordsoul Token** (Level 4 Tuner).
2. **Synchro Summon Chixiao** (Level 8) using the Token + Mo Ye. Mo Ye, as material, draws you 1 card.
3. Chixiao was Synchro Summoned: **add Swordsoul of Taia** from your Deck.
4. Longyuan's effect: discard Taia to **Special Summon Longyuan** and a second Token.
5. **Synchro Summon Chengying** (Level 10) using the Token + Longyuan. Longyuan, as material, deals 1200 damage.

**End board:** Chixiao + Chengying. On their turn Chixiao banishes Mo Ye or Taia from your GY to negate a monster's effects, and that banish triggers Chengying: banish 1 card from their field and 1 from their GY. If an effect would destroy Chengying, banish a card from your GY instead.

**Key rules:**

- Chixiao gets one effect per turn. It searched on your turn, so its negate is ready on their turn.
- Against Spell/Trap-heavy decks make **Qixing Longyuan** as your Level 10 instead: it banishes a Spell/Trap they activate and a monster they Special Summon.
- If Chixiao's search is negated, Longyuan can discard any other Swordsoul card or Wyrm.
- Don't activate Rite of Aramesir before this line: the Normal Summoned Mo Ye couldn't make its Token.

### Line B — Tenyi start into Psychic End Punisher

**What this combo is about:** Tenyi Spirits Summon themselves while you control no Effect Monsters, so Vishuda comes first. Mo Ye's Token + Vishuda (4 + 7) makes Psychic End Punisher. Suruya + Mo Ye makes Chixiao, and Suruya then Summons Monk of the Tenyi at a cost of 1000 LP. That cost is useful: Psychic End Punisher is protected while your LP are lower.

**Starting hand:** Tenyi Spirit - Vishuda, Tenyi Spirit - Suruya, Swordsoul of Mo Ye · **Normal Summon:** Swordsoul of Mo Ye

1. You control no Effect Monsters: **Special Summon Vishuda** from your hand.
2. **Normal Summon Mo Ye.** Reveal Suruya (a Wyrm) to Special Summon a Swordsoul Token.
3. You control a Wyrm: **Special Summon Suruya** (Level 4 Tuner) from your hand.
4. **Synchro Summon Psychic End Punisher** (Level 11) using the Token + Vishuda (7).
5. **Synchro Summon Chixiao** (Level 8) using Suruya (Tuner) + Mo Ye. Mo Ye draws 1 and Chixiao adds a Swordsoul card.
6. Suruya was material for a Wyrm Synchro: **Special Summon Monk of the Tenyi** from your Extra Deck. You lose 1000 LP.

**End board:** Psychic End Punisher (3500 ATK) + Chixiao + Monk. Your LP are lower than theirs, so Psychic End Punisher is unaffected by their activated effects. Chixiao negates a monster on their turn. Monk has no effect, so next turn you can banish Vishuda from your GY to return 1 of their cards to the hand.

**Key rules:**

- Use the Token in step 4 before Monk arrives. While a Token is on the field only Synchros can come from the Extra Deck, and Monk is a Link.
- Psychic End Punisher's protection only applies while your LP are equal to or lower than theirs.
- Each Tenyi's Summon and its banish effect are once per turn.

### Line C — Rite of Aramesir into Chengying and Draco Berserker

**What this combo is about:** Rite of Aramesir gives you an Adventurer Token, a non-Effect Monster. Longyuan discards Ashuna to Summon itself and a Swordsoul Token for a Level 10. Ashuna then banishes from the GY (the Adventurer Token turns that on) to pull Suruya from the Deck, and Suruya + the Adventurer Token make Draco Berserker. Suruya brings Monk of the Tenyi. No Normal Summon is used, so Rite's restriction costs nothing.

**Starting hand:** Rite of Aramesir, Swordsoul Strategist Longyuan, Tenyi Spirit - Ashuna · **Normal Summon:** none

1. **Activate Rite of Aramesir:** Special Summon an **Adventurer Token** (Fairy/EARTH/Level 4/2000/2000), then place **Fateful Adventure** from your Deck face-up.
2. **Fateful Adventure** (Main Phase): **add Water Enchantress of the Temple** from your Deck, then send 1 card from your hand to the GY: send **Water Enchantress**.
3. Longyuan's effect (from the hand): **discard Ashuna** to **Special Summon Longyuan** and a **Swordsoul Token**.
4. **Synchro Summon Chengying** (Level 10) using the Swordsoul Token + Longyuan. Longyuan, as material, deals 1200 damage.
5. You control a face-up non-Effect Monster (the Adventurer Token): **banish Ashuna from your GY** to **Special Summon Tenyi Spirit - Suruya** from your Deck. For the rest of the turn you can only Special Summon Wyrms. The banish triggers Chengying (nothing to hit going first).
6. **Synchro Summon Draco Berserker of the Tenyi** (Level 8) using Suruya (Tuner) + the Adventurer Token. Draco is a Wyrm, so the lock allows it.
7. Suruya was material for a Wyrm Synchro: **Special Summon Monk of the Tenyi**. You lose 1000 LP.
8. **Banish Water Enchantress from your GY:** add **Rite of Aramesir** from your GY to your hand for next turn.

**End board:** Chengying + Draco Berserker + Monk of the Tenyi, Fateful Adventure on the field, Rite of Aramesir in hand. Draco banishes a monster when they activate its effect. Each card you banish on their turn triggers Chengying. Monk is a non-Effect Monster, so a Vishuda in your GY or hand can be banished to return 1 of their cards to the hand.

**Key rules:**

- Rite's restriction only stops effects of monsters **on the field** that weren't Special Summoned. Longyuan's effect starts in the hand, and Ashuna's and Water Enchantress's start in the GY, so all three work.
- Use Ashuna's banish **after** the Adventurer Token is Summoned and **before** any non-Wyrm Special Summon: its lock is Wyrm-only.
- **Gryphon Rider option:** in step 2, add **Wandering Gryphon Rider** instead and skip step 6. Keep the Adventurer Token on the field and hold Gryphon Rider: it can Summon itself in their Main Phase, then shuffle itself into the Deck to negate and destroy a card. You lose Draco and Monk but keep a hard negate.
- The Adventurer Token is a Fairy, so it can't be used for Chixiao, Baxia or Qixing Longyuan, which need Wyrm non-Tuners.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Swordsoul of Mo Ye | While that Token is in the Monster Zone, the player who Summoned it cannot Special Summon monsters from the Extra Deck, except Synchro Monsters. |
| Swordsoul of Taia | While that Token is in the Monster Zone, the player who Summoned it cannot Special Summon monsters from the Extra Deck, except Synchro Monsters. |
| Swordsoul Strategist Longyuan | While that Token is in the Monster Zone, the player who Summoned it cannot Special Summon monsters from the Extra Deck, except Synchro Monsters. |
| Tenyi Spirit - Ashuna | Special Summon 1 "Tenyi" monster from your Deck, except "Tenyi Spirit - Ashuna", also you cannot Special Summon monsters for the rest of this turn, except Wyrm monsters. |
| Tenyi Spirit - Suruya | If this card is sent to the GY as material for a Wyrm Synchro Monster: You can Special Summon 1 "Tenyi" Link Monster from your Extra Deck (but it cannot be used as Link Material), then you lose LP equal to its Link Rating x 1000. |
| Rite of Aramesir | You cannot activate the effects of monsters on the field the turn you activate this card, except Special Summoned monsters'. You can only activate 1 "Rite of Aramesir" per turn. |
| Wandering Gryphon Rider | When a card or effect is activated while you control an "Adventurer Token" (Quick Effect): You can shuffle this card into the Deck, and if you do, negate that activation, and if you do that, destroy that card. |
| Swordsoul Blackout | While that Token is in the Monster Zone, the player who Summoned it cannot Special Summon monsters from the Extra Deck, except Synchro Monsters. |
| Super Starslayer TY-PHON - Sky Crisis | While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. |
| S:P Little Knight | 2 Effect Monsters
 If this card is Link Summoned using a Fusion, Synchro, Xyz, or Link Monster as material: You can target 1 card on the field or in either GY; banish it, also your monsters cannot attack directly this turn. |
| Accesscode Talker | 2+ Effect Monsters
 Your opponent cannot activate cards or effects in response to this card's effect activations. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 55 cards in this build (v5.0). **String matching only** — §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "Swordsoul" | Swordsoul of Mo Ye, Swordsoul of Taia, Swordsoul Strategist Longyuan, Swordsoul Emergence, Swordsoul Grandmaster - Chixiao | name-string match — 19 copies across 8 cards: Swordsoul of Mo Ye, Swordsoul of Taia, Swordsoul Strategist Longyuan, Swordsoul Emergence, Swordsoul Blackout, Swordsoul Grandmaster - Chixiao, Swordsoul Supreme Sovereign - Chengying, Swordsoul Sinister Sovereign - Qixing Longyuan |
| "Swordsoul Token" | Swordsoul of Mo Ye, Swordsoul of Taia, Swordsoul Strategist Longyuan, Swordsoul Blackout | **NOT IN THIS BUILD — possible dead text (verify)** |
| "Adventurer Token" | Rite of Aramesir, Fateful Adventure, Water Enchantress of the Temple, Wandering Gryphon Rider | Token created by Rite of Aramesir (3 copies) — not a card in the list; live |
| "Fateful Adventure" | Rite of Aramesir | ✅ 1 copy in Main Deck |
| "Rite of Aramesir" | Water Enchantress of the Temple | ✅ 3 copies in Main Deck |
| Equip Spell that mentions "Adventurer Token" | Fateful Adventure | **NONE IN THIS BUILD — dead text** |
| Field Spell that mentions "Adventurer Token" | Water Enchantress of the Temple | **NONE IN THIS BUILD — dead text** |
| "Tenyi" | Tenyi Spirit - Ashuna, Tenyi Spirit - Suruya, Monk of the Tenyi | name-string match — 9 copies across 6 cards: Tenyi Spirit - Adhara, Tenyi Spirit - Vishuda, Tenyi Spirit - Ashuna, Tenyi Spirit - Suruya, Draco Berserker of the Tenyi, Monk of the Tenyi |
| "Primal Being Token" | Nibiru, the Primal Being | **NOT IN THIS BUILD — possible dead text (verify)** |

---

## 11. Strengths

- Nine Swordsoul monsters, three Emergence and three Rite of Aramesir (plus Fateful Adventure and Water Enchantress to find Rite): 11 one-card starters, 82.0% to open one in 5 cards.
- The Adventurer Token turns on every Tenyi without needing a Swordsoul card first.
- Chixiao and Chengying together negate and banish from a single activation.
- Evenly Matched, Feather Duster, Nibiru and 8 other hand traps for going second, plus Wandering Gryphon Rider as a negate once the Adventurer Token is out.
- Bonuses on Synchro Material (draw, send, 1200 damage) keep the hand full.

## 12. Weaknesses

- The Token lock delays Link and Xyz plays.
- Mo Ye and Longyuan each need another Swordsoul card or Wyrm in hand.
- Your own Effect Monsters (including Water Enchantress and Gryphon Rider) switch off the Tenyi self-Summons.
- Rite of Aramesir turns off Normal Summoned Mo Ye/Taia effects that turn, and the Adventurer Token can't make Chixiao, Baxia, Qixing Longyuan or Chaos Angel.
- Gryphon Rider's negate is gone once the Adventurer Token leaves the field.

## 13. Matchup notes

- Combo: Ash/Impermanence going first and second; Chixiao/Draco interrupt.
- Backrow: Harpie's Feather Duster, Vishuda bounce, Blackout.
- Boards: Evenly Matched ×2 + Nibiru.

---

## 14. Common AI misconceptions — master list

1. Swordsoul Tokens are Effect Monsters — FALSE: no effects.
2. The Adventurer Token is a Tuner or a Wyrm — FALSE: Fairy / EARTH / Level 4, non-Tuner, no effects.
3. Tenyi can be Summoned while you control Mo Ye — FALSE: Mo Ye is an Effect Monster.
4. Psychic End Punisher is DARK — FALSE: LIGHT Psychic.
5. Rite of Aramesir stops all monster effects that turn — FALSE: only effects of monsters on the field that weren't Special Summoned.
6. Wandering Gryphon Rider negates from the hand like a hand trap — FALSE: it must be on the field and you must control an Adventurer Token (text checked on Konami's database 2026-11-30; field use confirmed by GameSpot, Cardmarket and Pojo guides).
7. Incredible Ecclesia or Pot of Prosperity is in this list — FALSE: both cut in v5.0.

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Tenyi Spirit - Adhara | 1 | Unlimited | 3 | ✅ | Unlimited |
| Ash Blossom & Joyous Spring | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Bystial Magnamhut | 1 | **Limited** | 1 | ✅ | Limited |
| Swordsoul of Mo Ye | 3 | Unlimited | 3 | ✅ | Unlimited |
| Swordsoul of Taia | 3 | Unlimited | 3 | ✅ | Unlimited |
| Bystial Druiswurm | 1 | **Limited** | 1 | ✅ | Limited |
| Swordsoul Strategist Longyuan | 3 | Unlimited | 3 | ✅ | Unlimited |
| Tenyi Spirit - Vishuda | 2 | Unlimited | 3 | ✅ | Unlimited |
| Tenyi Spirit - Ashuna | 2 | Unlimited | 3 | ✅ | Unlimited |
| Tenyi Spirit - Suruya | 1 | Unlimited | 3 | ✅ | Unlimited |
| Ghost Ogre & Snow Rabbit | 1 | Unlimited | 3 | ✅ | Unlimited |
| Water Enchantress of the Temple | 1 | Unlimited | 3 | ✅ | Unlimited |
| Wandering Gryphon Rider | 1 | Unlimited | 3 | ✅ | Unlimited |
| Droll & Lock Bird | 1 | **Limited** | 1 | ✅ | Limited |
| Nibiru, the Primal Being | 1 | Unlimited | 3 | ✅ | Unlimited |
| Harpie's Feather Duster | 1 | **Limited** | 1 | ✅ | Limited |
| Swordsoul Emergence | 3 | Unlimited | 3 | ✅ | Unlimited |
| Rite of Aramesir | 3 | Unlimited | 3 | ✅ | Unlimited |
| Fateful Adventure | 1 | Unlimited | 3 | ✅ | Unlimited |
| Infinite Impermanence | 3 | Unlimited | 3 | ✅ | Unlimited |
| Swordsoul Blackout | 2 | Unlimited | 3 | ✅ | Unlimited |
| Evenly Matched | 2 | Unlimited | 3 | ✅ | Unlimited |
| Super Starslayer TY-PHON - Sky Crisis | 1 | Unlimited | 3 | ✅ | Unlimited |
| Draco Berserker of the Tenyi | 1 | Unlimited | 3 | ✅ | Unlimited |
| Swordsoul Grandmaster - Chixiao | 2 | Unlimited | 3 | ✅ | Unlimited |
| Swordsoul Supreme Sovereign - Chengying | 2 | Unlimited | 3 | ✅ | Unlimited |
| Baxia, Brightness of the Yang Zing | 2 | Unlimited | 3 | ✅ | Unlimited |
| Monk of the Tenyi | 1 | Unlimited | 3 | ✅ | Unlimited |
| Psychic End Punisher | 1 | Unlimited | 3 | ✅ | Unlimited |
| S:P Little Knight | 1 | Unlimited | 3 | ✅ | Limited |
| I:P Masquerena | 1 | Unlimited | 3 | ✅ | Unlimited |
| Accesscode Talker | 1 | Unlimited | 3 | ✅ | Unlimited |
| Swordsoul Sinister Sovereign - Qixing Longyuan | 1 | Unlimited | 3 | ✅ | Unlimited |
| Chaos Angel | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Tenyi Spirit - Adhara | 98159737 | Tuner | EARTH | Wyrm | 1 | 0 | 0 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner | FIRE | Zombie | 3 | 0 | 1800 |
| Bystial Magnamhut | 33854624 | Effect | DARK | Dragon | 6 | 2500 | 2000 |
| Swordsoul of Mo Ye | 20001443 | Effect | WATER | Wyrm | 4 | 1700 | 1800 |
| Swordsoul of Taia | 56495147 | Effect | WIND | Wyrm | 4 | 1800 | 1500 |
| Bystial Druiswurm | 6637331 | Effect | DARK | Dragon | 6 | 2500 | 2000 |
| Swordsoul Strategist Longyuan | 93490856 | Effect | FIRE | Wyrm | 6 | 1200 | 2300 |
| Tenyi Spirit - Vishuda | 23431858 | Effect | DARK | Wyrm | 7 | 1500 | 2500 |
| Tenyi Spirit - Ashuna | 87052196 | Effect | LIGHT | Wyrm | 7 | 1600 | 2600 |
| Tenyi Spirit - Suruya | 52854600 | Tuner | LIGHT | Wyrm | 4 | 1600 | 0 |
| Ghost Ogre & Snow Rabbit | 59438930 | Tuner | LIGHT | Psychic | 3 | 0 | 1800 |
| Droll & Lock Bird | 94145021 | Effect | WIND | Spellcaster | 1 | 0 | 0 |
| Nibiru, the Primal Being | 27204311 | Effect | LIGHT | Rock | 11 | 3000 | 600 |
| Water Enchantress of the Temple | 30680659 | Effect | WATER | Spellcaster | 3 | 1500 | 1200 |
| Wandering Gryphon Rider | 2563463 | Effect | WIND | Winged Beast | 7 | 2000 | 2800 |
| _Adventurer Token_ (made by Rite) | — | Token | EARTH | Fairy | 4 | 2000 | 2000 |
| Super Starslayer TY-PHON - Sky Crisis | 93039339 | Xyz | DARK | Fiend | Rank 12 | 2900 | 2900 |
| Draco Berserker of the Tenyi | 5041348 | Synchro | DARK | Wyrm | 8 | 3000 | 0 |
| Swordsoul Grandmaster - Chixiao | 69248256 | Synchro | LIGHT | Wyrm | 8 | 2800 | 1000 |
| Swordsoul Supreme Sovereign - Chengying | 96633955 | Synchro | WATER | Wyrm | 10 | 3000 | 3000 |
| Baxia, Brightness of the Yang Zing | 83755611 | Synchro | LIGHT | Wyrm | 8 | 2300 | 2600 |
| Monk of the Tenyi | 32519092 | Link | EARTH | Wyrm | Link-1 | 1000 | — |
| Psychic End Punisher | 60465049 | Synchro | LIGHT | Psychic | 11 | 3500 | 3500 |
| S:P Little Knight | 29301450 | Link | DARK | Warrior | Link-2 | 1600 | — |
| I:P Masquerena | 65741786 | Link | DARK | Cyberse | Link-2 | 800 | — |
| Accesscode Talker | 86066372 | Link | DARK | Cyberse | Link-4 | 2300 | — |
| Swordsoul Sinister Sovereign - Qixing Longyuan | 47710198 | Synchro | FIRE | Wyrm | 10 | 2900 | 2300 |
| Chaos Angel | 22850702 | Synchro | DARK | Fiend | 10 | 3500 | 2800 |

| Spell / Trap | Password | Type |
|---|---|---|
| Harpie's Feather Duster | 18144507 | Normal Spell |
| Swordsoul Emergence | 56465981 | Normal Spell |
| Rite of Aramesir | 3285551 | Normal Spell |
| Fateful Adventure | 39568067 | Continuous Spell |
| Infinite Impermanence | 10045474 | Normal Trap |
| Swordsoul Blackout | 14821890 | Normal Trap |
| Evenly Matched | 15693423 | Normal Trap |

---

## 17. NOT IN THIS BUILD registry

Cards that were in earlier versions of this deck. **None of them is in the current list**; never assume a copy is run. Their card text is not kept here: if one returns, pull it fresh from the API.

| Card | Was | Cut in | Note |
|---|---|---|---|
| Incredible Ecclesia, the Virtuous | ×3, Main | v5.0 | Replaced by the Adventurer engine. Password 55273560. Its self-Summon and Tribute were the going-second extender. |
| Pot of Prosperity | ×1, Main | v5.0 | Replaced by the Adventurer engine. Password 84211599 (TCG Limited). |
| Icejade Gymir Aegirine | ×1, Extra | v4.0 | Replaced by Chaos Angel (banish on Summon; protects Synchros from opponent's monster effects). |

---

## 18. AI error log (this deck lineage)

_No fabrications caught in this build. All card data came from API pulls — nothing was typed from memory._

- v5.0 session (2026-11-29): an earlier draft assumed Aluber the Jester of Despia was a LIGHT Fiend; it is a DARK Fairy. Not relevant to this list, logged for the suite.

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 5.0 | 2026-11-30 | Gryphon Rider negate location verified by web search (field). Adventurer engine added: +3 Rite of Aramesir, +1 Fateful Adventure, +1 Water Enchantress of the Temple, +1 Wandering Gryphon Rider. Cut 3 Incredible Ecclesia, 1 Pot of Prosperity; Suruya 2→1; Ghost Ogre 2→1. Extra unchanged. Line C rewritten. Projected 6.80 → 7.29. |
| 4.0 | 2026-11-17 | Extra Deck: Icejade Gymir Aegirine → Chaos Angel. Main Deck unchanged. |
| 3.0 | 2026-11-11 | Pot of Desires cut, Pot of Prosperity added; Suruya 3→2; Taia 2→3; Evenly Matched 3→2; Ghost Ogre 1→2. Extra: Knightmare Unicorn cut, Qixing Longyuan added. |
| 2.0 | 2026-10-26 | Full regeneration for the 2026-10-26 list from the bulk YGOPRODeck pull. |


_Content refresh 2026-11-12 (no list change, version unchanged): §5 engine roles, §7 additional facts, §8 game plan and sample lines, §11 strengths and §12 weaknesses synced with the site's rewritten visual guide._

_Content refresh 2026-11-17 (no list change, version unchanged): §8 game plan and sample lines, §7 additional facts, §11 strengths and §12 weaknesses synced with the site's visual guide for the 2026-11-17 list; stale references to cut cards removed. Removed the §2 note asking for the .ydk to be updated (the Vault .ydk now lists Chaos Angel)._

---

**Version 5.0 · list of 2026-11-30 · Main 40 / Extra 15 verified · card data YGOPRODeck API 2026-10-26 (v4.0 additions 2026-11-17, v5.0 additions 2026-11-30) · use this document as ground truth for this build in all future AI analyses.**
