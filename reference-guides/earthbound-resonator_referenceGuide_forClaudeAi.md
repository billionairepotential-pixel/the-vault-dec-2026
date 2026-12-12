# Resonator / Red Dragon Archfiend / Earthbound / Horus — AI-Consumable Reference Guide (v4.0)

| Field | Value |
|---|---|
| Version | **4.0** |
| Decklist date | 2026-11-14 (owner-approved changes to the 2026-11-11 list — **authoritative over any other source**) |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), raw JSON pulled 2026-10-26 for every card in this list; line-by-line SHA-256 check against the source confirmed no transcription drift. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). Cards added in v3.1 (Chicken Game, Terraforming) were pulled from the same API on 2026-11-11 or carried verbatim from sibling guides of this suite (2026-10-26 pull). Cards added in v4.0 (Red Dragon Archfiend's Chains, Red Nova Dragon - Burning Soul, Crimson Dragon Quetzalcoatl) were pulled from the same API on 2026-11-14. |
| Banlist data | `banlist_info` field from the same API pull (2026-10-26); consistent with the TCG F&L list effective 2026-10-19 for every card cross-checked against this project's notes. Re-check the live Konami list before events. v3.1: every added card was checked against Konami's Forbidden & Limited page (status updated 10/19/2026) on 2026-11-11; where that page and `banlist_info` disagree, Konami wins. v4.0: every added card was checked against Konami's Forbidden & Limited page (list of 10/19/2026) on 2026-11-14 — none is listed. The Magnificent Maestros cards were released on 2026-11-12, after that list, and are Unlimited until a later list says otherwise. |
| Lineage | Continues the Resonator/RDA/Horus lineage (last delivered: v3.1, list of 2026-11-11; last full card-by-card baseline: v2.0, list of 2026-10-26). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **King's Sarcophagus is a Continuous Spell** with exactly three effects: non-targeting destruction protection for Horus monsters; send 1 card from hand to GY → send 1 Horus monster from Deck to GY (up to four times per turn); once-per-turn battle removal. It has **no** "Special Summon a Horus from Deck" or "draw" clause (prior fabrications in this lineage).
2. **Hapi has two effects** in the 2026-10-26 data: GY self-Summon while you control King's Sarcophagus, and an on-opponent-removal trigger that adds or shuffles 2 banished/GY cards. (The v1.0 note that Hapi had only one effect is superseded by this verbatim text.)
3. **Earthbound Prisoner Stone Sweeper needs a card in a Field Zone** to Summon itself — since v3.1 Chicken Game (found by Terraforming) provides it; an opponent's Field Spell also works. Its discard-search works regardless.
4. **Most Resonator effects lock you to DARK (Dragon) Synchro Extra Deck Summons** for the turn. Super Polymerization targets (Garura, Mudragon), TY-PHON and S:P Little Knight are blocked on those turns — see §9. Red Nova Dragon - Burning Soul and Crimson Dragon Quetzalcoatl (v4.0) are DARK Dragon Synchros and stay legal under every lock.
5. **Scarred Dragon Archfiend's name becomes "Red Dragon Archfiend"** on the field and in the GY; **The Crimson King's does not** (it only searches an RDA-mentioning card and can Summon an RDA).
6. **Red Rising Dragon's GY effect needs two Level 1 "Resonator" monsters in your GY** — no Resonator in this list is Level 1 in the GY (Darkness Resonator's Level change only applies on the field). Treat that clause as dead text.
7. **Chicken Game is symmetrical.** The turn player — you or the opponent — can pay 1000 LP to draw 1, destroy it, or give the other player 1000 LP, and the player with the lowest LP takes no damage. It is not a "King's Sarcophagus" and does nothing for the Horus engine.
8. **Red Nova Dragon - Burning Soul is not "Red Nova Dragon".** Earthbound Immortal Red Nova cannot Summon it. Its materials are 2 Tuners + any 1 non-Tuner, or banish 2 Tuners + 1 RDA from your GY. Its add-from-GY effect is **once per Duel**.
9. **Crimson Dragon Quetzalcoatl is DARK** (Crimson Dragon is LIGHT and is not in this deck). After its revive effect you cannot Special Summon for the rest of the turn.
10. **Red Dragon Archfiend's Chains is a Continuous Trap** that negates (Tuners revealed + 1) Effect Monsters. Same-turn activation needs Red Dragon Archfiend itself in the Extra Deck.

---

## 2. Lineage & changes

v4.0 applies the owner-approved 2026-11-14 changes: two Red Dragon Archfiend's Chains replace one Earthbound Prisoner Stone Sweeper and one Super Polymerization, and in the Extra Deck Favorite HERO Flame Wingman and Swordsoul Supreme Sovereign - Chengying (neither Summonable under the Resonator locks) become Red Nova Dragon - Burning Soul and Crimson Dragon Quetzalcoatl. Interaction goes from 13 to 14 cards and going-second breakers from 4 to 5; the starter count is unchanged apart from the third Stone Sweeper.

**Programmatic diff vs the v3.1 list (2026-11-11):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Earthbound Prisoner Stone Sweeper | 3 | 2 | ↓ |
| Main | Super Polymerization | 3 | 2 | ↓ |
| Main | Red Dragon Archfiend's Chains | 0 | 2 | NEW |
| Extra | Favorite HERO Flame Wingman | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Swordsoul Supreme Sovereign - Chengying | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Red Nova Dragon - Burning Soul | 0 | 1 | NEW |
| Extra | Crimson Dragon Quetzalcoatl | 0 | 1 | NEW |

---

## 3. Deck overview

**Archetype:** DARK Dragon Synchro combo (Resonator → Red Dragon Archfiend family), with Earthbound Immortal Red Nova as a Level 12 shortcut and an independent Horus/King's Sarcophagus grind engine. Super Polymerization ×2 and Red Dragon Archfiend's Chains ×2 add instant-speed removal and negation.

**Engines:**
- **Resonator Tuners** (Soul, Crimson, Vision, Darkness) + **Resonator Call** ×3 search and swarm. **Bone Archfiend** and **Power Vice Dragon** are the non-Tuner bodies and Level adjusters; **Earthbound Prisoner Stone Sweeper** ×2 (Level 5) Summons itself while a card is in a Field Zone (Chicken Game, searched by Terraforming).
- **Red Dragon Archfiend family**: RDA, Scarred Dragon Archfiend (counts as RDA), The Crimson King, Red Rising Dragon, Hot Red Dragon Archfiend Abyss, Red Nova Dragon, Red Nova Dragon - Burning Soul, Red Supernova Dragon, plus Bystial Dis Pater (Dragon-material Level 10) and Crimson Dragon Quetzalcoatl (generic-material Level 12 DARK Dragon).
- **Crimson Gaia** ×2 searches RDA or any card that mentions it (most of this Main Deck qualifies, including Red Dragon Archfiend's Chains) and revives RDA from the GY on destruction.
- **Earthbound Immortal Red Nova** ×2: from hand or GY, banish itself (Quick Effect, Main Phase) and send an Earthbound Immortal or RDA from hand/face-up field to GY → Special Summon an "Earthbound" monster from Deck/Extra Deck, or **Red Nova Dragon** (treated as a Synchro Summon).
- **Horus**: Imsety ×3, Hapi ×1, King's Sarcophagus ×2. King's Sarcophagus's discard cost and Imsety's 2-card hand cost are **GY-enablers** for Vision Resonator, Bone Archfiend and Earthbound Immortal Red Nova.

**Going first vs. second:** Primarily a going-first combo deck ending on RDA-family negation/removal (Hot Red Abyss negate, Crimson King, Red Supernova). Going second it has Nibiru, 2 Super Polymerization, 2 Red Dragon Archfiend's Chains, 2 Impermanence and the Horus engine's removal-punish effects.

---

## 4. Decklist & count verification

**Main Deck: 40** = 25 Monsters + 11 Spells + 4 Traps ✅  
**Extra Deck: 15** = 11 Synchro + 1 Xyz + 1 Link + 2 Fusion ✅  
_Counts computed programmatically from the v4.0 list._

### Main Deck (40)

**Monsters (25)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 3 | Imsety, Glory of Horus | Effect | DARK / Spellcaster | 8 | 3000 / 1800 |
| 1 | Hapi, Guidance of Horus | Effect | WIND / Beast-Warrior | 8 | 2400 / 1600 |
| 2 | Bone Archfiend | Effect | DARK / Fiend | 4 | 1800 / 0 |
| 2 | Soul Resonator | Tuner | FIRE / Fiend | 3 | 500 / 200 |
| 3 | Ash Blossom & Joyous Spring | Tuner | FIRE / Zombie | 3 | 0 / 1800 |
| 1 | Crimson Resonator | Tuner | DARK / Fiend | 2 | 800 / 300 |
| 2 | Vision Resonator | Tuner | DARK / Fiend | 2 | 400 / 400 |
| 1 | Droll & Lock Bird | Effect | WIND / Spellcaster | 1 | 0 / 0 |
| 2 | Earthbound Prisoner Stone Sweeper | Effect | DARK / Fiend | 5 | 1600 / 1600 |
| 2 | Earthbound Immortal Red Nova | Effect | DARK / Fiend | 12 | 3500 / 3000 |
| 1 | Nibiru, the Primal Being | Effect | LIGHT / Rock | 11 | 3000 / 600 |
| 1 | Power Vice Dragon | Effect | DARK / Dragon | 5 | 2000 / 2400 |
| 1 | Darkness Resonator | Tuner | DARK / Fiend | 3 | 1300 / 300 |
| 1 | Effect Veiler | Tuner | LIGHT / Spellcaster | 1 | 0 / 0 |
| 2 | Ghost Ogre & Snow Rabbit | Tuner | LIGHT / Psychic | 3 | 0 / 1800 |

**Spells (11)**

| Qty | Card | Type |
|---|---|---|
| 2 | King's Sarcophagus | **Continuous Spell** |
| 2 | Crimson Gaia | **Continuous Spell** |
| 3 | Resonator Call | **Normal Spell** |
| 2 | Super Polymerization | **Quick-Play Spell** |
| 1 | Chicken Game | **Field Spell** |
| 1 | Terraforming | **Normal Spell** |

**Traps (4)**

| Qty | Card | Type |
|---|---|---|
| 2 | Infinite Impermanence | **Normal Trap** |
| 2 | Red Dragon Archfiend's Chains | **Continuous Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 1 | Red Supernova Dragon | Synchro | DARK / Dragon | Lv 12 | 4000 / 3000 | 3 Tuners + 1+ non-Tuner Synchro Monsters |
| 1 | The Crimson King | Synchro | DARK / Dragon | Lv 8 | 3000 / 2500 | 1 Tuner + 1+ non-Tuner DARK monsters |
| 1 | Bystial Dis Pater | Synchro | DARK / Dragon | Lv 10 | 3500 / 3500 | 1 Tuner + 1+ non-Tuner Dragon monsters |
| 1 | Hot Red Dragon Archfiend Abyss | Synchro | DARK / Dragon | Lv 9 | 3200 / 2500 | 1 Tuner + 1 non-Tuner DARK Dragon Synchro Monster |
| 1 | Scarred Dragon Archfiend | Synchro | DARK / Dragon | Lv 8 | 3000 / 2500 | 1 Tuner + 1+ non-Tuner DARK monsters |
| 1 | Red Dragon Archfiend | Synchro | DARK / Dragon | Lv 8 | 3000 / 2000 | 1 Tuner + 1 or more non-Tuner monsters |
| 2 | Red Rising Dragon | Synchro | DARK / Dragon | Lv 6 | 2100 / 1600 | 1 Fiend Tuner + 1+ non-Tuner monsters |
| 1 | Red Nova Dragon | Synchro | DARK / Dragon | Lv 12 | 3500 / 3000 | 2 Tuners + "Red Dragon Archfiend" |
| 1 | Super Starslayer TY-PHON - Sky Crisis | Xyz | DARK / Fiend | Rank 12 | 2900 / 2900 | 2 Level 12 monsters |
| 1 | S:P Little Knight | Link | DARK / Warrior | Link-2 | 1600 / — | 2 Effect Monsters |
| 1 | Garura, Wings of Resonant Life | Fusion | DARK / Winged Beast | Lv 6 | 1500 / 2400 | 2 monsters with the same Type and Attribute, but different names |
| 1 | Mudragon of the Swamp | Fusion | WATER / Wyrm | Lv 4 | 1900 / 1600 | 2 monsters with the same Attribute but different Types |
| 1 | Red Nova Dragon - Burning Soul | Synchro | DARK / Dragon | Lv 12 | 3500 / 3000 | 2 Tuners + 1 non-Tuner |
| 1 | Crimson Dragon Quetzalcoatl | Synchro | DARK / Dragon | Lv 12 | 0 / 0 | 1 Tuner + 1+ non-Tuners |

---

## 5. Engine map

**Resonator Tuners & search** — Soul Resonator ×2, Crimson Resonator ×1, Vision Resonator ×2, Darkness Resonator ×1, Resonator Call ×3
: Fiend Tuners that search, swarm and adjust Levels.

**Non-Tuner bodies & enablers** — Bone Archfiend ×2, Power Vice Dragon ×1, Earthbound Prisoner Stone Sweeper ×2, Chicken Game ×1, Terraforming ×1
: Self-Summoning Fiends/Dragon that feed Synchro math.

**Red Dragon Archfiend support** — Crimson Gaia ×2, Earthbound Immortal Red Nova ×2, Red Dragon Archfiend's Chains ×2
: RDA search/revival and the Earthbound Level 12 shortcut.

**DARK Dragon Synchro Extra Deck** — Red Dragon Archfiend ×1, Scarred Dragon Archfiend ×1, The Crimson King ×1, Red Rising Dragon ×2, Hot Red Dragon Archfiend Abyss ×1, Red Nova Dragon ×1, Red Supernova Dragon ×1, Bystial Dis Pater ×1, Red Nova Dragon - Burning Soul ×1, Crimson Dragon Quetzalcoatl ×1
: The RDA family and Dragon-material Synchros.

**Horus engine** — Imsety, Glory of Horus ×3, Hapi, Guidance of Horus ×1, King's Sarcophagus ×2
: Independent grind engine; its hand costs feed the Resonator GY effects.

**Super Polymerization package** — Super Polymerization ×2, Garura, Wings of Resonant Life ×1, Mudragon of the Swamp ×1
: Instant-speed steal-fuse removal.

**Generic Main Deck staples** — Ash Blossom & Joyous Spring ×3, Droll & Lock Bird ×1, Nibiru, the Primal Being ×1, Infinite Impermanence ×2, Effect Veiler ×1, Ghost Ogre & Snow Rabbit ×2

**Generic Extra Deck toolbox** — Super Starslayer TY-PHON - Sky Crisis ×1, S:P Little Knight ×1

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text._

### 6.1 Resonator Tuners & search

#### Soul Resonator — ×2

- Password **62991792** · Tuner · FIRE · Fiend · Level 3 · ATK 500 / DEF 200 · TCG release 2023-09-21 · TCG F&L: **Unlimited**

> If this card is Normal or Special Summoned: You can add 1 Level 4 or lower Fiend monster from your Deck to your hand, except "Soul Resonator", also you cannot Special Summon monsters from the Extra Deck for the rest of this turn, except DARK Synchro Monsters. If a card(s) you control would be destroyed by card effect, while you control "Red Dragon Archfiend" or a Synchro Monster that mentions it, you can banish this card from your GY instead. You can only use each effect of "Soul Resonator" once per turn.

**Notes:**
- FIRE (not DARK) Fiend Tuner, Level 3. Search: any Level 4 or lower Fiend except itself — Bone Archfiend, Crimson/Vision/Darkness Resonator.
- Its search locks you to **DARK Synchro** Extra Deck Summons for the turn.
- GY protection needs you to control RDA or a Synchro that mentions it (Scarred counts as RDA; The Crimson King and Red Nova Dragon mention it).

#### Crimson Resonator — ×1

- Password **34761841** · Tuner · DARK · Fiend · Level 2 · ATK 800 / DEF 300 · TCG release 2020-04-30 · TCG F&L: **Unlimited**

> If you control no monsters: You can Special Summon this card from your hand. If the only other monster you control is exactly 1 DARK Dragon Synchro Monster: You can Special Summon up to 2 "Resonator" monsters from your hand or Deck, except "Crimson Resonator". You can only use each effect of "Crimson Resonator" once per turn. You cannot Special Summon monsters from the Extra Deck, except DARK Dragon Synchro Monsters, the turn you activate either of this card's effects.

**Notes:**
- Second effect needs the **only other monster** you control to be exactly 1 DARK Dragon Synchro; Summons up to 2 Resonators from hand **or Deck**.
- Either effect locks you to DARK Dragon Synchros for the turn.

#### Vision Resonator — ×2

- Password **98396890** · Tuner · DARK · Fiend · Level 2 · ATK 400 / DEF 400 · TCG release 2023-09-21 · TCG F&L: **Unlimited**

> If a Level 5 or higher DARK monster is on the field, you can Special Summon this card (from your hand). You can only Special Summon "Vision Resonator" once per turn this way. If this card is sent to the GY: You can add 1 Spell/Trap that mentions "Red Dragon Archfiend" from your Deck to your hand. You can only use this effect of "Vision Resonator" once per turn.

**Notes:**
- "If this card is sent to the GY" — any location, any cause. King's Sarcophagus's discard cost, Imsety's hand cost, Bone Archfiend's Tuner-send and Synchro material all trigger it.
- Search target: a Spell/Trap that mentions RDA — **Crimson Gaia** or **Red Dragon Archfiend's Chains** in this list.

#### Darkness Resonator — ×1

- Password **83445539** · Tuner · DARK · Fiend · Level 3 · ATK 1300 / DEF 300 · TCG release 2026-05-07 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-05-07) — high fabrication risk, re-verify each session

> You can reveal 1 "Red Dragon Archfiend" in your Extra Deck; Special Summon this card from your hand, also you cannot Special Summon from the Extra Deck for the rest of this turn, except Synchro Monsters. If this card is Special Summoned: You can activate this effect; during your Main Phase this turn, you can Normal Summon 1 "Resonator" monster, in addition to your Normal Summon/Set (you can only gain this effect once per turn). You can target any number of Tuners you control; change their Levels to 1. You can only use each effect of "Darkness Resonator" once per turn.

**Notes:**
- TCG 2026-05-07: recent print, re-verify each session.
- Reveal RDA in Extra Deck to Summon itself (locks you to Synchro Monsters from the Extra Deck). Grants an extra Resonator Normal Summon. Third effect sets any number of your Tuners to Level 1 — the enabler for Hot Red Abyss (8 + 1) and Red Supernova (8 + three Tuners totaling 4).

#### Resonator Call — ×3

- Password **23008320** · **Normal Spell** · TCG release 2011-04-30 · TCG F&L: **Unlimited**

> Add 1 "Resonator" monster from your Deck to your hand.

**Notes:**
- Normal Spell: add any "Resonator" monster from Deck. Red Rising Dragon is **not** a "Resonator" card by name.

### 6.2 Non-Tuner bodies & enablers

#### Bone Archfiend — ×2

- Password **25784595** · Effect · DARK · Fiend · Level 4 · ATK 1800 / DEF 0 · TCG release 2023-09-21 · TCG F&L: **Unlimited**

> If this card is in your hand or GY: You can send 1 other card from your hand or field to the GY; Special Summon this card, also you cannot Special Summon monsters from the Extra Deck for the rest of this turn, except DARK Dragon Synchro Monsters. You can target 1 face-up monster you control that has a Level; send 1 Fiend Tuner from your hand or Deck to the GY, and if you do, increase or decrease that monster's Level by 1. You can only use each effect of "Bone Archfiend" once per turn.

**Notes:**
- DARK Fiend Level 4 non-Tuner. Hand **or GY** self-Summon by sending 1 other card from hand/field (DARK Dragon Synchro lock).
- Second effect sends a Fiend Tuner from hand or Deck to the GY to move a monster's Level ±1 — sending Vision Resonator also triggers Vision's search.

#### Power Vice Dragon — ×1

- Password **19434243** · Effect · DARK · Dragon · Level 5 · ATK 2000 / DEF 2400 · TCG release 2026-05-07 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-05-07) — high fabrication risk, re-verify each session

> A "Red Dragon Archfiend" that was Synchro Summoned using this card as material cannot be destroyed by battle. You can only use each of the following effects of "Power Vice Dragon" once per turn. If you control no monsters, or all monsters you control are DARK Synchro Monsters: You can Special Summon this card from your hand. If this card is Special Summoned: You can add 1 "Resonator" monster from your Deck to your hand, also you cannot Special Summon from the Extra Deck for the rest of this turn, except DARK Synchro Monsters.

**Notes:**
- TCG 2026-05-07: recent print, re-verify each session. DARK Dragon Level 5.
- Summon condition: you control no monsters, or **all** your monsters are DARK Synchros. On Special Summon: add a Resonator (DARK Synchro lock). An RDA Synchro Summoned using it can't be destroyed by battle.

#### Earthbound Prisoner Stone Sweeper — ×2

- Password **72323266** · Effect · DARK · Fiend · Level 5 · ATK 1600 / DEF 1600 · TCG release 2024-01-18 · TCG F&L: **Unlimited**

> If there is a card in a Field Zone, you can Special Summon this card (from your hand). You can only Special Summon "Earthbound Prisoner Stone Sweeper" once per turn this way. You can discard this card; add 1 Level 3 or lower Fiend Tuner from your Deck to your hand, also you cannot Special Summon from the Extra Deck for the rest of this turn, except Fusion or Synchro Monsters. You can only use this effect of "Earthbound Prisoner Stone Sweeper" once per turn.

**Notes:**
- Self-Summon requires a card in **a** Field Zone (either player). Chicken Game (plus Terraforming) is the in-deck enabler since v3.1.
- Discard itself: add a Level 3 or lower Fiend Tuner (Soul, Crimson, Vision, Darkness); locks you to Fusion or Synchro Extra Deck Summons — compatible with Super Polymerization.

#### Chicken Game — ×1

- Password **67616300** · **Field Spell** · TCG release 2015-08-06 · TCG F&L: **Limited** (OCG: Unlimited — do not import)

> The player with the lowest LP takes no damage. Once per turn, during the Main Phase: The turn player can pay 1000 LP, then activate 1 of these effects;
> ● Draw 1 card.
> ● Destroy this card.
> ● Your opponent gains 1000 LP.
> Neither player can activate cards or effects in response to this effect's activation.

**Notes:**
- New in v3.1. TCG **Limited**. Field Spell: its job here is to put a card in a Field Zone so Earthbound Prisoner Stone Sweeper can Summon itself.
- Once per turn in the Main Phase the **turn player** can pay 1000 LP to draw 1 card, destroy this card, or give the opponent 1000 LP; nobody can respond. The opponent can use it on their turn too.
- The player with the lowest LP takes no damage — this can block your own attacks while you are ahead on LP.

#### Terraforming — ×1

- Password **73628505** · **Normal Spell** · TCG release 2003-07-18 · TCG F&L: **Limited**

> Add 1 Field Spell from your Deck to your hand.

**Notes:**
- New in v3.1. TCG **Limited**. Chicken Game is the only Field Spell in the deck, so that is what it finds.

**Standing notes (all decks):**
- Adds any Field Spell from Deck. TCG: **Limited**.

### 6.3 Red Dragon Archfiend support

#### Crimson Gaia — ×2

- Password **98173209** · **Continuous Spell** · TCG release 2023-09-21 · TCG F&L: **Unlimited**

> During your Main Phase: You can add 1 "Red Dragon Archfiend" or 1 card that mentions it from your Deck or GY to your hand, except "Crimson Gaia". When your "Red Dragon Archfiend" declares an attack: You can change all monsters your opponent controls to face-down Defense Position. If a monster(s) on the field is destroyed by battle or card effect: You can Special Summon 1 "Red Dragon Archfiend" from your GY. You can only use each effect of "Crimson Gaia" once per turn.

**Notes:**
- Continuous Spell. Main Phase search (Deck **or GY**): RDA itself can only be picked up from the GY (a Synchro added to the hand returns to the Extra Deck), so the practical targets are Main Deck cards that **mention** RDA — Soul, Vision, Darkness Resonator, Power Vice Dragon, Earthbound Immortal Red Nova and Red Dragon Archfiend's Chains; the other Crimson Gaia is excluded ("except Crimson Gaia").
- Revives RDA from your GY whenever any monster on the field is destroyed (Scarred Dragon Archfiend in the GY is named RDA).

#### Earthbound Immortal Red Nova — ×2

- Password **5267507** · Effect · DARK · Fiend · Level 12 · ATK 3500 / DEF 3000 · TCG release 2025-03-13 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-03-13) — high fabrication risk, re-verify each session

> There can only be 1 "Earthbound Immortal" monster on the field. During the Main Phase (Quick Effect): You can banish this card from your hand or GY; send 1 "Earthbound Immortal" monster or "Red Dragon Archfiend" from your hand or face-up Monster Zone to the GY, then you can apply 1 of these effects.
> ● Special Summon 1 "Earthbound" monster from your Deck or Extra Deck.
> ● Special Summon 1 "Red Nova Dragon" from your Extra Deck. (This is treated as a Synchro Summon.)
> You can only use this effect of "Earthbound Immortal Red Nova" once per turn.

**Notes:**
- Only 1 "Earthbound Immortal" can be on the field.
- Quick Effect in either Main Phase, from hand **or GY**: banish itself, send an Earthbound Immortal (e.g. the other Red Nova in hand) or an RDA (Scarred counts) from hand/face-up field to the GY, then Summon an "Earthbound" monster from Deck/Extra Deck (Stone Sweeper, Red Nova itself) or **Red Nova Dragon** (treated as a Synchro Summon).
- Sending Scarred Dragon Archfiend from the field this way triggers Scarred's own "sent from the Monster Zone to the GY" effect.

#### Red Dragon Archfiend's Chains — ×2

- Password **92936364** · **Continuous Trap** · TCG release 2026-11-12 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-11-12) — high fabrication risk, re-verify each session

> You can activate this card the turn it was Set, by revealing 1 "Red Dragon Archfiend" in your Extra Deck. Activate this card by revealing any number of monsters in your hand, then target Effect Monsters your opponent controls equal to the number of Tuners revealed +1; those monsters lose 100 ATK for each card revealed, also their effects are negated. If none of those monsters are on the field, destroy this card. You can only activate 1 "Red Dragon Archfiend's Chains" per turn.

**Notes:**
- New in v4.0 (2 copies), Magnificent Maestros (TCG 2026-11-12). **Continuous Trap.** It mentions "Red Dragon Archfiend", so Crimson Gaia, Vision Resonator and The Crimson King search it.
- Can be activated the turn it is Set by revealing **Red Dragon Archfiend** in your Extra Deck (the ×1 copy; Scarred Dragon Archfiend is not named RDA in the Extra Deck).
- Reveal any number of monsters in your hand → target opposing Effect Monsters equal to the **Tuners revealed + 1**. They are negated and lose 100 ATK per revealed card. Tuners here: every Resonator, Ash Blossom, Ghost Ogre, Effect Veiler.
- It targets. If none of the targets are on the field it destroys itself. One activation per turn.

### 6.4 DARK Dragon Synchro Extra Deck

#### Red Dragon Archfiend — ×1

- Password **70902743** · Synchro · DARK · Dragon · Level 8 · ATK 3000 / DEF 2000 · TCG release 2008-08-18 · TCG F&L: **Unlimited**

> 1 Tuner + 1 or more non-Tuner monsters
> After damage calculation, if this card attacks a Defense Position monster your opponent controls: Destroy all Defense Position monsters your opponent controls. During your End Phase: Destroy all other monsters you control that did not declare an attack this turn. This card must be face-up on the field to activate and to resolve this effect.

**Notes:**
- Battle-destroys all opponent Defense Position monsters after attacking one; End Phase destroys your other monsters that didn't attack — plan board order.

#### Scarred Dragon Archfiend — ×1

- Password **87451661** · Synchro · DARK · Dragon · Level 8 · ATK 3000 / DEF 2500 · TCG release 2023-09-21 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner DARK monsters
> This card's name becomes "Red Dragon Archfiend" while on the field or in the GY. If this card is sent from the Monster Zone to the GY: You can Special Summon 1 "Red Dragon Archfiend" from your Extra Deck (this is treated as a Synchro Summon), then, if this card was sent to the GY as Synchro Material for a DARK Dragon Synchro Monster, you can destroy all Attack Position monsters your opponent controls. You can only use this effect of "Scarred Dragon Archfiend" once per turn.

**Notes:**
- Name is "Red Dragon Archfiend" on the field and in the GY — counts for Red Nova Dragon's material, Earthbound Immortal Red Nova's send, Crimson Gaia's revival, Soul Resonator's protection.
- When sent from the Monster Zone to the GY: Summon RDA from the Extra Deck (treated as Synchro); if it was material for a DARK Dragon Synchro, also destroy all opponent Attack Position monsters.

#### The Crimson King — ×1

- Password **67809530** · Synchro · DARK · Dragon · Level 8 · ATK 3000 / DEF 2500 · TCG release 2026-05-07 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-05-07) — high fabrication risk, re-verify each session

> 1 Tuner + 1+ non-Tuner DARK monsters
> If this card is Synchro Summoned: You can add 1 card that mentions "Red Dragon Archfiend" from your Deck to your hand. When your opponent activates a monster effect (Quick Effect): You can banish this card you control; Special Summon 1 "Red Dragon Archfiend" from your Extra Deck (this is treated as a Synchro Summon), and if you do, its ATK becomes doubled, also it cannot be destroyed by your opponent's card effects. You can only use each effect of "The Crimson King" once per turn.

**Notes:**
- TCG 2026-05-07: recent print, re-verify each session. Its name does **not** become RDA.
- On Synchro Summon: add a card that mentions RDA. When the opponent activates a monster effect: banish itself → Summon RDA from Extra Deck with doubled ATK and immunity to opponent destruction effects.

#### Red Rising Dragon — ×2

- Password **66141736** · Synchro · DARK · Dragon · Level 6 · ATK 2100 / DEF 1600 · TCG release 2019-01-31 · TCG F&L: **Unlimited**

> 1 Fiend Tuner + 1+ non-Tuner monsters
> When this card is Synchro Summoned: You can target 1 "Resonator" monster in your GY; Special Summon it. You cannot Special Summon monsters from the Extra Deck the turn you activate this effect, except DARK Dragon Synchro Monsters. During your Main Phase, except the turn this card was sent to the GY: You can banish this card from your GY, then target 2 Level 1 "Resonator" monsters in your GY; Special Summon both.

**Notes:**
- 1 **Fiend** Tuner + non-Tuners, Level 6: e.g. Crimson/Vision Resonator (2) + Bone Archfiend (4). On Synchro Summon: revive a Resonator from GY (DARK Dragon Synchro lock).
- GY effect needs two **Level 1** Resonators in the GY — none in this list (dead text).

#### Hot Red Dragon Archfiend Abyss — ×1

- Password **9753964** · Synchro · DARK · Dragon · Level 9 · ATK 3200 / DEF 2500 · TCG release 2015-10-01 · TCG F&L: **Unlimited**

> 1 Tuner + 1 non-Tuner DARK Dragon Synchro Monster
> (Quick Effect): You can target 1 face-up card your opponent controls; negate its effects until the end of this turn. When this card inflicts battle damage to your opponent: You can target 1 Tuner in your GY; Special Summon it in Defense Position. You can only use each effect of "Hot Red Dragon Archfiend Abyss" once per turn.

**Notes:**
- Material: 1 Tuner + exactly 1 non-Tuner **DARK Dragon Synchro**, Level 9 — RDA/Scarred/Crimson King (8) + a Level 1 Tuner (Darkness Resonator), or Red Rising (6) + Darkness Resonator (3). Quick-Effect negate of 1 face-up card.

#### Red Nova Dragon — ×1

- Password **97489701** · Synchro · DARK · Dragon · Level 12 · ATK 3500 / DEF 3000 · TCG release 2010-11-02 · TCG F&L: **Unlimited**

> 2 Tuners + "Red Dragon Archfiend"
> This card gains 500 ATK for each Tuner monster in your Graveyard. Cannot be destroyed by an opponent's card effects. When an opponent's monster declares an attack: You can target the attacking monster; banish this card, and if you do, negate that attack. During the next End Phase: Special Summon this card banished by this effect.

**Notes:**
- Printed materials 2 Tuners + "Red Dragon Archfiend" (Scarred counts on the field). Earthbound Immortal Red Nova can Summon it directly (treated as a Synchro Summon).

#### Red Supernova Dragon — ×1

- Password **99585850** · Synchro · DARK · Dragon · Level 12 · ATK 4000 / DEF 3000 · TCG release 2021-04-15 · TCG F&L: **Unlimited**

> 3 Tuners + 1+ non-Tuner Synchro Monsters
> Must first be Synchro Summoned. Gains 500 ATK for each Tuner in your GY. Cannot be destroyed by your opponent's card effects. Once per turn, when your opponent's monster effect is activated, or when an opponent's monster declares an attack (Quick Effect): You can activate this effect; banish this card, also banish all cards your opponent controls. Once per turn, during your next End Phase after this card was banished by its own effect: Special Summon this banished card.

**Notes:**
- 3 Tuners + 1+ non-Tuner Synchro, Level 12, **must first be Synchro Summoned** — e.g. RDA (8) + three Tuners set to Level 1 by Darkness Resonator plus another (1+1+2).

#### Bystial Dis Pater — ×1

- Password **27572350** · Synchro · DARK · Dragon · Level 10 · ATK 3500 / DEF 3500 · TCG release 2023-05-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner Dragon monsters
> You can target 1 banished LIGHT or DARK monster; Special Summon it to your field. When your opponent activates a monster effect (Quick Effect): You can target 1 banished card; shuffle it into the Deck, then if you shuffled it into your Deck, destroy that monster, or if you shuffled it into your opponent's Deck, negate that activated effect. You can only use each effect of "Bystial Dis Pater" once per turn.

**Notes:**
- Level 10, 1 Tuner + 1+ non-Tuner **Dragons**: e.g. RDA (8) + Crimson/Vision Resonator (2). Its first effect can Summon a banished LIGHT/DARK monster — Earthbound Immortal Red Nova banishes itself.

#### Red Nova Dragon - Burning Soul — ×1

- Password **65541655** · Synchro · DARK · Dragon · Level 12 · ATK 3500 / DEF 3000 · TCG release 2026-11-12 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-11-12) — high fabrication risk, re-verify each session

> 2 Tuners + 1 non-Tuner
> Must be either Synchro Summoned, or Special Summoned (from your Extra Deck) by banishing 2 Tuners and 1 "Red Dragon Archfiend" from your GY. Cannot be destroyed by card effects. If this card is Special Summoned: You can add 1 card from your GY to your hand, and if you do, this card gains 2000 ATK. You can only use this effect of "Red Nova Dragon - Burning Soul" once per Duel, and only if you have Synchro Summoned "Red Dragon Archfiend".

**Notes:**
- New in v4.0, Magnificent Maestros (TCG 2026-11-12). DARK / Dragon / Synchro / Level 12 / 3500 / 3000. Materials **2 Tuners + 1 non-Tuner** — any non-Tuner, unlike Red Nova Dragon. Example: a Level 8 Synchro or Imsety (8) + Crimson Resonator (2) + Vision Resonator (2).
- Alternative: Special Summon it from the Extra Deck by banishing 2 Tuners and 1 "Red Dragon Archfiend" from your GY (Scarred Dragon Archfiend is named RDA in the GY). This uses up the RDA that Crimson Gaia would revive and the Tuners Red Nova Dragon counts.
- Cannot be destroyed by card effects (either player's). **Once per Duel**, when Special Summoned and only if you have Synchro Summoned "Red Dragon Archfiend": add any 1 card from your GY to your hand and gain 2000 ATK (5500). Whether a Synchro Summoned Scarred Dragon Archfiend satisfies that condition is a ruling question **(ruling — verify)**.
- Its name is not "Red Nova Dragon": Earthbound Immortal Red Nova **cannot** Summon it. DARK Dragon Synchro, so it is legal under every Resonator lock.

#### Crimson Dragon Quetzalcoatl — ×1

- Password **29053656** · Synchro · DARK · Dragon · Level 12 · ATK 0 / DEF 0 · TCG release 2026-11-12 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-11-12) — high fabrication risk, re-verify each session

> 1 Tuner + 1+ non-Tuners
> Gains ATK equal to the total original ATK of all other Synchro Monsters you control. You can only use each of the following effects of "Crimson Dragon Quetzalcoatl" once per turn. If this card is Synchro Summoned: You can Special Summon as many Dragon Synchro Monsters from your GY as possible, also you cannot Special Summon for the rest of this turn. When your opponent activates a monster effect (Quick Effect): You can return 1 other Dragon Synchro Monster you control to the Extra Deck, and if you do, negate that activation.

**Notes:**
- New in v4.0, Magnificent Maestros (TCG 2026-11-12). **DARK** / Dragon / Synchro / Level 12 / 0 / 0. Materials 1 Tuner + 1+ non-Tuners (generic): Hot Red Dragon Archfiend Abyss (9) + Soul Resonator (3), or Bystial Dis Pater (10) + a Level 2 Tuner. Legal under every Resonator lock.
- If Synchro Summoned: Special Summon as many Dragon Synchros from your GY as possible — the Synchros you just used as material come straight back — then you cannot Special Summon for the rest of that turn. Make it your last Summon. Monsters that were not properly Summoned first cannot be revived.
- Quick Effect when the opponent activates a monster effect: return 1 **other** Dragon Synchro you control to the Extra Deck and negate. Gains ATK equal to the original ATK of your other Synchros.
- Crimson Dragon is not in this deck; Quetzalcoatl is Synchro Summoned with materials here. It does not mention RDA, so nothing searches for or around it.

### 6.5 Horus engine

#### Imsety, Glory of Horus — ×3

- Password **84941194** · Effect · DARK · Spellcaster · Level 8 · ATK 3000 / DEF 1800 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> If you control "King's Sarcophagus", you can Special Summon this card (from your GY). You can only Special Summon "Imsety, Glory of Horus" once per turn this way. You can only use each of the following effects of "Imsety, Glory of Horus" once per turn. You can send 2 cards from your hand to the GY, including this card; add 1 "King's Sarcophagus" from your Deck to your hand, then you can draw 1 card. If another card(s) you control leaves the field by an opponent's card effect, while this card is in your Monster Zone (except during the Damage Step): You can send 1 card on the field to the GY.

**Notes:**
- DARK Spellcaster Level 8, 3000/1800. Cost: send 2 cards from hand including itself → add King's Sarcophagus, then may draw 1. The second card is a free GY enabler (Vision Resonator, Bone Archfiend, Earthbound Immortal Red Nova).
- GY self-Summon while you control King's Sarcophagus (once per turn this way).

#### Hapi, Guidance of Horus — ×1

- Password **47330808** · Effect · WIND · Beast-Warrior · Level 8 · ATK 2400 / DEF 1600 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> If you control "King's Sarcophagus", you can Special Summon this card (from your GY). You can only Special Summon "Hapi, Guidance of Horus" once per turn this way. If another card(s) you control leaves the field by an opponent's card effect, while this card is in your Monster Zone (except during the Damage Step): You can target 2 cards that are banished and/or in the GYs; either add both to the hand or shuffle both into the Deck. You can only use this effect of "Hapi, Guidance of Horus" once per turn.

**Notes:**
- WIND Beast-Warrior Level 8, 2400/1600. GY self-Summon while you control King's Sarcophagus; if another card you control leaves by an opponent's effect, target 2 banished/GY cards and add both or shuffle both.

#### King's Sarcophagus — ×2

- Password **16528181** · **Continuous Spell** · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> "Horus" monsters you control cannot be destroyed by card effects that do not target them. You can send 1 card from your hand to the GY; send 1 "Horus" monster from your Deck to the GY. You can only use this effect of "King's Sarcophagus" up to four times per turn. Once per turn, at the start of the Damage Step, if your "Horus" monster battles an opponent's monster: You can send that opponent's monster to the GY.

**Notes:**
- Continuous Spell. The discard-to-mill effect can be used up to four times per turn — each discard can be a Vision Resonator / Bone Archfiend / Earthbound Immortal Red Nova you want in the GY.

### 6.6 Super Polymerization package

#### Super Polymerization — ×2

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

#### Droll & Lock Bird — ×1

- Password **94145021** · Effect · WIND · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-11-06 · TCG F&L: **Limited**

> If a card(s) is added from the Main Deck to your opponent's hand, except during the Draw Phase (Quick Effect): You can send this card from your hand to the GY; for the rest of this turn, cards cannot be added from either player's Main Deck to the hand.

**Standing notes (all decks):**
- Triggers only after a card is added from the Main Deck to the opponent's hand outside the Draw Phase; then locks Main-Deck-to-hand adds for **both** players for the rest of the turn.
- TCG: **Limited** (moved from Semi-Limited on the 2026-10-19 list). WIND / Spellcaster / Level 1 / 0 / 0.

#### Nibiru, the Primal Being — ×1

- Password **27204311** · Effect · LIGHT · Rock · Level 11 · ATK 3000 / DEF 600 · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> During the Main Phase, if your opponent Normal or Special Summoned 5 or more monsters this turn (Quick Effect): You can Tribute as many face-up monsters on the field as possible, and if you do, Special Summon this card from your hand, then Special Summon 1 "Primal Being Token" (Rock/LIGHT/Level 11/ATK ?/DEF ?) to your opponent's field. (This Token's ATK/DEF become the combined original ATK/DEF of the Tributed monsters.) You can only use this effect of "Nibiru, the Primal Being" once per turn.

**Standing notes (all decks):**
- Needs the opponent to have Normal/Special Summoned 5+ monsters this turn, during the Main Phase. Tributes **as many face-up monsters on the field as possible — yours included**, then gives the opponent a Primal Being Token. LIGHT / Rock / Level 11 / 3000 / 600.

#### Infinite Impermanence — ×2

- Password **10045474** · **Normal Trap** · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> Target 1 face-up monster your opponent controls; negate its effects (until the end of this turn), then, if this card was Set before activation and is on the field at resolution, for the rest of this turn all other Spell/Trap effects in this column are negated. If you control no cards, you can activate this card from your hand.

**Standing notes (all decks):**
- Negates a face-up opponent monster's effects until end of turn. Hand activation only if you control **no cards**.
- Column lock applies only if it was **Set before activation AND is still on the field when it resolves** — hand activation never gives the lock, and the lock also negates **your own** Spell/Trap effects in that column. No ATK/DEF clause, no banish clause (both are common fabrications).

#### Effect Veiler — ×1

- Password **97268402** · Tuner · LIGHT · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-08-07 · TCG F&L: **Unlimited**

> During your opponent's Main Phase (Quick Effect): You can send this card from your hand to the GY, then target 1 Effect Monster your opponent controls; negate the effects of that face-up monster your opponent controls, until the end of this turn.

**Standing notes (all decks):**
- Opponent's Main Phase only. Negates the targeted face-up monster's effects until end of turn; the text negates the monster's effects, not a card activation.

#### Ghost Ogre & Snow Rabbit — ×2

- Password **59438930** · Tuner · LIGHT · Psychic · Level 3 · ATK 0 / DEF 1800 · TCG release 2015-05-14 · TCG F&L: **Unlimited**

> When a monster on the field activates its effect, or when a Spell/Trap that is already face-up on the field activates its effect (Quick Effect): You can send this card from your hand or field to the GY; destroy that card on the field. You can only use this effect of "Ghost Ogre & Snow Rabbit" once per turn.

**Standing notes (all decks):**
- Destroys (does not negate) a monster activating its effect on the field, or an already face-up Spell/Trap activating its effect. Usable from hand or field. Once per turn.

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

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Lock map:** Soul Resonator → DARK Synchro only; Crimson Resonator, Bone Archfiend, Red Rising → DARK Dragon Synchro only; Power Vice → DARK Synchro only; Darkness Resonator → Synchro only; Stone Sweeper → Fusion or Synchro. Super Polymerization's Fusions are only compatible with Stone Sweeper's lock (or a turn with no Resonator lock).
- **Synchro math (illustrative):** RDA/Scarred/Crimson King (8) = Soul (3) + Power Vice (5) or Stone Sweeper (5), or Soul (3) + Bone Archfiend moved to 5. Red Rising (6) = Crimson/Vision (2) + Bone (4). Hot Red Abyss (9) = DARK Dragon Synchro (8) + Level 1 Tuner. Dis Pater (10) = Dragon Synchro (8) + Level 2 Tuner. Red Nova Dragon (12) = RDA (8) + two Tuners totaling 4. Burning Soul (12) = any Level 8 non-Tuner + two Tuners totaling 4. Quetzalcoatl (12) = Hot Red Abyss (9) + Soul (3), or Dis Pater (10) + a Level 2 Tuner. Red Supernova (12) = Synchro (8) + three Tuners totaling 4.
- **Scarred → Red Nova chain:** with Scarred Dragon Archfiend on the field, Earthbound Immortal Red Nova can send it (it is named RDA) → Summon Red Nova Dragon, while Scarred's own trigger Summons RDA from the Extra Deck. Two Level 8+/12 bodies from one effect. **(ruling — verify timing)**
- **Horus → GY enablers:** King's Sarcophagus (up to 4 discards per turn) and Imsety's cost put Vision Resonator (search Crimson Gaia), Bone Archfiend (GY self-Summon) and Earthbound Immortal Red Nova (GY Quick Effect) where they work.
- **Imsety/Hapi as Synchro material:** Level 8 non-Tuners. Since v4.0, Imsety or Hapi (8) + two Level 2 Tuners (Crimson + Vision Resonator) = Red Nova Dragon - Burning Soul, whose materials are generic. They are not Dragons, so not legal for Dis Pater/Hot Red Abyss non-Tuner slots. (Chengying, their old Level 10 outlet, was cut in v4.0.)
- **Crimson Gaia's search list** is large because "a card that mentions RDA" includes most Resonators and the new bodies — see the card note.
- **Super Polymerization in-deck pairs:** Garura — two different DARK Fiends (Bone Archfiend + Stone Sweeper); Mudragon — Imsety (DARK Spellcaster) + Bone Archfiend (DARK Fiend). Same-Type / different-Attribute pairs (Soul Resonator FIRE Fiend + Bone Archfiend DARK Fiend) have no Fusion since Flame Wingman was cut in v4.0.
- **Red Dragon Archfiend's Chains:** negates (Tuners revealed + 1) opposing Effect Monsters. Same-turn activation needs RDA itself in the Extra Deck — if your only RDA is on the field or in the GY, Chains has to wait a turn like any Trap.
- **Burning Soul vs. the GY:** its alternative Summon banishes 2 Tuners + RDA/Scarred from the GY. That removes Crimson Gaia's revive target, Red Nova Dragon's Tuner count and Quetzalcoatl's revive targets. Its once-per-Duel recovery can pick up any card, including Super Polymerization or a hand trap.
- **Quetzalcoatl sequencing:** Synchro Summon it last. Its revive returns the Dragon Synchros used as its material (Hot Red Abyss, Dis Pater, RDA, Scarred), then your Special Summons end for the turn. Each revived Dragon Synchro is also fuel for its negate.

---

## 8. Game plans & sample lines


_Updated 2026-10-27: every line rewritten step by step and checked against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested — practise them before relying on them._

### Line A — Soul Resonator into Crimson King and Scarred

**What this combo is about:** Resonators are Fiend Tuners that build Red Dragon Archfiend Synchros. Soul Resonator finds Bone Archfiend, and Bone Archfiend sends Vision Resonator from your Deck to the GY, which searches Crimson Gaia. Soul + Bone make The Crimson King. Crimson King searches Power Vice Dragon, and Power Vice finds Darkness Resonator for a second Level 8, Scarred Dragon Archfiend. Earthbound Immortal Red Nova is the extra threat for your opponent's turn.

**Starting hand:** Soul Resonator, Super Polymerization · **Normal Summon:** Soul Resonator

1. Normal Summon Soul Resonator: add Bone Archfiend. You can only Special Summon DARK Synchros from the Extra Deck this turn.
2. Bone Archfiend: send Super Polymerization from your hand to the GY and Special Summon Bone Archfiend. Lock: DARK Dragon Synchros only.
3. Bone Archfiend: send Vision Resonator (Fiend Tuner) from your Deck to the GY. Bone becomes Level 5.
4. Vision Resonator was sent to the GY: add Crimson Gaia (it mentions Red Dragon Archfiend).
5. Synchro Summon The Crimson King (Level 8) using Soul Resonator (3, Tuner) + Bone Archfiend (5, DARK).
6. The Crimson King was Synchro Summoned: add Power Vice Dragon (it mentions Red Dragon Archfiend).
7. All your monsters are DARK Synchros: Special Summon Power Vice Dragon. It adds Darkness Resonator.
8. Reveal Red Dragon Archfiend in your Extra Deck to Special Summon Darkness Resonator. Lock: Synchros only.
9. Synchro Summon Scarred Dragon Archfiend (Level 8) using Darkness Resonator (3, Tuner) + Power Vice Dragon (5, DARK).
10. Activate Crimson Gaia. Its Main Phase effect adds Earthbound Immortal Red Nova from your Deck.

**End board:** The Crimson King + Scarred Dragon Archfiend + Crimson Gaia, with Earthbound Immortal Red Nova in hand. When they activate a monster effect, Crimson King banishes itself to Summon Red Dragon Archfiend at double ATK. In either Main Phase, Red Nova sends Scarred (named Red Dragon Archfiend) to Summon Red Nova Dragon.

**Key rules:**

- Use Scarred, not Red Dragon Archfiend, as the second Level 8. Red Dragon Archfiend destroys your other monsters that didn't attack in your End Phase.
- Scarred also bringing out Red Dragon Archfiend after Red Nova sends it is a timing ruling in your guide. Confirm it with a judge.
- Almost every Resonator locks you to DARK (Dragon) Synchros for the turn, so Super Polymerization belongs on another turn.

### Line B — Earthbound shortcut

**What this combo is about:** Two copies of Earthbound Immortal Red Nova make a Level 12 boss with no Normal Summon. In either player's Main Phase, banish one Red Nova from your hand and send the other to the GY. Then Summon Red Nova Dragon from the Extra Deck, which counts as a Synchro Summon. Red Nova Dragon can't be destroyed by your opponent's effects and gets stronger for every Tuner in your GY.

**Starting hand:** Earthbound Immortal Red Nova, Earthbound Immortal Red Nova · **Normal Summon:** not needed

1. Main Phase (yours or theirs), Quick Effect: banish Earthbound Immortal Red Nova #1 from your hand.
2. Its effect sends Red Nova #2 (an Earthbound Immortal) from your hand to the GY.
3. Then Special Summon Red Nova Dragon from your Extra Deck. It counts as a Synchro Summon.
4. Red Nova Dragon gains 500 ATK for each Tuner in your GY and can't be destroyed by your opponent's effects.
5. Next turn, Red Nova #2 can use the same effect from the GY by sending a Red Dragon Archfiend (or Scarred) you control.

**End board:** Red Nova Dragon (3500+). When an opponent's monster attacks, it banishes itself to negate the attack, then returns in the End Phase.

**Key rules:**

- Only 1 Earthbound Immortal can be on the field at a time.
- Earthbound Immortal Red Nova's effect is once per turn by name.

### Line C — Horus grind

**What this combo is about:** The Horus cards are a second engine whose costs feed the Resonators. Imsety sends itself plus another card from your hand. Pick Vision Resonator, which then searches Crimson Gaia. Imsety finds King's Sarcophagus, Sarcophagus sends Hapi from your Deck to the GY, and both Horus Level 8s Summon themselves from the GY. This works even when your Resonator starter gets stopped.

**Starting hand:** Imsety, Glory of Horus, Vision Resonator, Bone Archfiend · **Normal Summon:** not needed

1. Imsety: send it + Vision Resonator from your hand to the GY. Add King's Sarcophagus, then draw 1.
2. Vision Resonator was sent to the GY: add Crimson Gaia.
3. Activate King's Sarcophagus. Send Bone Archfiend from your hand to the GY to send Hapi from your Deck to the GY.
4. You control King's Sarcophagus: Special Summon Imsety and then Hapi from your GY.
5. Activate Crimson Gaia. Bone Archfiend can later Summon itself from your GY by sending 1 card.

**End board:** Imsety + Hapi + King's Sarcophagus + Crimson Gaia, with Bone Archfiend ready in the GY.

**Key rules:**

- King's Sarcophagus's send works up to 4 times per turn. Each discard can be a Resonator piece you want in the GY.
- Imsety and Hapi each Summon themselves from the GY only once per turn.

### Going second — Red Dragon Archfiend's Chains (v4.0)

**What this combo is about:** Red Dragon Archfiend's Chains is a Continuous Trap you can activate the turn you Set it, as long as you reveal Red Dragon Archfiend in your Extra Deck. You reveal monsters from your hand; it negates 1 opposing Effect Monster plus 1 more for every Tuner you revealed. Your hand traps (Ash Blossom, Ghost Ogre, Effect Veiler) and every Resonator are Tuners, so the cards already in your hand decide how many monsters you shut off.

**Starting hand:** Red Dragon Archfiend's Chains + any monsters · **Normal Summon:** not needed

1. Set Red Dragon Archfiend's Chains.
2. Reveal Red Dragon Archfiend in your Extra Deck so you can activate it this turn.
3. Activate it: reveal any number of monsters in your hand. Target Effect Monsters your opponent controls equal to the Tuners you revealed + 1.
4. Those monsters have their effects negated and lose 100 ATK for each card you revealed, for as long as Chains stays face-up.
5. Make your Synchro plays and attack over the negated board.

**End board:** Up to 3–4 of their monsters negated by one card, with your whole hand still available.

**Key rules:**

- The same-turn activation needs **Red Dragon Archfiend** itself in the Extra Deck. Scarred Dragon Archfiend only takes that name on the field and in the GY.
- Revealed cards stay in your hand. It targets, and it is destroyed when none of its targets remain on the field.
- Only 1 Chains can be activated per turn. Crimson Gaia, Vision Resonator and The Crimson King all search it.

### Going second — Super Polymerization

**What this combo is about:** Super Polymerization is a Quick-Play Spell. You discard 1 card and Fusion Summon using monsters from EITHER field, and nobody can respond to it. Going second, you use it to turn two of your opponent's best monsters, or one of theirs and one of yours, into one Fusion Monster on your side. Pick the Fusion from what the two monsters have in common. Your own pairs: Bone Archfiend + Stone Sweeper (DARK Fiends) for Garura, and Imsety (DARK Spellcaster) + Bone Archfiend (DARK Fiend) for Mudragon.

**Starting hand:** Super Polymerization · **Normal Summon:** not needed

1. Activate Super Polymerization by discarding 1 card. Neither player can respond to it.
2. Both monsters share a Type and an Attribute but have different names → Garura, Wings of Resonant Life. If Garura later goes to the GY, you draw 1.
3. Same Attribute but different Types → Mudragon of the Swamp. Your opponent can't target it, or your monsters of its Attribute, with effects.
4. Same Type but different Attributes: no Fusion in this Extra Deck since v4.0 (Flame Wingman cut). Choose a different pair.
5. Their two monsters leave the field as Fusion Material, so destruction protection doesn't save them. Then attack.

**End board:** Their two key monsters are gone and you have a Fusion Monster to attack with. You can also Set Super Polymerization and use it on your opponent's turn.

**Key rules:**

- You choose the Fusion Monster. Check the Type and Attribute shown on each card before you activate it.
- Fusions that must be Summoned another way ("cannot be Fusion Summoned" or contact Fusions) are not legal choices.
- Almost every Resonator effect locks you to DARK Synchros. Use Super Polymerization on a turn without those locks, or on your opponent's turn.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Bone Archfiend | Special Summon this card, also you cannot Special Summon monsters from the Extra Deck for the rest of this turn, except DARK Dragon Synchro Monsters. |
| Soul Resonator | If this card is Normal or Special Summoned: You can add 1 Level 4 or lower Fiend monster from your Deck to your hand, except "Soul Resonator", also you cannot Special Summon monsters from the Extra Deck for the rest of this turn, except DARK Synchro Monsters. |
| Crimson Resonator | You cannot Special Summon monsters from the Extra Deck, except DARK Dragon Synchro Monsters, the turn you activate either of this card's effects. |
| Earthbound Prisoner Stone Sweeper | You can discard this card; add 1 Level 3 or lower Fiend Tuner from your Deck to your hand, also you cannot Special Summon from the Extra Deck for the rest of this turn, except Fusion or Synchro Monsters. |
| Power Vice Dragon | If this card is Special Summoned: You can add 1 "Resonator" monster from your Deck to your hand, also you cannot Special Summon from the Extra Deck for the rest of this turn, except DARK Synchro Monsters. |
| Darkness Resonator | Special Summon this card from your hand, also you cannot Special Summon from the Extra Deck for the rest of this turn, except Synchro Monsters. |
| Red Rising Dragon | You cannot Special Summon monsters from the Extra Deck the turn you activate this effect, except DARK Dragon Synchro Monsters. |
| Super Starslayer TY-PHON - Sky Crisis | (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. |
| Super Starslayer TY-PHON - Sky Crisis | While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. |
| Crimson Dragon Quetzalcoatl | If this card is Synchro Summoned: You can Special Summon as many Dragon Synchro Monsters from your GY as possible, also you cannot Special Summon for the rest of this turn. |
| Red Nova Dragon - Burning Soul | Must be either Synchro Summoned, or Special Summoned (from your Extra Deck) by banishing 2 Tuners and 1 "Red Dragon Archfiend" from your GY. |
| Red Dragon Archfiend's Chains | You can only activate 1 "Red Dragon Archfiend's Chains" per turn. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 55 cards in this build. **String matching only** — §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "King's Sarcophagus" | Imsety, Glory of Horus, Hapi, Guidance of Horus | live — exact card: King's Sarcophagus ×2 |
| "Horus" | King's Sarcophagus | name-string match — 4 copies across 2 cards: Imsety, Glory of Horus, Hapi, Guidance of Horus |
| "Red Dragon Archfiend" | Soul Resonator, Vision Resonator, Crimson Gaia, Earthbound Immortal Red Nova, Power Vice Dragon, Darkness Resonator, The Crimson King, Red Nova Dragon, Red Dragon Archfiend's Chains, Red Nova Dragon - Burning Soul | live — exact card: Scarred Dragon Archfiend ×1, Red Dragon Archfiend ×1 |
| "Resonator" | Crimson Resonator, Resonator Call, Power Vice Dragon, Darkness Resonator, Red Rising Dragon | name-string match — 9 copies across 5 cards: Soul Resonator, Crimson Resonator, Vision Resonator, Darkness Resonator, Resonator Call |
| "Earthbound Immortal" | Earthbound Immortal Red Nova | name-string match — 2 copies across 1 cards: Earthbound Immortal Red Nova |
| "Earthbound" | Earthbound Immortal Red Nova | name-string match — 4 copies across 2 cards: Earthbound Prisoner Stone Sweeper, Earthbound Immortal Red Nova |
| "Red Nova Dragon" | Earthbound Immortal Red Nova | live — exact card: Red Nova Dragon ×1 |

### Fusion Monster summon-legality check (automated)

| Fusion Monster | Materials (verbatim) | Fusion-Summon legality |
|---|---|---|
| Garura, Wings of Resonant Life | 2 monsters with the same Type and Attribute, but different names | ✅ Fusion Summon legal (no summon restriction) |
| Mudragon of the Swamp | 2 monsters with the same Attribute but different Types | ✅ Fusion Summon legal (no summon restriction) |

---

## 11. Strengths

- Many self-Summoning bodies and searches → high combo consistency.
- Earthbound Immortal Red Nova gives a Normal-Summon-free Level 12 at Quick-Effect speed.
- Horus engine adds a removal-punishing second plan and feeds the Resonator GY effects.
- Chicken Game + Terraforming (v3.1) turn on Stone Sweeper's self-Summon and give a pay-1000 draw each turn.
- Strong hand-trap package for going second.
- Red Dragon Archfiend's Chains ×2 (v4.0): a searchable multi-monster negate that is live the turn you Set it and gets bigger with every Tuner in your hand.
- Every Extra Deck Synchro is now Summonable under the Resonator locks; Quetzalcoatl rebuilds the board from the GY and Burning Soul cannot be destroyed by card effects.

## 12. Weaknesses

- Heavy self-locks (DARK / DARK Dragon Synchro) restrict the generic Extra Deck toolbox (TY-PHON, S:P, the Super Polymerization Fusions).
- Quetzalcoatl stops your Special Summons for the turn; Burning Soul's recovery is once per Duel and its alternative Summon spends your GY.
- Chains targets and leaves when its targets do; it needs RDA still in the Extra Deck to work the turn it is Set.
- Stone Sweeper's self-Summon needs Chicken Game (or an opponent's Field Spell) in a Field Zone, and the opponent can pay 1000 LP on their turn to destroy Chicken Game.
- Red Rising Dragon's GY effect is dead in this list.
- Red Dragon Archfiend's End Phase self-destruction punishes wide boards that didn't attack.

## 13. Matchup notes

- Combo decks: Hot Red Abyss negate + Crimson King + Quetzalcoatl's monster-effect negate + hand traps; Nibiru. Going second, Chains negates several established monsters at once.
- Removal-heavy decks: Horus triggers (Imsety send, Hapi recursion) and Crimson Gaia's RDA revival.
- GY hate (Necrovalley-style) hurts Vision/Bone/Red Nova/Horus GY plays.

---

## 14. Common AI misconceptions — master list

1. King's Sarcophagus can Special Summon a Horus monster from the Deck or draw — FALSE (see §1).
2. The Crimson King is named "Red Dragon Archfiend" — FALSE: only Scarred Dragon Archfiend is.
3. Red Rising Dragon is a "Resonator" card searchable by Resonator Call — FALSE: no "Resonator" in its name.
4. Soul Resonator is DARK — FALSE: FIRE Fiend Tuner.
5. Stone Sweeper can always Summon itself — FALSE: needs a card in a Field Zone.
6. Super Polymerization is a Normal Spell with no cost — FALSE: Quick-Play, discard 1.
7. Earthbound Immortal Red Nova can Summon Red Nova Dragon - Burning Soul — FALSE: it names "Red Nova Dragon" only.
8. Red Dragon Archfiend's Chains needs RDA on the field — FALSE: it reveals RDA in the Extra Deck, and only to activate the turn it is Set.
9. Crimson Dragon Quetzalcoatl is LIGHT like Crimson Dragon, or needs Crimson Dragon to be Summoned — FALSE: DARK, 1 Tuner + 1+ non-Tuners.
10. Favorite HERO Flame Wingman or Chengying are in the Extra Deck — FALSE since v4.0.

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Imsety, Glory of Horus | 3 | Unlimited | 3 | ✅ | Unlimited |
| Hapi, Guidance of Horus | 1 | Unlimited | 3 | ✅ | Unlimited |
| King's Sarcophagus | 2 | Unlimited | 3 | ✅ | Unlimited |
| Bone Archfiend | 2 | Unlimited | 3 | ✅ | Unlimited |
| Soul Resonator | 2 | Unlimited | 3 | ✅ | Unlimited |
| Ash Blossom & Joyous Spring | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Crimson Resonator | 1 | Unlimited | 3 | ✅ | Unlimited |
| Vision Resonator | 2 | Unlimited | 3 | ✅ | Unlimited |
| Droll & Lock Bird | 1 | **Limited** | 1 | ✅ | Limited |
| Crimson Gaia | 2 | Unlimited | 3 | ✅ | Unlimited |
| Resonator Call | 3 | Unlimited | 3 | ✅ | Unlimited |
| Earthbound Prisoner Stone Sweeper | 2 | Unlimited | 3 | ✅ | Unlimited |
| Earthbound Immortal Red Nova | 2 | Unlimited | 3 | ✅ | Unlimited |
| Super Polymerization | 2 | Unlimited | 3 | ✅ | Semi-Limited |
| Nibiru, the Primal Being | 1 | Unlimited | 3 | ✅ | Unlimited |
| Infinite Impermanence | 2 | Unlimited | 3 | ✅ | Unlimited |
| Power Vice Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Darkness Resonator | 1 | Unlimited | 3 | ✅ | Unlimited |
| Effect Veiler | 1 | Unlimited | 3 | ✅ | Unlimited |
| Ghost Ogre & Snow Rabbit | 2 | Unlimited | 3 | ✅ | Unlimited |
| Red Supernova Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| The Crimson King | 1 | Unlimited | 3 | ✅ | Unlimited |
| Bystial Dis Pater | 1 | Unlimited | 3 | ✅ | Unlimited |
| Hot Red Dragon Archfiend Abyss | 1 | Unlimited | 3 | ✅ | Unlimited |
| Scarred Dragon Archfiend | 1 | Unlimited | 3 | ✅ | Unlimited |
| Red Dragon Archfiend | 1 | Unlimited | 3 | ✅ | Unlimited |
| Red Rising Dragon | 2 | Unlimited | 3 | ✅ | Unlimited |
| Red Nova Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Super Starslayer TY-PHON - Sky Crisis | 1 | Unlimited | 3 | ✅ | Unlimited |
| S:P Little Knight | 1 | Unlimited | 3 | ✅ | Limited |
| Garura, Wings of Resonant Life | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mudragon of the Swamp | 1 | Unlimited | 3 | ✅ | Unlimited |
| Chicken Game | 1 | **Limited** | 1 | ✅ | Unlimited |
| Terraforming | 1 | **Limited** | 1 | ✅ | Limited |
| Red Dragon Archfiend's Chains | 2 | Unlimited | 3 | ✅ | Unlimited |
| Red Nova Dragon - Burning Soul | 1 | Unlimited | 3 | ✅ | Unlimited |
| Crimson Dragon Quetzalcoatl | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Imsety, Glory of Horus | 84941194 | Effect | DARK | Spellcaster | 8 | 3000 | 1800 |
| Hapi, Guidance of Horus | 47330808 | Effect | WIND | Beast-Warrior | 8 | 2400 | 1600 |
| Bone Archfiend | 25784595 | Effect | DARK | Fiend | 4 | 1800 | 0 |
| Soul Resonator | 62991792 | Tuner | FIRE | Fiend | 3 | 500 | 200 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner | FIRE | Zombie | 3 | 0 | 1800 |
| Crimson Resonator | 34761841 | Tuner | DARK | Fiend | 2 | 800 | 300 |
| Vision Resonator | 98396890 | Tuner | DARK | Fiend | 2 | 400 | 400 |
| Droll & Lock Bird | 94145021 | Effect | WIND | Spellcaster | 1 | 0 | 0 |
| Earthbound Prisoner Stone Sweeper | 72323266 | Effect | DARK | Fiend | 5 | 1600 | 1600 |
| Earthbound Immortal Red Nova | 5267507 | Effect | DARK | Fiend | 12 | 3500 | 3000 |
| Nibiru, the Primal Being | 27204311 | Effect | LIGHT | Rock | 11 | 3000 | 600 |
| Power Vice Dragon | 19434243 | Effect | DARK | Dragon | 5 | 2000 | 2400 |
| Darkness Resonator | 83445539 | Tuner | DARK | Fiend | 3 | 1300 | 300 |
| Effect Veiler | 97268402 | Tuner | LIGHT | Spellcaster | 1 | 0 | 0 |
| Ghost Ogre & Snow Rabbit | 59438930 | Tuner | LIGHT | Psychic | 3 | 0 | 1800 |
| Red Supernova Dragon | 99585850 | Synchro | DARK | Dragon | 12 | 4000 | 3000 |
| The Crimson King | 67809530 | Synchro | DARK | Dragon | 8 | 3000 | 2500 |
| Bystial Dis Pater | 27572350 | Synchro | DARK | Dragon | 10 | 3500 | 3500 |
| Hot Red Dragon Archfiend Abyss | 9753964 | Synchro | DARK | Dragon | 9 | 3200 | 2500 |
| Scarred Dragon Archfiend | 87451661 | Synchro | DARK | Dragon | 8 | 3000 | 2500 |
| Red Dragon Archfiend | 70902743 | Synchro | DARK | Dragon | 8 | 3000 | 2000 |
| Red Rising Dragon | 66141736 | Synchro | DARK | Dragon | 6 | 2100 | 1600 |
| Red Nova Dragon | 97489701 | Synchro | DARK | Dragon | 12 | 3500 | 3000 |
| Super Starslayer TY-PHON - Sky Crisis | 93039339 | Xyz | DARK | Fiend | Rank 12 | 2900 | 2900 |
| S:P Little Knight | 29301450 | Link | DARK | Warrior | Link-2 | 1600 | — |
| Garura, Wings of Resonant Life | 11765832 | Fusion | DARK | Winged Beast | 6 | 1500 | 2400 |
| Mudragon of the Swamp | 54757758 | Fusion | WATER | Wyrm | 4 | 1900 | 1600 |
| Red Nova Dragon - Burning Soul | 65541655 | Synchro | DARK | Dragon | 12 | 3500 | 3000 |
| Crimson Dragon Quetzalcoatl | 29053656 | Synchro | DARK | Dragon | 12 | 0 | 0 |

| Spell / Trap | Password | Type |
|---|---|---|
| King's Sarcophagus | 16528181 | Continuous Spell |
| Crimson Gaia | 98173209 | Continuous Spell |
| Resonator Call | 23008320 | Normal Spell |
| Super Polymerization | 48130397 | Quick-Play Spell |
| Infinite Impermanence | 10045474 | Normal Trap |
| Chicken Game | 67616300 | Field Spell |
| Terraforming | 73628505 | Normal Spell |
| Red Dragon Archfiend's Chains | 92936364 | Continuous Trap |

---

## 17. NOT IN THIS BUILD registry


#### Fiend Piece Golem — cut in v3.1 (was ×1, Main)
- Password **56838842** · Effect · DARK · Fiend · Level 5 · ATK 2100 / DEF 0 · TCG release 2026-05-07 · TCG F&L: **Unlimited**

> If you control a Fiend Tuner and this card is in your hand: You can Special Summon this card. If this card is Special Summoned: You can reduce its Level by up to 2. If this card is sent to the GY as Synchro Material for "Red Dragon Archfiend" or a Synchro Monster that mentions it: You can target 1 Level 4 or lower Fiend monster in your GY; Special Summon it in Defense Position. You can only use each effect of "Fiend Piece Golem" once per turn.

#### Favorite HERO Flame Wingman — cut in v4.0 (was ×1, Extra)
- Password **13243124** · Fusion · WIND · Warrior · Level 6 · ATK 2100 / DEF 1200 · TCG release 2026-09-04 · TCG F&L: **Unlimited**

> 2 monsters with the same Type but different Attributes
> (This card is always treated as an "Elemental HERO" card.)
> When an attack is declared involving this card and a monster with 2200 or more ATK: You can make this card gain 1000 ATK, then you can Special Summon 1 Level 4 or lower monster from your hand in Defense Position. If a monster(s) was destroyed by battle this turn (Quick Effect): You can Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from your hand or field. You can only use each effect of "Favorite HERO Flame Wingman" once per turn.

- Cut in v4.0 for Red Nova Dragon - Burning Soul. Super Polymerization keeps Garura and Mudragon; same-Type / different-Attribute pairs no longer have a Fusion.

#### Swordsoul Supreme Sovereign - Chengying — cut in v4.0 (was ×1, Extra)
- Password **96633955** · Synchro · WATER · Wyrm · Level 10 · ATK 3000 / DEF 3000 · TCG release 2021-11-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> For each banished card, this card gains 100 ATK/DEF and monsters your opponent controls lose 100 ATK/DEF. If this card would be destroyed by card effect, you can banish 1 card from your GY instead. If a card(s) is banished (except during the Damage Step): You can banish 1 card each from both your opponent's field and GY. You can only use this effect of "Swordsoul Supreme Sovereign - Chengying" once per turn.

- Cut in v4.0 for Crimson Dragon Quetzalcoatl. It was WATER and could not be Summoned under any Resonator lock.

---

## 18. AI error log (this deck lineage)

| Source | Error | Verified value |
|---|---|---|
| Prior lineage (v1.0 draft) | King's Sarcophagus with Special-Summon-from-Deck and draw clauses | Only the three effects in §6 |
| Prior lineage (v1.0 note) | "Hapi has exactly one effect" | Verbatim 2026-10-26 text has two effects (GY self-Summon + removal-triggered add/shuffle of 2 cards) |

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 4.0 | 2026-11-14 | Red Dragon Archfiend's Chains ×2 added; Earthbound Prisoner Stone Sweeper 3→2; Super Polymerization 3→2. Extra Deck: Favorite HERO Flame Wingman and Swordsoul Chengying cut; Red Nova Dragon - Burning Soul and Crimson Dragon Quetzalcoatl added. Going-second Chains line added; Super Polymerization line updated. |
| 3.1 | 2026-11-11 | Owner decision: Chicken Game and Terraforming replace the two Walls of the Imperial Tomb from v3.0 (not owned). Net vs v2.0: Fiend Piece Golem cut; Bone Archfiend 3→2; Effect Veiler 2→1; Chicken Game and Terraforming added; Ghost Ogre 1→2. Extra Deck unchanged. |
| 3.0 | 2026-11-11 | Fiend Piece Golem cut; Bone Archfiend 3→2; Effect Veiler 2→1; Walls of the Imperial Tomb ×2 added; Ghost Ogre 1→2. Superseded the same day by v3.1 (Walls not owned). |
| 2.0 | 2026-10-26 | Full regeneration for the 2026-10-26 list from the bulk YGOPRODeck pull; Hapi text corrected to the verbatim two-effect version; automated lock index, name-reference audit and Fusion legality table added. |

---

**Version 4.0 · list of 2026-11-14 · Main 40 / Extra 15 verified · card data YGOPRODeck API 2026-10-26 (v4.0 additions 2026-11-14) · use this document as ground truth for this build in all future AI analyses.**
