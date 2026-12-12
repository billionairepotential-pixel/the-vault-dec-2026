# Horus / Mitsurugi / Fiendsmith — AI-Consumable Reference Guide (v8.0)

| Field | Value |
|---|---|
| Version | **8.0** |
| Decklist date | 2026-12-07, from the decklist the owner pasted in chat on that date. **This list is authoritative over any other source**, including every earlier version of this guide. |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`). The 35 cards kept unchanged from v7.0 were pulled as raw JSON on 2026-12-03. On 2026-12-07 the raw JSON was pulled again for every card whose count changed (Ghost Ogre & Snow Rabbit, Nibiru, Mitsurugi Prayers, Ragged Records of Rites, and the cut Kusanagi); all five match this guide's text exactly. Ghost Ogre's §6 entry is its §17 registry text, confirmed by that pull. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). |
| Banlist data | Konami's card database showed the list updated 10/19/2026 as current (checked 2026-12-03). The 33 cards kept from v6.0 were checked against Konami's page then; later additions (including Ghost Ogre on 2026-12-07) were checked through the API's `banlist_info` field only, which shows none of them restricted in the TCG. Droll & Lock Bird is Limited (10/19/2026 list). Re-check the live Konami list before events. |
| Lineage | Continues the Horus/Mitsurugi lineage (last delivered: v7.0, list of 2026-12-03). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **Walls of the Imperial Tomb is treated as "King's Sarcophagus" while in the Field Zone**, so Imsety and Hapi can revive from the GY off it. This build runs **1** Walls (down from 2).
2. **Ragged Records of Rites** reveals Mitsurugi Ritual to add Murakumo or Futsu. **Pre-Preparation of Rites** only works with **Mitsurugi Mirror** (+ Murakumo/Futsu). Mirror's GY shuffle refuels Pre-Preparation.
3. **Fabled Lurrie only Summons itself when it is *discarded*.** Imsety's cost and King's Sarcophagus's cost *send* cards from the hand, which is not discarding, so Lurrie does nothing off them. This deck's discard outlet for Lurrie is **Fiendsmith's Tract** ("then discard 1 card").
4. **Garunix Eternity destroys all other monsters on the field, yours included.** Imsety and Hapi survive it while you control King's Sarcophagus, because the destruction does not target. Murakumo and Futsu do not, unless a Mikoto Tributes itself in their place.
5. **Dead text:** Dingirsu's Orcust Summon, Walls' Black Flame Deity draw, Garunix's "Fire King" revival, and every "Photon"/"Galaxy" clause on Photon Lord (its Deck search, its destruction protection and its destroy rider). Photon Lord's monster-effect negate is live.
6. **Live alternate Summons:** TY-PHON (after they Special Summon 2+ monsters from the Extra Deck), AA-ZEUS (after an Xyz battled), and Underworld Goddess, which can use 1 monster your opponent controls as material. **Pain Gainer and The Seven Sins are no longer in the deck.**
7. **Mitsurugi Tributes on their turn.** Nibiru (×2 in v8.0) Tributes your monsters too, and Mitsurugi Great Purification's cost Tributes Murakumo or Futsu. Both count as Tributing, so Murakumo, Futsu and the Mikoto monsters still get their "if Tributed" effects.
8. **Dyna Mondo is an EARTH Cyberse Link-2, not a Mitsurugi card.** It needs a Ritual Monster as material. On their turn it can Tribute itself to Special Summon Murakumo from your GY, and Murakumo then destroys all their monsters (its once-per-turns are fresh on their turn).
9. **Two Ame no Murakumo, but still one wipe per turn.** Every Murakumo effect is once per turn by name.
10. **Changed in v8.0 (Main Deck only):** Mitsurugi no Mikoto, Kusanagi is **cut** (nothing in the deck returns a Mitsurugi card from the GY or banishment any more). Ragged Records 2→1, Mitsurugi Prayers 3→2, Nibiru 1→2, and **Ghost Ogre & Snow Rabbit ×2 is back**. The Extra Deck is unchanged from v7.0. See §2 and §17.
12. **Interaction is up from 10 to 13 cards:** Ash ×3, Imperm ×3, Ghost Ogre ×2, Nibiru ×2, Veiler, Droll and Mitsurugi Great Purification.
11. **Ame no Habakiri no Mitsurugi is Forbidden.** It was cut in v4.0.

---

## 2. Lineage & changes

### v8.0 (2026-12-07)

v8.0 trades three engine cards for interaction. Kusanagi, the 2nd Ragged Records of Rites and the 3rd Mitsurugi Prayers leave; Ghost Ogre & Snow Rabbit ×2 returns and a 2nd Nibiru is added. The Extra Deck is unchanged.

**Diff vs the v7.0 list (2026-12-03), checked by script:**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Mitsurugi no Mikoto, Kusanagi | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Ragged Records of Rites | 2 | 1 | ↓ |
| Main | Mitsurugi Prayers | 3 | 2 | ↓ |
| Main | Nibiru, the Primal Being | 1 | 2 | ↑ |
| Main | Ghost Ogre & Snow Rabbit | 0 | 2 | RETURNS (cut in v7.0) |
| Extra | — | — | — | no changes |

**Interaction count:** 13 (v7.0: 10): Ash ×3, Imperm ×3, Ghost Ogre ×2, Nibiru ×2, Veiler ×1, Droll ×1, Mitsurugi Great Purification ×1. On-board negates are unchanged: Murakumo, Desirae, Photon Lord, Titanic Galaxy.

**Hand odds (The Vault's exact hypergeometric model, same role lists):** brick rate 0.5% → 1.7%, one-card starter in 5 cards 90.0% → 87.7%, play + interaction in 5 cards 77.8% → 86.0%, 2+ interaction in a 6-card going-second hand 47.4% → 64.9%.

### v7.0 (2026-12-03)

v7.0 rebuilds the guide from the owner's 2026-12-03 list. The Draglubion → Numeron Dragon finisher and the Pain Gainer → Seven Sins chain leave the Extra Deck. Number 90: Galaxy-Eyes Photon Lord, I:P Masquerena, Dyna Mondo and Underworld Goddess of the Closed World take their slots. In the Main Deck, Ghost Ogre ×2, one Walls of the Imperial Tomb and one Pre-Preparation of Rites make room for a second Ame no Murakumo, a second Aramasa, Mitsurugi Great Purification and Nibiru.

**Diff vs the v6.0 list (2026-11-30), checked by script:**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Ghost Ogre & Snow Rabbit | 2 | 0 | CUT → NOT IN THIS BUILD |
| Main | Walls of the Imperial Tomb | 2 | 1 | ↓ |
| Main | Pre-Preparation of Rites | 3 | 2 | ↓ |
| Main | Ame no Murakumo no Mitsurugi | 1 | 2 | ↑ |
| Main | Mitsurugi no Mikoto, Aramasa | 1 | 2 | ↑ |
| Main | Mitsurugi Great Purification | 0 | 1 | RETURNS (cut in v6.0) |
| Main | Nibiru, the Primal Being | 0 | 1 | RETURNS (cut in v6.0) |
| Extra | Number 97: Draglubion | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Number 100: Numeron Dragon | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Number 84: Pain Gainer | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Number 77: The Seven Sins | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Number 90: Galaxy-Eyes Photon Lord | 0 | 1 | RETURNS (cut in v6.0) |
| Extra | I:P Masquerena | 0 | 1 | RETURNS (cut in v6.0) |
| Extra | Dyna Mondo | 0 | 1 | RETURNS (cut in v4.0) |
| Extra | Underworld Goddess of the Closed World | 0 | 1 | NEW |

**Interaction count:** v6.0 had 10 interaction pieces, and v7.0 also has 10 with a different mix: Ash ×3, Imperm ×3, Veiler ×1, Droll ×1, Nibiru ×1, Mitsurugi Great Purification ×1. Ghost Ogre ×2 is gone. On-board negates: Murakumo, Desirae, Photon Lord, Titanic Galaxy.

---

## 3. Deck overview

**Archetype:** Horus Level 8 GY-revival engine + Mitsurugi DARK Reptile Rituals + a Fiendsmith LIGHT Fiend engine. The engines share a Rank 8 Xyz toolbox. Fiendsmith adds its own Link/Fusion line, and Dyna Mondo and I:P Masquerena give the Rituals plays on the opponent's turn.

**Engines:**
- **Horus:** Imsety ×3, Hapi, King's Sarcophagus ×3, Walls of the Imperial Tomb ×1.
- **Mitsurugi:** Murakumo ×2, Futsu, Aramasa ×2, Saji, Ritual ×2, Prayers ×2, Mirror, Pre-Preparation ×2, Ragged Records ×1, Great Purification → Extra: Dyna Mondo.
- **Fiendsmith:** Engraver ×2, Lacrima the Crimson Tears, Fabled Lurrie, Fiendsmith's Tract → Extra: Requiem, Sequence, Fiendsmith's Lacrima, Desirae.
- **Extra Deck:** Titanic Galaxy, Photon Lord, Garunix Eternity, Dingirsu, AA-ZEUS, TY-PHON, S:P Little Knight, I:P Masquerena, Underworld Goddess, Chaos Angel, Dyna Mondo, plus the four Fiendsmith cards.

---

## 4. Decklist & count verification

**Main Deck: 40** = 23 Monsters + 13 Spells + 4 Traps ✅  
**Extra Deck: 15** = 6 Xyz + 6 Link + 2 Fusion + 1 Synchro ✅  
_Counts computed by script from the pasted list._

### Main Deck (40)

**Monsters (23)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 3 | Imsety, Glory of Horus | Effect | DARK / Spellcaster | 8 | 3000 / 1800 |
| 2 | Ame no Murakumo no Mitsurugi | Ritual Effect | DARK / Reptile | 8 | 3200 / 800 |
| 1 | Futsu no Mitama no Mitsurugi | Ritual Effect | DARK / Reptile | 8 | 2000 / 3400 |
| 2 | Mitsurugi no Mikoto, Aramasa | Effect | DARK / Reptile | 4 | 1200 / 900 |
| 1 | Mitsurugi no Mikoto, Saji | Effect | DARK / Reptile | 4 | 1000 / 1700 |
| 3 | Ash Blossom & Joyous Spring | Tuner | FIRE / Zombie | 3 | 0 / 1800 |
| 1 | Droll & Lock Bird | Effect | WIND / Spellcaster | 1 | 0 / 0 |
| 1 | Hapi, Guidance of Horus | Effect | WIND / Beast-Warrior | 8 | 2400 / 1600 |
| 2 | Fiendsmith Engraver | Effect | LIGHT / Fiend | 6 | 1800 / 2400 |
| 1 | Lacrima the Crimson Tears | Effect | LIGHT / Fiend | 4 | 1200 / 1200 |
| 1 | Fabled Lurrie | Effect | LIGHT / Fiend | 1 | 200 / 400 |
| 1 | Effect Veiler | Tuner | LIGHT / Spellcaster | 1 | 0 / 0 |
| 2 | Nibiru, the Primal Being | Effect | LIGHT / Rock | 11 | 3000 / 600 |
| 2 | Ghost Ogre & Snow Rabbit | Tuner | LIGHT / Psychic | 3 | 0 / 1800 |

**Spells (13)**

| Qty | Card | Type |
|---|---|---|
| 1 | Walls of the Imperial Tomb | **Field Spell** |
| 3 | King's Sarcophagus | **Continuous Spell** |
| 1 | Ragged Records of Rites | **Normal Spell** |
| 1 | Mitsurugi Mirror | **Ritual Spell** |
| 2 | Mitsurugi Ritual | **Ritual Spell** |
| 2 | Mitsurugi Prayers | **Quick-Play Spell** |
| 2 | Pre-Preparation of Rites | **Normal Spell** |
| 1 | Fiendsmith's Tract | **Normal Spell** |

**Traps (4)**

| Qty | Card | Type |
|---|---|---|
| 1 | Mitsurugi Great Purification | **Normal Trap** |
| 3 | Infinite Impermanence | **Normal Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 1 | Number 38: Hope Harbinger Dragon Titanic Galaxy | Xyz | LIGHT / Dragon | Rank 8 | 3000 / 2500 | 2 Level 8 monsters |
| 1 | Number 90: Galaxy-Eyes Photon Lord | Xyz | LIGHT / Warrior | Rank 8 | 2500 / 3000 | 2 Level 8 monsters |
| 1 | Garunix Eternity, Hyang of the Fire Kings | Xyz | FIRE / Pyro | Rank 8 | 3000 / 2000 | 2+ Level 8 monsters |
| 1 | Dingirsu, the Orcust of the Evening Star | Xyz | DARK / Machine | Rank 8 | 2600 / 2100 | 2 Level 8 monsters |
| 1 | Divine Arsenal AA-ZEUS - Sky Thunder | Xyz | LIGHT / Machine | Rank 12 | 3000 / 3000 | 2 Level 12 monsters |
| 1 | Super Starslayer TY-PHON - Sky Crisis | Xyz | DARK / Fiend | Rank 12 | 2900 / 2900 | 2 Level 12 monsters |
| 1 | S:P Little Knight | Link | DARK / Warrior | Link-2 | 1600 / — | 2 Effect Monsters |
| 1 | I:P Masquerena | Link | DARK / Cyberse | Link-2 | 800 / — | 2 non-Link Monsters |
| 1 | Dyna Mondo | Link | EARTH / Cyberse | Link-2 | 2200 / — | 2 monsters, including a Ritual Monster |
| 1 | Underworld Goddess of the Closed World | Link | LIGHT / Fiend | Link-5 | 3000 / — | 4+ Effect Monsters |
| 1 | Fiendsmith's Requiem | Link | LIGHT / Fiend | Link-1 | 600 / — | 1 LIGHT Fiend monster |
| 1 | Fiendsmith's Sequence | Link | LIGHT / Fiend | Link-2 | 1200 / — | 2 monsters, including a LIGHT Fiend monster |
| 1 | Fiendsmith's Lacrima | Fusion | LIGHT / Fiend | Lv 6 | 2400 / 2400 | 2 LIGHT Fiend monsters |
| 1 | Fiendsmith's Desirae | Fusion | LIGHT / Fiend | Lv 9 | 2800 / 2400 | "Fiendsmith Engraver" + 2 LIGHT Fiend monsters |
| 1 | Chaos Angel | Synchro | DARK / Fiend | Lv 10 | 3500 / 2800 | 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters |

---

## 5. Engine map

**Horus** — Imsety, Glory of Horus ×3, Hapi, Guidance of Horus ×1, King's Sarcophagus ×3, Walls of the Imperial Tomb ×1
: Level 8 GY-revival engine.

**Mitsurugi** — Ame no Murakumo no Mitsurugi ×2, Futsu no Mitama no Mitsurugi ×1, Mitsurugi no Mikoto, Aramasa ×2, Mitsurugi no Mikoto, Saji ×1, Mitsurugi Ritual ×2, Mitsurugi Prayers ×2, Mitsurugi Mirror ×1, Pre-Preparation of Rites ×2, Ragged Records of Rites ×1, Mitsurugi Great Purification ×1 · Extra: Dyna Mondo ×1
: DARK Reptile Rituals.

**Fiendsmith** — Fiendsmith Engraver ×2, Lacrima the Crimson Tears ×1, Fabled Lurrie ×1, Fiendsmith's Tract ×1 · Extra: Fiendsmith's Requiem ×1, Fiendsmith's Sequence ×1, Fiendsmith's Lacrima ×1, Fiendsmith's Desirae ×1
: LIGHT Fiend Link/Fusion engine; needs no Normal Summon.

**Rank 8+ Xyz** — Number 38: Hope Harbinger Dragon Titanic Galaxy ×1, Number 90: Galaxy-Eyes Photon Lord ×1, Garunix Eternity, Hyang of the Fire Kings ×1, Dingirsu, the Orcust of the Evening Star ×1, Divine Arsenal AA-ZEUS - Sky Thunder ×1, Super Starslayer TY-PHON - Sky Crisis ×1
: Level 8 payoffs (AA-ZEUS and TY-PHON through their alternate Summons).

**Generic Main Deck staples** — Ash Blossom & Joyous Spring ×3, Infinite Impermanence ×3, Ghost Ogre & Snow Rabbit ×2, Nibiru, the Primal Being ×2, Effect Veiler ×1, Droll & Lock Bird ×1

**Generic Extra Deck toolbox** — S:P Little Knight ×1, I:P Masquerena ×1, Underworld Goddess of the Closed World ×1, Chaos Angel ×1

### Engine roles

**Horus** — Level 8 monsters that Special Summon themselves from the GY while you control King's Sarcophagus. They need no Normal Summon, and they punish the opponent for removing your other cards.

- **Imsety, Glory of Horus** ×3 — Sends itself and 1 card from your hand to add King's Sarcophagus and draw 1. On the field: if their effect removes another card of yours, send 1 card on the field to the GY.
- **Hapi, Guidance of Horus** — Same GY Summon. If their effect removes another card of yours, return 2 cards from the GYs or banishment to the hand, or shuffle 2 into the Deck.
- **King's Sarcophagus** ×3 — Continuous Spell. Send 1 card from your hand to send a Horus monster from your Deck to the GY (up to 4 times a turn). Horus monsters can't be destroyed by effects that don't target them.
- **Walls of the Imperial Tomb** ×1 — Field Spell. Adds a Horus monster, then you put 1 card from your hand on the bottom of the Deck. Its name is King's Sarcophagus while in the Field Zone.

**Mitsurugi** — DARK Reptile Rituals. The Level 4 Mikoto monsters search when they are **Tributed**, so paying for a Ritual Summon refills your hand. Mitsurugi Mirror, Pre-Preparation of Rites and Ragged Records of Rites are extra ways to find the pieces.

- **Ame no Murakumo no Mitsurugi** ×2 — Level 8 Ritual. Special Summoned: destroy all their monsters. Quick Effect: when they activate anything, they discard 1 card or it is negated. Each effect once per turn across both copies.
- **Futsu no Mitama no Mitsurugi** — Level 8 Ritual, 3400 DEF. When they Special Summon, it revives a Reptile from your GY.
- **Mitsurugi no Mikoto, Aramasa** ×2 — Summoned or Tributed: adds a Mitsurugi monster (once per turn).
- **Mitsurugi no Mikoto, Saji** — Summoned or Tributed: adds a Mitsurugi Spell/Trap.
- **Mitsurugi Prayers** ×2 — Adds a Mitsurugi monster. Tribute a Reptile on activation to also Summon one from your hand or GY (you take 800 damage).
- **Mitsurugi Ritual** ×2 — Ritual Summons from your hand by Tributing up to 2 Reptiles **from your Deck**, or Ritual Summons straight from the Deck by Tributing from hand or field.
- **Mitsurugi Great Purification** — Normal Trap. Tribute Murakumo or Futsu to negate and destroy; the Tributed monster searches and comes back.
- **Dyna Mondo** (Extra, Link-2) — Made from a Ritual Monster + 1. On their turn, Tribute it to revive a Ritual Monster (Murakumo wipes again).

**Fiendsmith** — LIGHT Fiend monsters that turn into Link and Fusion Monsters without a Normal Summon.

- **Fiendsmith Engraver** ×2 — Discard it: add a Fiendsmith Spell/Trap (Tract). From the GY: shuffle another LIGHT Fiend from your GY into the Deck/Extra Deck to Special Summon itself. It can also send a Fiendsmith Equip Card you control and a monster on the field to the GY.
- **Lacrima the Crimson Tears** — Always treated as "Fiendsmith". Summoned: send a Fiendsmith card from your Deck to the GY. On their turn, from the GY: shuffle itself into the Deck to revive a Fiendsmith Link Monster from your GY.
- **Fabled Lurrie** — Discarded to the GY: it Special Summons itself. Becomes Link material for Requiem.
- **Fiendsmith's Tract** — Adds a LIGHT Fiend, then you discard 1 card (discard Lurrie). From the GY: banish it to Fusion Summon a Fiendsmith Fusion Monster from hand or field.
- **Fiendsmith's Requiem** (Link-1) — Tribute it: Special Summon a Fiendsmith monster from your hand or Deck.
- **Fiendsmith's Sequence** (Link-2) — Fusion Summons a Fiend Fusion Monster by shuffling its materials from your GY. Equipped to a LIGHT Fiend, it stops the opponent from targeting that monster.
- **Fiendsmith's Desirae** (Fusion) — Quick Effect negate on face-up cards, up to the Link Rating of the Link Monsters equipped to it. Sent to the GY: sends 1 card on the field to the GY.
- **Fiendsmith's Lacrima** (Fusion) — Their monsters lose 600 ATK. Fusion Summoned: add or revive a LIGHT Fiend. Sent to the GY: 1200 damage.

**Rank 8 toolbox** — **Titanic Galaxy** negates one Spell effect activated on the field each turn. **Photon Lord** negates an opponent's monster effect. **Garunix Eternity** destroys every other monster when it is Xyz Summoned. **Dingirsu** sends 1 of their cards to the GY. **AA-ZEUS** goes on top of any Xyz Monster that battled. **TY-PHON** goes on your highest-ATK monster after they Special Summon 2+ monsters from the Extra Deck.

**Hand traps and toolbox** — Ash Blossom ×3, Infinite Impermanence ×3, Ghost Ogre & Snow Rabbit ×2, Nibiru ×2, Effect Veiler and Droll & Lock Bird interrupt their turn; Mitsurugi Great Purification is the Set negate. **S:P Little Knight** banishes a card when it is made from a Link, Xyz, Fusion or Synchro Monster. **I:P Masquerena** Link Summons during their Main Phase. **Underworld Goddess** takes one of their monsters as material and negates the rest. **Chaos Angel** banishes a card when it is Special Summoned.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text. Entries added in v7.0 were generated from the 2026-12-03 API JSON by script._

### 6.1 Horus

#### Imsety, Glory of Horus — ×3

- Password **84941194** · Effect · DARK · Spellcaster · Level 8 · ATK 3000 / DEF 1800 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> If you control "King's Sarcophagus", you can Special Summon this card (from your GY). You can only Special Summon "Imsety, Glory of Horus" once per turn this way. You can only use each of the following effects of "Imsety, Glory of Horus" once per turn. You can send 2 cards from your hand to the GY, including this card; add 1 "King's Sarcophagus" from your Deck to your hand, then you can draw 1 card. If another card(s) you control leaves the field by an opponent's card effect, while this card is in your Monster Zone (except during the Damage Step): You can send 1 card on the field to the GY.

**Notes:**
- DARK Spellcaster Level 8, 3000/1800. Send itself + 1 card from hand → add King's Sarcophagus, then draw 1. Revives from the GY while you control "King's Sarcophagus" (Walls of the Imperial Tomb counts in the Field Zone).

#### Hapi, Guidance of Horus — ×1

- Password **47330808** · Effect · WIND · Beast-Warrior · Level 8 · ATK 2400 / DEF 1600 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> If you control "King's Sarcophagus", you can Special Summon this card (from your GY). You can only Special Summon "Hapi, Guidance of Horus" once per turn this way. If another card(s) you control leaves the field by an opponent's card effect, while this card is in your Monster Zone (except during the Damage Step): You can target 2 cards that are banished and/or in the GYs; either add both to the hand or shuffle both into the Deck. You can only use this effect of "Hapi, Guidance of Horus" once per turn.

**Notes:**
- WIND Beast-Warrior Level 8. Same GY Summon condition. When another card you control leaves the field by an opponent's effect: add or shuffle 2 cards from GY/banishment.

#### King's Sarcophagus — ×3

- Password **16528181** · **Continuous Spell** · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> "Horus" monsters you control cannot be destroyed by card effects that do not target them. You can send 1 card from your hand to the GY; send 1 "Horus" monster from your Deck to the GY. You can only use this effect of "King's Sarcophagus" up to four times per turn. Once per turn, at the start of the Damage Step, if your "Horus" monster battles an opponent's monster: You can send that opponent's monster to the GY.

**Notes:**
- Continuous Spell. Up to 4 times per turn: send 1 card from hand → send a Horus monster from Deck to GY. Horus monsters can't be destroyed by non-targeting effects.

#### Walls of the Imperial Tomb — ×1

- Password **26984177** · **Field Spell** · TCG release 2024-02-08 · TCG F&L: **Unlimited**

> This card's name becomes "King's Sarcophagus" while in the Field Zone. During your Main Phase: You can add 1 "Horus" monster from your Deck to your hand, then place 1 card from your hand on the bottom of the Deck. You can only use this effect of "Walls of the Imperial Tomb" once per turn. If you activate the effect of "Horus the Black Flame Deity": You can draw 1 card.

**Notes:**
- Field Spell; its name becomes "King's Sarcophagus" in the Field Zone (enables Imsety/Hapi GY Summons). Main Phase: add a Horus monster, then bottom a card. Its "Horus the Black Flame Deity" draw clause is dead (not run).

### 6.2 Mitsurugi

#### Ame no Murakumo no Mitsurugi — ×2

- Password **19899073** · Ritual Effect · DARK · Reptile · Level 8 · ATK 3200 / DEF 800 · TCG release 2025-01-23 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-01-23) — high fabrication risk, re-verify each session

> You can Ritual Summon this card with "Mitsurugi Ritual". If this card is Special Summoned: You can destroy all monsters your opponent controls. When your opponent activates a card or effect (Quick Effect): You can activate this effect; your opponent can discard 1 card, or that effect is negated. If this card is Tributed: You can add 1 "Mitsurugi" card from your Deck to your hand, except "Ame no Murakumo no Mitsurugi", then you can Special Summon this card. You can only use each effect of "Ame no Murakumo no Mitsurugi" once per turn.

**Notes:**
- DARK Reptile Ritual Level 8. **If Special Summoned** (including its Ritual Summon and its own Tribute-revival): destroy all monsters the opponent controls. Quick: opponent discards 1 or the effect is negated. If Tributed: add a Mitsurugi card, then you can Special Summon it.
- **×2 in v7.0**, but each effect is once per turn **by name**: one Summon wipe, one negate and one Tribute search per turn across both copies. The second copy is a spare for Pre-Preparation, Ragged Records, Dyna Mondo and Mitsurugi Great Purification.
- On the opponent's turn its once-per-turns are fresh, so a Special Summon there (Dyna Mondo, its own Tribute revival off Great Purification or Nibiru) destroys all their monsters again.

#### Futsu no Mitama no Mitsurugi — ×1

- Password **55397172** · Ritual Effect · DARK · Reptile · Level 8 · ATK 2000 / DEF 3400 · TCG release 2025-01-23 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-01-23) — high fabrication risk, re-verify each session

> You can Ritual Summon this card with "Mitsurugi Ritual". If your opponent Special Summons a monster(s) (except during the Damage Step): You can target 1 Reptile monster in your GY, except "Futsu no Mitama no Mitsurugi"; Special Summon it. You can only activate this effect of "Futsu no Mitama no Mitsurugi" once per Chain. If this card is Tributed: You can add 1 "Mitsurugi" card from your Deck to your hand, except "Futsu no Mitama no Mitsurugi", then you can Special Summon this card. You can only use this effect of "Futsu no Mitama no Mitsurugi" once per turn.

**Notes:**
- DARK Reptile Ritual Level 8, 2000/3400. When the opponent Special Summons: revive another Reptile from your GY (once per Chain). If Tributed: add a Mitsurugi card and Special Summon itself.

#### Mitsurugi no Mikoto, Aramasa — ×2

- Password **40543231** · Effect · DARK · Reptile · Level 4 · ATK 1200 / DEF 900 · TCG release 2025-05-01 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-05-01) — high fabrication risk, re-verify each session

> If this card is Normal or Special Summoned, or if this card is Tributed: You can add 1 "Mitsurugi" monster from your Deck to your hand, except "Mitsurugi no Mikoto, Aramasa". If another Reptile monster(s) you control would be destroyed by battle or card effect, you can Tribute this card instead. You can only use each effect of "Mitsurugi no Mikoto, Aramasa" once per turn.

**Notes:**
- DARK Reptile Level 4. Summoned or Tributed: add a Mitsurugi **monster**. Tributes itself to protect another Reptile.
- **×2 in v7.0.** Its search is once per turn by name, so Tributing both Aramasa together (e.g. Mitsurugi Ritual's second effect) gives only one search.

#### Mitsurugi no Mikoto, Saji — ×1

- Password **18176525** · Effect · DARK · Reptile · Level 4 · ATK 1000 / DEF 1700 · TCG release 2025-01-23 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-01-23) — high fabrication risk, re-verify each session

> If this card is Normal or Special Summoned, or if this card is Tributed: You can add 1 "Mitsurugi" Spell/Trap from your Deck to your hand. If another Reptile monster(s) you control would be destroyed by battle or card effect, you can Tribute this card instead. You can only use each effect of "Mitsurugi no Mikoto, Saji" once per turn.

**Notes:**
- DARK Reptile Level 4. Summoned or Tributed: add a Mitsurugi **Spell/Trap** (Ritual, Mirror, Prayers).

#### Mitsurugi Ritual — ×2

- Password **81560239** · **Ritual Spell** · TCG release 2025-01-23 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-01-23) — high fabrication risk, re-verify each session

> This card can be used to Ritual Summon any Reptile Ritual Monster. Activate 1 of these effects (but you can only use each effect of "Mitsurugi Ritual" once per turn);
> ● Ritual Summon 1 Reptile Ritual Monster from your Deck, by Tributing Reptile monsters from your hand or field whose total Levels equal the Level of the Ritual Monster.
> ● Ritual Summon 1 Reptile Ritual Monster from your hand, by Tributing up to 2 Reptile monsters from your hand, Deck, or field, whose total Levels equal the Level of the Ritual Monster.

**Notes:**
- Ritual Spell for any Reptile Ritual. Mode 1: Ritual Monster from **Deck**, Tributes from hand/field. Mode 2: Ritual Monster from hand, Tributing up to 2 Reptiles from hand, **Deck** or field — e.g. Aramasa + Saji (4 + 4) from the Deck, which triggers both of their "if Tributed" searches. It names no Ritual Monster, so **Pre-Preparation of Rites cannot add a monster with it**.

#### Mitsurugi Prayers — ×2

- Password **45171524** · **Quick-Play Spell** · TCG release 2025-01-23 · TCG F&L: **Unlimited** (OCG: Limited — do not import)
- ⚠ recent print (TCG 2025-01-23) — high fabrication risk, re-verify each session

> When you activate this card, you can also Tribute 1 Reptile monster in your hand or field; apply 1 of these effects, or if you Tributed a monster at activation, you can apply both effects in sequence.
> ● Add 1 "Mitsurugi" monster from your Deck to your hand.
> ● Take 800 damage, then you can Special Summon 1 "Mitsurugi" monster from your hand or GY, but it cannot attack directly.
> You can only activate 1 "Mitsurugi Prayers" per turn.

**Notes:**
- Quick-Play. Optionally Tribute a Reptile on activation to apply both: add a Mitsurugi monster, and/or take 800 to Special Summon a Mitsurugi from hand/GY. Tributing triggers "if Tributed" effects.
- **×2 in v8.0** (was 3). Only 1 can be activated per turn, so the cut copy was often a dead second Prayers.

#### Mitsurugi Mirror — ×1

- Password **49721684** · **Ritual Spell** · TCG release 2025-05-01 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-05-01) — high fabrication risk, re-verify each session

> This card can be used to Ritual Summon any Reptile Ritual Monster from your hand or GY. You must also Tribute Reptile monsters from your hand or field whose total Levels equal or exceed the Level of the Ritual Monster. If "Ame no Murakumo no Mitsurugi", "Futsu no Mitama no Mitsurugi", or "Ame no Habakiri no Mitsurugi" you control is Tributed, while this card is in your GY: You can shuffle this card into the Deck. You can only use each effect of "Mitsurugi Mirror" once per turn.

**Notes:**
- Ritual Spell (Ritual Monster from hand or GY; Tributes must equal or exceed its Level). It **names** Ame no Murakumo, Futsu no Mitama (and Ame no Habakiri — not run), so it is the Ritual Spell Pre-Preparation of Rites fetches. GY: shuffle itself back into the Deck when one of those you control is Tributed (refuels Pre-Preparation).

#### Pre-Preparation of Rites — ×2

- Password **13048472** · **Normal Spell** · TCG release 2016-05-05 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> Add 1 Ritual Spell from your Deck to your hand, and add 1 Ritual Monster from your Deck or GY to your hand whose name is mentioned on that Ritual Spell. You can only activate 1 "Pre-Preparation of Rites" per turn.

**Notes:**
- Adds a Ritual Spell + a Ritual Monster **whose name is mentioned on that Ritual Spell**: only **Mitsurugi Mirror + Ame no Murakumo or Futsu no Mitama** works here.

#### Ragged Records of Rites — ×1

- Password **24461358** · **Normal Spell** · TCG release 2026-07-02 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-07-02) — high fabrication risk, re-verify each session

> Reveal 1 Ritual Spell from your hand or Deck, and if you do, add 1 monster from your Deck to your hand that mentions that Spell's name. If a face-up Ritual Monster(s) you control leaves the field by card effect while this card is in your GY, and you do not control any face-up monsters, other than Ritual Monsters (except during the Damage Step): You can add this card from your GY to your hand. You can only use each effect of "Ragged Records of Rites" once per turn.

**Notes:**
- TCG 2026-07-02 (recent — re-verify). Reveal **Mitsurugi Ritual** → add Murakumo or Futsu (both mention it). GY recovery when a face-up Ritual Monster leaves by card effect and you control no non-Ritual face-up monsters.
- **×1 in v8.0** (was 2). Its GY effect can return it to the hand, which partly covers for the single copy.

#### Mitsurugi Great Purification — ×1

- Password **17954937** · **Normal Trap** · TCG release 2025-01-23 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-01-23) — high fabrication risk, re-verify each session

> When your opponent activates a card or effect: Tribute 1 Level 5 or higher Reptile monster; negate that effect, and if you do, destroy that card. You can banish this card from your GY, then target 1 Reptile monster in your GY; Special Summon it, and if you do, Tribute 1 other monster you control. You can only use 1 "Mitsurugi Great Purification" effect per turn, and only once that turn.

**Notes:**
- Normal Trap. Cost: Tribute 1 Level 5 or higher Reptile. Here that means only **Ame no Murakumo** or **Futsu no Mitama** (Level 8). It negates the opponent's effect and destroys that card.
- The cost still counts as Tributing. The Tributed Ritual Monster adds a Mitsurugi card and can Special Summon itself, and Mitsurugi Mirror in the GY can shuffle itself into the Deck. On the opponent's turn, Murakumo coming back this way destroys all their monsters if that effect is unused that turn.
- GY: banish it, target a Reptile in your GY, Special Summon it, then Tribute 1 other monster you control (a Mikoto Tributed this way searches).
- Only 1 "Mitsurugi Great Purification" effect per turn.

#### Dyna Mondo — ×1

- Password **73898890** · Link · EARTH · Cyberse · Link-2 · ATK 2200 · Arrows: Top, Bottom · TCG release 2023-02-09 · TCG F&L: **Unlimited**

> 2 monsters, including a Ritual Monster
> If this card is Special Summoned: You can target 1 card on the field and 1 Ritual Monster in your GY; shuffle both into the Deck. During your opponent's turn (Quick Effect): You can Tribute this card, then target 1 Ritual Monster in your GY; either add it to your hand or Special Summon it. You can only use each effect of "Dyna Mondo" once per turn.

**Notes:**
- **EARTH Cyberse** Link-2, 2200 ATK, arrows Top / Bottom. Materials: 2 monsters including a Ritual Monster (Murakumo or Futsu). It is neither a Mitsurugi card nor a Reptile.
- Special Summoned: target 1 card on the field **and** 1 Ritual Monster in your GY; shuffle both into the Deck. It needs both targets. The effect is optional, so skip it if that Ritual Monster is the one you want to revive later.
- Opponent's turn (Quick Effect): Tribute it, target a Ritual Monster in your GY; add it to your hand or Special Summon it. Special Summoning **Ame no Murakumo** this way lets Murakumo destroy all their monsters on their turn.
- A Ritual Monster can only be Special Summoned from the GY if it was properly Ritual Summoned first. Murakumo or Futsu used as Dyna Mondo's material qualifies. Adding to the hand has no such requirement.
- Murakumo or Futsu sent to the GY as Link material is not Tributed, so they don't search. Tributing Dyna Mondo itself triggers nothing Reptile-related.

### 6.3 Fiendsmith (new in v6.0)

#### Fiendsmith Engraver — ×2

- Password **60764609** · Effect · LIGHT · Fiend · Level 6 · ATK 1800 / DEF 2400 · TCG release 2024-07-18 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> You can discard this card; add 1 "Fiendsmith" Spell/Trap from your Deck to your hand. You can target 1 "Fiendsmith" Equip Card you control and 1 monster on the field; send them to the GY. If this card is in your GY: You can shuffle 1 other LIGHT Fiend monster from your GY into the Deck/Extra Deck; Special Summon this card. You can only use each effect of "Fiendsmith Engraver" once per turn.

**Notes:**
- LIGHT Fiend Level 6. Three separate once-per-turn effects: discard itself to search a "Fiendsmith" Spell/Trap (the only one here is Fiendsmith's Tract); send a "Fiendsmith" Equip Card you control + 1 monster on the field to the GY; Special Summon itself from the GY by shuffling another LIGHT Fiend from your GY into the Deck/Extra Deck.
- It is the named material for Fiendsmith's Desirae.
- Its discard is a **cost**. Ash Blossom can negate the search, but Engraver is still in the GY.

#### Lacrima the Crimson Tears — ×1

- Password **28803166** · Effect · LIGHT · Fiend · Level 4 · ATK 1200 / DEF 1200 · TCG release 2024-07-27 · TCG F&L: **Unlimited**

> (This card is always treated as a "Fiendsmith" card.)
> If this card is Normal or Special Summoned: You can send 1 "Fiendsmith" card from your Deck to the GY, except "Lacrima the Crimson Tears". During your opponent's turn, if this card is in your GY (Quick Effect): You can target 1 "Fiendsmith" Link Monster in your GY; shuffle this card into the Deck, and if you do, Special Summon that monster. You can only use each effect of "Lacrima the Crimson Tears" once per turn.

**Notes:**
- LIGHT Fiend Level 4, always treated as "Fiendsmith", so Requiem can Special Summon it from the Deck.
- Normal or Special Summoned: send a "Fiendsmith" card from the Deck to the GY (e.g. the second Engraver, which can then revive itself).
- On the opponent's turn, from the GY: shuffle itself into the Deck to revive a "Fiendsmith" **Link** Monster from your GY (Requiem or Sequence).

#### Fabled Lurrie — ×1

- Password **97651498** · Effect · LIGHT · Fiend · Level 1 · ATK 200 / DEF 400 · TCG release 2010-05-25 · TCG F&L: **Unlimited**

> If this card is discarded to the GY: Special Summon it.

**Notes:**
- LIGHT Fiend Level 1. Mandatory Special Summon, but only when **discarded**. Being *sent* from the hand (Imsety's cost, King's Sarcophagus's cost) is not a discard.
- In this list, Fiendsmith's Tract is its discard outlet. Lurrie is a LIGHT Fiend, so Tract can also search it.

#### Fiendsmith's Tract — ×1

- Password **98567237** · **Normal Spell** · TCG release 2024-07-18 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> Add 1 LIGHT Fiend monster from your Deck to your hand, then discard 1 card. You can banish this card from your GY; Fusion Summon 1 "Fiendsmith" Fusion Monster from your Extra Deck, using monsters from your hand or field. You can only use each effect of "Fiendsmith's Tract" once per turn.

**Notes:**
- Normal Spell. Adds any LIGHT Fiend (Engraver, Lacrima the Crimson Tears, Lurrie), **then discard 1 card**. Discarding Lurrie Summons it.
- GY: banish it to Fusion Summon a "Fiendsmith" Fusion Monster (Lacrima or Desirae) using monsters from your hand or field.

#### Fiendsmith's Requiem — ×1

- Password **2463794** · Link · LIGHT · Fiend · Link-1 · ATK 600 · Arrows: Bottom · TCG release 2024-07-18 · TCG F&L: **Unlimited**

> 1 LIGHT Fiend monster
> You can only Special Summon "Fiendsmith's Requiem(s)" once per turn. During the Main Phase (Quick Effect): You can Tribute this card; Special Summon 1 "Fiendsmith" monster from your hand or Deck. You can target 1 LIGHT non-Link Fiend monster you control; equip this card from your field or GY to that monster you control as an Equip Spell that gives it 600 ATK. You can only use this effect of "Fiendsmith's Requiem" once per turn.

**Notes:**
- Link-1, arrow Bottom. Material: 1 LIGHT Fiend. Hard once per turn on Special Summoning it.
- Main Phase Quick Effect: Tribute it → Special Summon a "Fiendsmith" monster from hand or **Deck** (Engraver or Lacrima the Crimson Tears). Ash Blossom can negate this.
- Can equip itself to a LIGHT non-Link Fiend for +600 ATK, which adds Link Rating 1 to Desirae's negate count.

#### Fiendsmith's Sequence — ×1

- Password **49867899** · Link · LIGHT · Fiend · Link-2 · ATK 1200 · Arrows: Bottom-Left, Bottom-Right · TCG release 2024-07-18 · TCG F&L: **Unlimited**

> 2 monsters, including a LIGHT Fiend monster
> During your Main Phase: You can Fusion Summon 1 Fiend Fusion Monster from your Extra Deck, by shuffling its materials from your GY into the Deck. You can target 1 LIGHT non-Link Fiend monster you control; equip this card from your field or GY to that monster you control as an Equip Spell with the following effect.
> ● Your opponent cannot target the equipped monster with card effects.
> You can only use each effect of "Fiendsmith's Sequence" once per turn.

**Notes:**
- Link-2, arrows Bottom-Left / Bottom-Right. Materials: 2 monsters including a LIGHT Fiend.
- Main Phase: Fusion Summon a **Fiend** Fusion Monster by shuffling its materials from your **GY** into the Deck. This is how the deck makes Desirae or Fiendsmith's Lacrima without a Polymerization card.
- Equipped to a LIGHT non-Link Fiend, the opponent can't target that monster. Equipped to Desirae, it adds Link Rating 2.

#### Fiendsmith's Desirae — ×1

- Password **82135803** · Fusion · LIGHT · Fiend · Level 9 · ATK 2800 / DEF 2400 · TCG release 2024-07-18 · TCG F&L: **Unlimited**

> "Fiendsmith Engraver" + 2 LIGHT Fiend monsters
> (Quick Effect): You can negate the effects of a number of face-up cards on the field, up to the total Link Rating of Link Monsters equipped to this card, until the end of this turn. If this card is sent to the GY: You can shuffle 1 other LIGHT Fiend monster from your GY into the Deck/Extra Deck, then target 1 card on the field; send it to the GY. You can only use each effect of "Fiendsmith's Desirae" once per turn.

**Notes:**
- LIGHT Fiend Fusion Level 9, 2800/2400. Materials: "Fiendsmith Engraver" + 2 LIGHT Fiend monsters.
- Quick Effect: negate face-up cards up to the **total Link Rating of Link Monsters equipped to it** (Sequence = 2, Requiem = 1). With nothing equipped it negates nothing.
- Sent to the GY: shuffle another LIGHT Fiend from the GY to send 1 card on the field to the GY.

#### Fiendsmith's Lacrima — ×1

- Password **46640168** · Fusion · LIGHT · Fiend · Level 6 · ATK 2400 / DEF 2400 · TCG release 2024-07-18 · TCG F&L: **Limited** (OCG: Unlimited — do not import)

> 2 LIGHT Fiend monsters
> Monsters your opponent controls lose 600 ATK. You can only use each of the following effects of "Fiendsmith's Lacrima" once per turn. If this card is Fusion Summoned: You can target 1 of your LIGHT Fiend monsters that is banished or in your GY; add it to your hand or Special Summon it. If this card is sent to the GY: You can shuffle 1 other LIGHT Fiend monster from your GY into the Deck/Extra Deck; inflict 1200 damage to your opponent.

**Notes:**
- LIGHT Fiend Fusion Level 6. **TCG Limited** (1 copy, legal). Materials: 2 LIGHT Fiend monsters.
- The opponent's monsters lose 600 ATK. Fusion Summoned: add or Special Summon a banished or GY LIGHT Fiend. Sent to the GY: 1200 damage.

### 6.4 Rank 8+ Xyz

#### Number 38: Hope Harbinger Dragon Titanic Galaxy — ×1

- Password **63767246** · Xyz · LIGHT · Dragon · Rank 8 · ATK 3000 / DEF 2500 · TCG release 2016-03-17 · TCG F&L: **Unlimited**

> 2 Level 8 monsters
> Once per turn, when a Spell Card or effect is activated on the field (Quick Effect): You can negate that effect, and if you do, attach that card to this card as material. When an opponent's monster declares an attack: You can detach 1 material from this card; change the attack target to this card and perform damage calculation. If a face-up Xyz Monster(s) you control is destroyed by battle or card effect: You can target 1 face-up Xyz Monster you control; it gains ATK equal to 1 of those destroyed monster's original ATK.

**Notes:**
- Xyz Summoned directly from 2 Level 8 monsters (Imsety, Hapi, Murakumo, Futsu). Draglubion, which used to place it, is cut in v7.0.

**Standing notes (all decks):**
- LIGHT / Dragon / Xyz Rank 8 / 3000 / 2500; a Dragon "Number". Once per turn negate a Spell effect activated on the field and attach that card.

#### Number 90: Galaxy-Eyes Photon Lord — ×1

- Password **8165596** · Xyz · LIGHT · Warrior · Rank 8 · ATK 2500 / DEF 3000 · TCG release 2018-06-28 · TCG F&L: **Unlimited**

> 2 Level 8 monsters
> If this card has a "Photon" card as material, it cannot be destroyed by card effects. You can only use each of the following effects of "Number 90: Galaxy-Eyes Photon Lord" once per turn.
> ● When an opponent's monster activates its effect (Quick Effect): You can detach 1 material from this card; negate that monster's effect, and if the detached material was a "Galaxy" card, destroy that card.
> ● During your opponent's turn (Quick Effect): You can take 1 "Photon" or "Galaxy" card from your Deck, and either add it to your hand or attach it to this card as material.

**Notes:**
- LIGHT Warrior Rank 8, 2500/3000. Materials: 2 Level 8 monsters (Imsety, Hapi, Murakumo, Futsu).
- **Live:** when an opponent's monster activates its effect (Quick Effect), detach 1 to negate that effect. Once per turn.
- **Dead:** the Main Deck has no "Photon" or "Galaxy" card. Its Deck search finds nothing, it never has the "Photon" material that protects it from destruction, and the detached material is never a "Galaxy" card, so the destroy rider never applies.

#### Garunix Eternity, Hyang of the Fire Kings — ×1

- Password **64182380** · Xyz · FIRE · Pyro · Rank 8 · ATK 3000 / DEF 2000 · TCG release 2023-12-07 · TCG F&L: **Unlimited**

> 2+ Level 8 monsters
> If this card is Xyz Summoned: You can destroy all other monsters on the field. You can detach 1 material from this card, then target 1 Spell/Trap on the field; destroy it, and if you do, this card gains 500 ATK. If this card is destroyed while it has material: You can Special Summon "Fire King" monsters from your GY, up to the number of materials this card had. You can only use each effect of "Garunix Eternity, Hyang of the Fire Kings" once per turn.

**Notes:**
- FIRE Pyro Rank 8, 3000/2000. Materials: **2 or more** Level 8 monsters (Imsety, Hapi, Murakumo, Futsu).
- Xyz Summoned: destroy **all other monsters on the field**, both sides. The destruction doesn't target, so Horus monsters survive it while you control King's Sarcophagus. Each Mikoto can Tribute itself to save one other Reptile.
- Detach 1: destroy a Spell/Trap, +500 ATK. Its "Fire King" revival is dead text (no Fire King monsters in this list).

#### Dingirsu, the Orcust of the Evening Star — ×1

- Password **93854893** · Xyz · DARK · Machine · Rank 8 · ATK 2600 / DEF 2100 · TCG release 2019-05-02 · TCG F&L: **Unlimited**

> 2 Level 8 monsters
> You can only Special Summon "Dingirsu, the Orcust of the Evening Star(s)" once per turn. You can also Xyz Summon this card by using an "Orcust" Link Monster you control as material. If a card(s) you control would be destroyed by battle or card effect, you can detach 1 material from this card instead. If this card is Special Summoned: You can activate 1 of these effects;
> ● Send 1 card your opponent controls to the GY.
> ● Attach 1 of your banished Machine monsters to this card as material.

**Notes:**
- Rank 8. Orcust alternate Summon dead. On Special Summon: send 1 opponent card to the GY.

#### Divine Arsenal AA-ZEUS - Sky Thunder — ×1

- Password **90448279** · Xyz · LIGHT · Machine · Rank 12 · ATK 3000 / DEF 3000 · TCG release 2020-11-05 · TCG F&L: **Unlimited**

> 2 Level 12 monsters
> Once per turn, if an Xyz Monster battled this turn, you can also Xyz Summon "Divine Arsenal AA-ZEUS - Sky Thunder" by using 1 Xyz Monster you control as material. (Transfer its materials to this card.) (Quick Effect): You can detach 2 materials from this card; send all other cards from the field to the GY. Once per turn, if another card(s) you control is destroyed by battle or an opponent's card effect: You can attach 1 card from your hand, Deck, or Extra Deck to this card as material.

**Standing notes (all decks):**
- LIGHT / Machine / Xyz Rank 12 / 3000 / 3000; alternate Xyz once per turn on 1 Xyz you control if an Xyz Monster battled this turn. Detach 2: send all other cards on the field to the GY.

#### Super Starslayer TY-PHON - Sky Crisis — ×1

- Password **93039339** · Xyz · DARK · Fiend · Rank 12 · ATK 2900 / DEF 2900 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> 2 Level 12 monsters
> During the turn, or turn after, your opponent Special Summoned 2 or more monsters from the Extra Deck, you can also Xyz Summon this card by using 1 monster you control with the highest ATK (your choice, if tied). (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. Once per turn: You can detach 1 material from this card; return 1 monster from the field to the hand.

**Standing notes (all decks):**
- DARK / **Fiend** / **Xyz** Rank 12 / 2900 / 2900; standard materials **2 Level 12 monsters** (not 3; not a Dragon; not 4000/4000).
- Alternate Xyz Summon: during the turn (or the turn after) the opponent Special Summoned 2+ monsters from the Extra Deck, using **your single highest-ATK monster**; then you can't Normal/Special Summon the rest of that turn.
- While this Xyz-Summoned card is face-up, **neither player** can activate effects of monsters with 3000+ ATK — that includes your own 3000+ ATK monsters. It does not stop Extra Deck summons; it only reacts to them. Detach 1: return 1 monster to the hand (once per turn).

### 6.5 Generic Main Deck staples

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

#### Infinite Impermanence — ×3

- Password **10045474** · **Normal Trap** · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> Target 1 face-up monster your opponent controls; negate its effects (until the end of this turn), then, if this card was Set before activation and is on the field at resolution, for the rest of this turn all other Spell/Trap effects in this column are negated. If you control no cards, you can activate this card from your hand.

**Standing notes (all decks):**
- Negates a face-up opponent monster's effects until end of turn. Hand activation only if you control **no cards**.
- Column lock applies only if it was **Set before activation AND is still on the field when it resolves** — hand activation never gives the lock, and the lock also negates **your own** Spell/Trap effects in that column. No ATK/DEF clause, no banish clause (both are common fabrications).

#### Nibiru, the Primal Being — ×2

- Password **27204311** · Effect · LIGHT · Rock · Level 11 · ATK 3000 / DEF 600 · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> During the Main Phase, if your opponent Normal or Special Summoned 5 or more monsters this turn (Quick Effect): You can Tribute as many face-up monsters on the field as possible, and if you do, Special Summon this card from your hand, then Special Summon 1 "Primal Being Token" (Rock/LIGHT/Level 11/ATK ?/DEF ?) to your opponent's field. (This Token's ATK/DEF become the combined original ATK/DEF of the Tributed monsters.) You can only use this effect of "Nibiru, the Primal Being" once per turn.

**Notes:**
- LIGHT Rock Level 11, 3000/600. From the hand during either Main Phase, once the opponent has Normal or Special Summoned 5+ monsters that turn.
- It Tributes **every** face-up monster on the field, yours included, then gives the opponent a Primal Being Token with the combined original ATK/DEF of the Tributed monsters.
- Your Mitsurugi monsters Tributed this way still get their "if Tributed" effects: Murakumo and Futsu add a card and can Special Summon themselves, and a Mikoto searches. Murakumo returning this way can then destroy all their monsters, Token included, if its Special Summon effect is unused that turn **(ruling — verify the timing)**.
- Imsety and Hapi Tributed this way can Summon themselves from the GY again on your next Main Phase while you control King's Sarcophagus. Nibiru is your own card, so their "opponent's card effect" abilities don't trigger.
- No Rank 11 remains in the Extra Deck (Pain Gainer is cut).
- **×2 in v8.0.** Its effect is once per turn by name, so a second Nibiru in the same hand waits for a later turn. It is also a board breaker going second: a 2nd copy makes it likelier you hold one when they combo.

#### Ghost Ogre & Snow Rabbit — ×2

- Password **59438930** · Tuner · LIGHT · Psychic · Level 3 · ATK 0 / DEF 1800 · TCG release 2015-05-14 · TCG F&L: **Unlimited**

> When a monster on the field activates its effect, or when a Spell/Trap that is already face-up on the field activates its effect (Quick Effect): You can send this card from your hand or field to the GY; destroy that card on the field. You can only use this effect of "Ghost Ogre & Snow Rabbit" once per turn.

**Notes:**
- LIGHT Psychic Tuner Level 3, 0/1800. Quick Effect from the hand (or field): send it to the GY to **destroy** a monster on the field that activates its effect, or a Spell/Trap that is **already face-up** on the field when it activates its effect (Field Spells, Continuous Spells/Traps, Pendulum Scales). Once per turn.
- It destroys rather than negates: the effect still resolves. It does not answer a Spell/Trap card's own activation from the hand or a Set position.
- **Back in v8.0** (cut in v7.0). It is the deck's only hand trap for face-up Spell/Trap effects.

#### Effect Veiler — ×1

- Password **97268402** · Tuner · LIGHT · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-08-07 · TCG F&L: **Unlimited**

> During your opponent's Main Phase (Quick Effect): You can send this card from your hand to the GY, then target 1 Effect Monster your opponent controls; negate the effects of that face-up monster your opponent controls, until the end of this turn.

**Notes:**
- LIGHT Spellcaster Tuner Level 1. Works **only during the opponent's Main Phase**, from the hand. It targets and negates a face-up Effect Monster's effects until end of turn.
- Its effect is a hand-only Quick Effect ("send this card from your hand to the GY"); it is not a Trap and can't be Set.

### 6.6 Generic Extra Deck toolbox

#### S:P Little Knight — ×1

- Password **29301450** · Link · DARK · Warrior · Link-2 · ATK 1600 · Arrows: Left, Right · TCG release 2023-10-19 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> 2 Effect Monsters
> If this card is Link Summoned using a Fusion, Synchro, Xyz, or Link Monster as material: You can target 1 card on the field or in either GY; banish it, also your monsters cannot attack directly this turn. When your opponent activates a card or effect (Quick Effect): You can target 2 face-up monsters on the field, including a monster you control; banish both until the End Phase. You can only use each effect of "S:P Little Knight" once per turn.

**Notes:**
- With I:P Masquerena as one material it can be Link Summoned during the opponent's Main Phase, and its banish triggers because Masquerena is a Link Monster.

**Standing notes (all decks):**
- DARK / Warrior / Link-2 / ATK 1600 / Arrows **Left, Right**; materials **2 Effect Monsters** (not Tuner + non-Tuner).
- On-summon banish (1 card on the field **or in either GY**) only if Link Summoned using a Fusion/Synchro/Xyz/Link Monster; your monsters then can't attack directly that turn. Quick Effect when the opponent activates something: banish 2 face-up monsters (one must be yours) until the End Phase. Each once per turn. TCG Unlimited (OCG Limited — do not import).

#### I:P Masquerena — ×1

- Password **65741787** · Link · DARK · Cyberse · Link-2 · ATK 800 · Arrows: Bottom-Left, Bottom-Right · TCG release 2019-10-24 · TCG F&L: **Unlimited**

> 2 non-Link Monsters
> During your opponent's Main Phase, you can (Quick Effect): Immediately after this effect resolves, Link Summon 1 Link Monster using materials you control, including this card. You can only use this effect of "I:P Masquerena" once per turn. A Link Monster that used this card as material cannot be destroyed by your opponent's card effects.

**Notes:**
- DARK Cyberse Link-2, 800 ATK, arrows Bottom-Left / Bottom-Right. Materials: 2 non-Link monsters.
- Opponent's Main Phase (Quick Effect): Link Summon using materials you control, including Masquerena. Targets here: **S:P Little Knight** (Masquerena + 1 Effect Monster; its banish triggers because Masquerena is a Link), **Dyna Mondo** (Masquerena + Murakumo or Futsu), **Fiendsmith's Sequence** (Masquerena + a LIGHT Fiend), **Underworld Goddess** (Masquerena + 3 more Effect Monsters you control).
- A Link Monster that used it as material can't be destroyed by the opponent's card effects.

#### Underworld Goddess of the Closed World — ×1

- Password **98127546** · Link · LIGHT · Fiend · Link-5 · ATK 3000 · Arrows: Top, Top-Right, Right, Bottom, Bottom-Right · TCG release 2021-02-04 · TCG F&L: **Unlimited**

> 4+ Effect Monsters
> You can also use 1 monster your opponent controls as material to Link Summon this card. If this card is Link Summoned: You can negate the effects of all face-up monsters your opponent currently controls. This Link Summoned card is unaffected by your opponent's activated effects, unless they target this card. Once per turn, when your opponent activates a card or effect that Special Summons a monster(s) from the GY (Quick Effect): You can negate the activation.

**Notes:**
- LIGHT Fiend Link-5, 3000 ATK. Materials: 4+ Effect Monsters, and 1 of them can be a monster your opponent controls.
- Link Summoned: negate the effects of all face-up monsters the opponent controls.
- Unaffected by the opponent's activated effects unless they target it.
- Once per turn (Quick Effect): negate the activation of a card or effect that Special Summons from the GY.
- It is a LIGHT Fiend, so Engraver, Desirae and Fiendsmith's Lacrima can shuffle it from your GY into the Extra Deck for their effects. It is a Link Monster, so Requiem and Sequence can't equip to it.
- 3000 ATK: under your own TY-PHON its Quick Effect can't be activated.

#### Chaos Angel — ×1

- Password **22850702** · Synchro · DARK · Fiend · Level 10 · ATK 3500 / DEF 2800 · TCG release 2023-05-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters
> For this card's Synchro Summon, you can treat 1 LIGHT or DARK monster you control as a Tuner. If this card is Special Summoned: You can target 1 card on the field; banish it. This card gains these effects based on the original Attributes of materials used for its Synchro Summon.
> ● LIGHT: Synchro Monsters you control are unaffected by monster effects activated by your opponent.
> ● DARK: Monsters you control cannot be destroyed by battle.

**Notes:**
- DARK Fiend Synchro Level 10, 3500/2800. You can treat 1 LIGHT or DARK monster you control as the Tuner, so it needs no real Tuner. In-deck Level 10 sums: Engraver (6) + Lacrima the Crimson Tears or any Mikoto (4); Desirae (9) + Lurrie (1).
- Special Summoned: target and banish 1 card on the field.
- It gains effects by the materials' original Attributes. LIGHT: your Synchro Monsters are unaffected by monster effects the opponent activates. DARK: your monsters can't be destroyed by battle. Engraver (LIGHT) + a Mikoto (DARK) gives both.
- Whether the "LIGHT or DARK" requirement covers the Tuner as well as the non-Tuners is a **(ruling — verify)** point. Every in-deck material listed above is LIGHT or DARK anyway.

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Rank 8:** Imsety / Hapi / Murakumo / Futsu are all Level 8 → Titanic Galaxy, Photon Lord, Garunix, Dingirsu.
- **King's Sarcophagus discards** pay for Imsety (send to GY → GY revival) and fill the GY for Hapi. These are *sends*, not discards, so they **don't trigger Fabled Lurrie**.
- **Garunix + Horus:** Xyz Summon Garunix from Murakumo + Futsu while Imsety/Hapi sit beside King's Sarcophagus. Garunix destroys every other monster, the Horus monsters stay, and Murakumo/Futsu went to the GY as materials (not Tributed, so no searches).
- **Fiendsmith and Horus share no once-per-turns,** and neither needs the Normal Summon. Imsety's "send 2 cards from your hand" cost can pitch a spare Fiendsmith card, but Lurrie only works off Tract's discard.
- **Desirae's negate count** equals the Link Rating equipped to it: Sequence (2) + Requiem (1) = up to 3.
- **S:P Little Knight** gets its on-Summon banish if one of its materials is a Link (Requiem, Sequence, Masquerena), Xyz, Fusion or Synchro Monster.
- **Chaos Angel** can come off Fiendsmith bodies (Engraver + Lacrima the Crimson Tears) or Engraver + a Mikoto.
- **Murakumo's Summon wipe** fires on any Special Summon, including its own Tributed revival (once per turn). Its once-per-turns are fresh on the opponent's turn, so Dyna Mondo, Mitsurugi Great Purification or Nibiru can set it off there.
- **Mitsurugi Great Purification's cost** Tributes Murakumo or Futsu. The Tributed monster adds a Mitsurugi card and can Special Summon itself, and Mirror in the GY can shuffle itself into the Deck: one Tribute pays for the negate and refills.
- **Dyna Mondo** needs a Ritual Monster as material. Murakumo or Futsu used as material go to the GY without being Tributed (no search). Its opponent's-turn effect can only Special Summon a Ritual Monster that was properly Ritual Summoned; Murakumo used as its material qualifies.
- **I:P Masquerena** turns two non-Link monsters into S:P Little Knight, Dyna Mondo or Fiendsmith's Sequence during the opponent's Main Phase. Masquerena only uses materials you control.
- **Underworld Goddess** can use 1 of the opponent's monsters as material. Going second it removes one monster and negates the rest.
- **Nibiru** (×2, once per turn by name) Tributes both fields. Your Tributed Mitsurugi monsters still trigger. Imsety and Hapi can come back from the GY on your next Main Phase.
- **Ghost Ogre** destroys a monster that activates its effect, or a face-up Spell/Trap that activates its effect. It is a Tuner, but no line here Synchro Summons with it.
- **TY-PHON stops your own 3000+ ATK monsters too:** Imsety, Murakumo, Titanic Galaxy, Garunix, AA-ZEUS, Underworld Goddess, Chaos Angel and Nibiru can't activate effects while it is on the field.

### Additional facts

- **The Mikoto monsters search when Tributed for anything**: a Ritual Summon, Mitsurugi Prayers, Great Purification's GY effect, Nibiru, or protecting another Reptile. Each one does it once per turn, and the two Aramasa share one search.
- **AA-ZEUS can be Xyz Summoned on top of any Xyz Monster that battled this turn.** Its Quick Effect sends every other card on the field to the GY.

---

## 8. Game plans & sample lines

### Game plan

**One-line pitch:** Three engines that need no Normal Summon. The **Horus** monsters Summon themselves from the GY for free while King's Sarcophagus is on the field. The **Mitsurugi** Ritual Monsters wipe the opponent's monsters and make them pay for every effect. **Fiendsmith** turns one card into Desirae, an untargetable negate. Spare Level 8s overlay into a Rank 8.

**Going first:** Ritual Summon **Ame no Murakumo** and **Futsu no Mitama**, make **Desirae** with Sequence equipped (Line D), and bring out Imsety + Hapi beside them. Set **Mitsurugi Great Purification** if you have it. Each effect they activate meets Murakumo's "discard a card or it's negated", Desirae negates up to 2 face-up cards, and Great Purification negates and destroys while its Tribute refills your hand. Spare Level 8s can become **Photon Lord** (negates a monster effect) or **Titanic Galaxy** (negates a Spell effect).

**Going second:** Murakumo destroys every monster they control when it is Special Summoned. **Garunix Eternity** does the same for both fields, and your Horus monsters survive it. **Underworld Goddess** uses one of their monsters as material and negates the rest. Chaos Angel and S:P Little Knight banish what's left. Infinite Impermanence and Effect Veiler stop a single monster on their turn, Ghost Ogre destroys a monster or face-up Spell/Trap that activates its effect, and two Nibiru punish a long combo.

**How it wins:** After Murakumo's wipe, Murakumo + Futsu + Imsety + Hapi attack directly for **10,600** (Line C). Going first, the Horus monsters keep coming back from the GY every turn, and Dyna Mondo can bring Murakumo back on their turn to wipe them again.

**Best opening cards:**

- **Walls of the Imperial Tomb** ×1 — Field Spell that adds Imsety or Hapi, and counts as King's Sarcophagus while it is in the Field Zone.
- **Imsety, Glory of Horus** ×3 — Send it and 1 other card from your hand: add King's Sarcophagus and draw 1. Then it Summons itself from the GY.
- **Mitsurugi Prayers** ×2 — Adds any Mitsurugi monster. If you Tribute a Reptile as you activate it, it also Summons one from your hand or GY.
- **Pre-Preparation of Rites** ×2 — Adds Mitsurugi Mirror **and** Murakumo or Futsu: a Ritual Spell and its monster from one card.
- **Fiendsmith Engraver** ×2 — Discard it to start Line D on its own.

**What stops the plan:**

- **Ash Blossom.** It can negate Imsety's search (you still lose both cards you sent), Prayers, Walls, Engraver's search, Tract, Requiem's Summon and Lacrima's send. Start with the engine you can afford to lose; the three engines don't share any once-per-turn.
- **Losing King's Sarcophagus.** The Horus monsters only come back while it is face-up. Walls of the Imperial Tomb in the Field Zone is your second copy, and only 1 Walls is run now, so try to have both.
- **Droll & Lock Bird.** After your first search, nothing more can be added from the Deck to the hand that turn: Walls, Imsety, Prayers, Pre-Preparation, Ragged Records, the Mikoto searches, Engraver and Tract all stop. Mitsurugi Ritual's Tributes from the Deck and Requiem's Special Summon from the Deck don't add cards to the hand, so they still work.

_Lines re-checked on 2026-12-07 against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested; practise them before relying on them._

### Line A — Walls into Imsety + Hapi

**What this combo is about:** The Horus engine from one Field Spell and two spare cards, with no Normal Summon. Walls finds Imsety. Imsety sends itself to the GY to find the real King's Sarcophagus, and Sarcophagus sends Hapi from the Deck. Both then Summon themselves from the GY, because you control King's Sarcophagus.

**Starting hand:** Walls of the Imperial Tomb, Droll & Lock Bird, Effect Veiler · **Normal Summon:** not needed

1. **Activate Walls of the Imperial Tomb** in your Field Zone. While it is there, its name is King's Sarcophagus.
2. Walls' effect: **add Imsety** from your Deck, then put 1 card from your hand (here Effect Veiler) on the bottom of your Deck.
3. Imsety's effect: send Imsety and 1 other card (here Droll & Lock Bird) from your hand to the GY. **Add King's Sarcophagus**, then draw 1.
4. You control "King's Sarcophagus" (Walls), so **Special Summon Imsety** from your GY.
5. Activate King's Sarcophagus. Send the card you drew from your hand to the GY, then **send Hapi** from your Deck to the GY.
6. **Special Summon Hapi** from your GY the same way.

**End board:** Imsety + Hapi with both Sarcophagus cards. Effects that destroy without targeting can't destroy them. If their effect removes one of your other cards, Imsety sends 1 card on the field to the GY and Hapi returns 2 cards from the GYs or banishment. If they are destroyed anyway, they Summon themselves again next turn.

**Key rules:**

- Opening Imsety and no Walls? Start at step 3, then activate King's Sarcophagus and continue.
- Imsety and Hapi can each Summon themselves from the GY once per turn.
- King's Sarcophagus's send effect costs 1 card from your hand each time. A second Imsety in hand is a good card to send. Don't send Fabled Lurrie expecting it to Summon itself: that needs a discard.

### Line B — Mitsurugi Ritual into Murakumo and Futsu

**What this combo is about:** Two Spells become both Ritual bosses. Mitsurugi Ritual pays for Murakumo by Tributing two Level 4s **from your Deck**, and each one searches because it was Tributed. Mitsurugi Mirror then Tributes Murakumo to Summon Futsu, and Murakumo searches and comes straight back.

**Starting hand:** Mitsurugi Prayers, Mitsurugi Ritual · **Normal Summon:** not needed

1. Activate Mitsurugi Prayers without Tributing: **add Ame no Murakumo** from your Deck.
2. Activate Mitsurugi Ritual, second effect: **Ritual Summon Murakumo** from your hand by Tributing Aramasa + Saji (Level 4 + 4) from your Deck.
3. Murakumo was Special Summoned: **destroy all monsters your opponent controls** (this is your board wipe when going second).
4. Aramasa was Tributed: **add Futsu no Mitama**. Saji was Tributed: **add Mitsurugi Mirror**.
5. Activate Mitsurugi Mirror: **Ritual Summon Futsu** from your hand by Tributing Murakumo (Level 8) from your field.
6. Murakumo was Tributed: **add a Mitsurugi card** (e.g. Mitsurugi Great Purification), then Murakumo Special Summons itself.
7. Set **Mitsurugi Great Purification**. Your Normal Summon is still unused.

**End board:** Murakumo + Futsu, with Mitsurugi Great Purification Set. Each turn, the first time they activate something, Murakumo makes them discard 1 card or it is negated. When they Special Summon, Futsu revives Aramasa or Saji, which searches again.

**Key rules:**

- Mitsurugi Ritual has two effects, each once per turn. Only the one that Summons from your **hand** can Tribute from the Deck.
- Each Murakumo effect is once per turn, so it doesn't wipe their field again when it comes back in step 6.
- Only 1 Mitsurugi Prayers per turn. With a Mikoto in hand, Tribute it on activation to get both of Prayers' effects.
- The two Aramasa share one search per turn, so Tribute Aramasa + Saji (not Aramasa + Aramasa) in step 2.
- To keep going on their turn, Set **Mitsurugi Great Purification**: it Tributes Murakumo or Futsu to negate and destroy, and the Tributed monster searches and comes back. Murakumo returning on their turn destroys all their monsters.

### Line C — Going second: wipe, then 10,600 damage

**What this combo is about:** Lines B and A in the same turn. Murakumo destroys all their monsters, then four Level 8s attack directly: Murakumo 3200 + Imsety 3000 + Hapi 2400 + Futsu 2000 = **10,600**.

**Starting hand:** Mitsurugi Prayers, Mitsurugi Ritual, Walls of the Imperial Tomb + 2 other cards · **Normal Summon:** not needed (optional extra attacker: the second Aramasa)

1. Play **Line B steps 1–6**. Murakumo destroys all their monsters, Futsu is Ritual Summoned, and Murakumo comes back after adding a Mitsurugi card (here the **second Aramasa**, still in the Deck after step 2 of Line B).
2. Activate **Walls of the Imperial Tomb**: add Imsety, then put 1 of your other cards on the bottom of the Deck.
3. Imsety's effect: send Imsety and your last other card to the GY. **Add King's Sarcophagus**, then draw 1.
4. You control "King's Sarcophagus" (Walls), so **Special Summon Imsety** from your GY.
5. Activate King's Sarcophagus. Send the drawn card from your hand to the GY, then **send Hapi** from your Deck to the GY. **Special Summon Hapi** from your GY.
6. Optional: Normal Summon the second Aramasa (1200 ATK). Its search was already used this turn when the first Aramasa was Tributed, so it is only an extra attacker. That makes 11,800.
7. **Battle Phase:** attack directly with Murakumo, Imsety, Hapi and Futsu.

**End board:** If it doesn't end the game, you keep Murakumo + Futsu + Imsety + Hapi beside both Sarcophagus cards, which is the normal going-first board.

**Key rules:**

- Their Spells and Traps are not touched. To clear one first, Xyz Summon **Dingirsu** from Imsety + Hapi and send it to the GY, but the attack then totals 7,800 (Murakumo 3200 + Dingirsu 2600 + Futsu 2000), short of 8,000 unless the second Aramasa (1200) is Normal Summoned, which makes 9,000.
- Neither Ritual Monster came from Mitsurugi Prayers' second effect, which would stop it attacking directly.
- Murakumo's wipe is once per turn. A monster they Special Summon during your Battle Phase stays, but Murakumo's Quick Effect still makes them discard or lose the effect.
- Other finishes: **Garunix Eternity** from Murakumo + Futsu destroys every other monster and the Horus monsters survive. **Underworld Goddess** negates their monsters on its Link Summon. After an Xyz Monster battles, **AA-ZEUS** on top of it can detach 2 to send every other card on the field to the GY.

### Line D — Fiendsmith: one Engraver into Desirae

**What this combo is about:** One card and no Normal Summon make a 2800 ATK Fusion Monster that the opponent can't target and that negates up to 2 face-up cards on their turn. Lacrima the Crimson Tears stays in the GY to revive a Fiendsmith Link later.

**Starting hand:** Fiendsmith Engraver · **Normal Summon:** not needed

1. Discard **Fiendsmith Engraver**: **add Fiendsmith's Tract**.
2. Activate Tract: **add Fabled Lurrie**, then discard 1 card: **discard Lurrie**.
3. Lurrie was discarded: it **Special Summons itself**.
4. **Link Summon Fiendsmith's Requiem** using Lurrie (1 LIGHT Fiend).
5. Requiem (Quick Effect, Main Phase): Tribute it; **Special Summon Lacrima the Crimson Tears** from your Deck.
6. Lacrima was Special Summoned: **send the second Fiendsmith Engraver** from your Deck to the GY.
7. Engraver's GY effect: shuffle Requiem from your GY into the Extra Deck; **Special Summon Engraver**.
8. **Link Summon Fiendsmith's Sequence** using Engraver + Lacrima.
9. Sequence: **Fusion Summon Fiendsmith's Desirae** by shuffling Engraver + Engraver + Lurrie from your GY into the Deck. Leave Lacrima in the GY.
10. Sequence: **equip it to Desirae** from the field.

**End board:** Desirae (2800 ATK) with Sequence equipped: the opponent can't target it, and its Quick Effect negates up to 2 face-up cards. Lacrima the Crimson Tears in the GY can revive Sequence on their turn if Sequence goes to the GY. Your Normal Summon is untouched for Line B or a Mikoto.

**Key rules:**

- Requiem can only be Special Summoned once per turn, so after step 7 it can't come back this turn.
- Ash Blossom can hit steps 1, 2, 5 and 6. Engraver is still in the GY after step 1 even if Ash negates the search.
- Each Engraver effect is once per turn by name: the discard (step 1) and the GY Summon (step 7) are different effects, so both are fine.
- The Fusion Summon in step 9 uses only GY materials, so nothing on the field is spent.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Droll & Lock Bird | If a card(s) is added from the Main Deck to your opponent's hand, except during the Draw Phase (Quick Effect): You can send this card from your hand to the GY; for the rest of this turn, cards cannot be added from either player's Main Deck to the hand. |
| Dingirsu, the Orcust of the Evening Star | You can only Special Summon "Dingirsu, the Orcust of the Evening Star(s)" once per turn. |
| Super Starslayer TY-PHON - Sky Crisis | (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. |
| Super Starslayer TY-PHON - Sky Crisis | While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. |
| Fiendsmith's Requiem | You can only Special Summon "Fiendsmith's Requiem(s)" once per turn. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 39 different cards (55 copies) in this build. **String matching only**: §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "King's Sarcophagus" | Imsety, Glory of Horus, Walls of the Imperial Tomb, Hapi, Guidance of Horus | live — exact card: Walls of the Imperial Tomb ×1, King's Sarcophagus ×3 |
| "Horus" | Walls of the Imperial Tomb, King's Sarcophagus | name-string match — 4 copies across 2 cards: Imsety, Glory of Horus, Hapi, Guidance of Horus |
| "Horus the Black Flame Deity" | Walls of the Imperial Tomb | **NOT IN THIS BUILD — possible dead text (verify)** |
| "Mitsurugi Ritual" | Ame no Murakumo no Mitsurugi, Futsu no Mitama no Mitsurugi | live — exact card: Mitsurugi Ritual ×2 |
| "Mitsurugi" | Ame no Murakumo no Mitsurugi, Futsu no Mitama no Mitsurugi, Mitsurugi no Mikoto, Aramasa, Mitsurugi no Mikoto, Saji, Mitsurugi Prayers | name-string match — 12 copies across 8 cards: Ame no Murakumo no Mitsurugi, Futsu no Mitama no Mitsurugi, Mitsurugi no Mikoto, Aramasa, Mitsurugi no Mikoto, Saji, Mitsurugi Mirror, Mitsurugi Ritual, Mitsurugi Prayers, Mitsurugi Great Purification |
| "Ame no Murakumo no Mitsurugi" | Mitsurugi Mirror | live — exact card: Ame no Murakumo no Mitsurugi ×2 |
| "Futsu no Mitama no Mitsurugi" | Mitsurugi Mirror | live — exact card: Futsu no Mitama no Mitsurugi ×1 |
| "Ame no Habakiri no Mitsurugi" | Mitsurugi Mirror | **NOT IN THIS BUILD — possible dead text (verify)** |
| "Fiendsmith" | Fiendsmith Engraver, Lacrima the Crimson Tears, Fiendsmith's Tract, Fiendsmith's Requiem | name-string match — 8 copies across 7 cards: Fiendsmith Engraver, Fiendsmith's Desirae, Fiendsmith's Lacrima, Fiendsmith's Requiem, Fiendsmith's Sequence, Fiendsmith's Tract, Lacrima the Crimson Tears |
| "Fiendsmith Engraver" | Fiendsmith's Desirae | live — exact card: Fiendsmith Engraver ×2 |
| "Photon" | Number 90: Galaxy-Eyes Photon Lord | **dead text** (the only string match is Photon Lord's own name; no "Photon" card is in the Main Deck) |
| "Galaxy" | Number 90: Galaxy-Eyes Photon Lord | **dead text for its effects** — string matches are Photon Lord itself and Number 38: Hope Harbinger Dragon Titanic Galaxy, both in the Extra Deck; no "Galaxy" card is in the Main Deck for the search or as a detachable material |
| "Orcust" | Dingirsu, the Orcust of the Evening Star | **dead text** (the only string match is Dingirsu's own name; no "Orcust" Link Monsters are run) |
| "Fire King" | Garunix Eternity, Hyang of the Fire Kings | **NOT IN THIS BUILD — dead text** (the only string match is Garunix's own name; no "Fire King" monsters are run) |
| "Primal Being Token" | Nibiru, the Primal Being | live — a Token Nibiru creates; not a deck card |

### Fusion Monster summon-legality check (automated)

| Fusion Monster | Materials (verbatim) | Fusion-Summon legality |
|---|---|---|
| Fiendsmith's Lacrima | 2 LIGHT Fiend monsters | ✅ Fusion Summon legal (no summon restriction) |
| Fiendsmith's Desirae | "Fiendsmith Engraver" + 2 LIGHT Fiend monsters | ✅ Fusion Summon legal (no summon restriction) |

No Polymerization card is in the Main Deck. The Fusion Monsters are reached through **Fiendsmith's Sequence** (any Fiend Fusion, GY materials) and **Fiendsmith's Tract** from the GY ("Fiendsmith" Fusion, hand/field materials).

---

## 11. Strengths

- Three engines (Horus, Mitsurugi, Fiendsmith), none of which needs the Normal Summon or another engine.
- Murakumo, and Garunix going second, destroy every monster they control; Horus survives Garunix.
- Murakumo can wipe again on their turn through Dyna Mondo, Mitsurugi Great Purification or Nibiru.
- Horus monsters return from the GY every turn for free.
- Desirae with Sequence is an untargetable negate made from one card.
- Going second: Underworld Goddess, Chaos Angel, S:P Little Knight, two Nibiru and a 10,600-damage line.
- 13 interaction cards: two or more in 64.9% of going-second hands (exact odds).

## 12. Weaknesses

- Ash Blossom can answer Imsety, Prayers, Walls and most Fiendsmith steps.
- The Horus half stops if King's Sarcophagus and the single Walls are removed.
- Only 1 Saji, and no Kusanagi since v8.0: nothing returns a Mitsurugi card from the GY or banishment. The second Aramasa adds no second search in the same turn.
- Only 1 Ragged Records and 2 Prayers: fewer ways into the Ritual Monsters than v7.0 (one-card starter odds 90.0% → 87.7%).
- Two Nibiru can be drawn together; only one can be used per turn.
- No Draglubion → Numeron finisher: lethal needs four attackers on board.
- Nibiru and Garunix remove your own monsters too.

## 13. Matchup notes

- Combo: Ash ×3, Imperm ×3, Ghost Ogre ×2, Nibiru ×2, Veiler, Droll, plus Murakumo, Desirae, Photon Lord and Great Purification on board.
- Control: Imsety/Hapi recursion; Lacrima the Crimson Tears revives a Fiendsmith Link on their turn; Dyna Mondo revives a Ritual Monster on their turn.

---

## 14. Common AI misconceptions — master list

1. Walls of the Imperial Tomb is a Continuous Spell — FALSE: it's a Field Spell named King's Sarcophagus in the Field Zone.
2. Pre-Preparation works with Mitsurugi Ritual — FALSE.
3. Fabled Lurrie Summons itself off Imsety's or King's Sarcophagus's cost — FALSE: those *send*. Lurrie needs a *discard*.
4. Garunix Eternity's wipe destroys Imsety/Hapi — FALSE while you control King's Sarcophagus (the destruction doesn't target).
5. Dyna Mondo is a Mitsurugi or Reptile card — FALSE: it's an EARTH Cyberse. Tributing it triggers no Mikoto, and Murakumo/Futsu used as its material aren't Tributed.
6. Desirae negates on its own — FALSE: its count is the Link Rating of Link Monsters equipped to it.
7. Effect Veiler works on your own turn or on Spells/Traps — FALSE: opponent's Main Phase only, face-up Effect Monster only.
8. Two Murakumo give two Summon wipes in one turn — FALSE: each Murakumo effect is once per turn by name.
9. Photon Lord can search here — FALSE: no "Photon" or "Galaxy" card is in the Main Deck.
10. Imsety/Hapi Tributed by your own Nibiru trigger their "opponent's card effect" abilities — FALSE: Nibiru is your card.
11. This build still runs Draglubion / Numeron Dragon / Pain Gainer / The Seven Sins — FALSE since v7.0. Super Polymerization has been out since v6.0.
12. This build runs Kusanagi, 3 Prayers or 2 Ragged Records — FALSE since v8.0. Ghost Ogre ×2 is back in v8.0 (it was cut in v7.0).

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Imsety, Glory of Horus | 3 | Unlimited | 3 | ✅ | Unlimited |
| Walls of the Imperial Tomb | 1 | Unlimited | 3 | ✅ | Unlimited |
| King's Sarcophagus | 3 | Unlimited | 3 | ✅ | Unlimited |
| Ragged Records of Rites | 1 | Unlimited | 3 | ✅ | Unlimited |
| Ame no Murakumo no Mitsurugi | 2 | Unlimited | 3 | ✅ | Unlimited |
| Futsu no Mitama no Mitsurugi | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mitsurugi no Mikoto, Aramasa | 2 | Unlimited | 3 | ✅ | Unlimited |
| Mitsurugi no Mikoto, Saji | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mitsurugi Great Purification | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mitsurugi Mirror | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mitsurugi Ritual | 2 | Unlimited | 3 | ✅ | Unlimited |
| Mitsurugi Prayers | 2 | Unlimited | 3 | ✅ | Limited |
| Ash Blossom & Joyous Spring | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Droll & Lock Bird | 1 | **Limited** | 1 | ✅ | Limited |
| Infinite Impermanence | 3 | Unlimited | 3 | ✅ | Unlimited |
| Hapi, Guidance of Horus | 1 | Unlimited | 3 | ✅ | Unlimited |
| Pre-Preparation of Rites | 2 | Unlimited | 3 | ✅ | Limited |
| Fiendsmith Engraver | 2 | Unlimited | 3 | ✅ | Limited |
| Lacrima the Crimson Tears | 1 | Unlimited | 3 | ✅ | Unlimited |
| Fabled Lurrie | 1 | Unlimited | 3 | ✅ | Unlimited |
| Fiendsmith's Tract | 1 | Unlimited | 3 | ✅ | Limited |
| Effect Veiler | 1 | Unlimited | 3 | ✅ | Unlimited |
| Nibiru, the Primal Being | 2 | Unlimited | 3 | ✅ | Unlimited |
| Ghost Ogre & Snow Rabbit | 2 | Unlimited | 3 | ✅ | Unlimited |
| Dingirsu, the Orcust of the Evening Star | 1 | Unlimited | 3 | ✅ | Unlimited |
| Number 38: Hope Harbinger Dragon Titanic Galaxy | 1 | Unlimited | 3 | ✅ | Unlimited |
| Divine Arsenal AA-ZEUS - Sky Thunder | 1 | Unlimited | 3 | ✅ | Unlimited |
| Super Starslayer TY-PHON - Sky Crisis | 1 | Unlimited | 3 | ✅ | Unlimited |
| S:P Little Knight | 1 | Unlimited | 3 | ✅ | Limited |
| Fiendsmith's Requiem | 1 | Unlimited | 3 | ✅ | Unlimited |
| Fiendsmith's Lacrima | 1 | **Limited** | 1 | ✅ | Unlimited |
| Fiendsmith's Sequence | 1 | Unlimited | 3 | ✅ | Unlimited |
| Fiendsmith's Desirae | 1 | Unlimited | 3 | ✅ | Unlimited |
| Chaos Angel | 1 | Unlimited | 3 | ✅ | Unlimited |
| Garunix Eternity, Hyang of the Fire Kings | 1 | Unlimited | 3 | ✅ | Unlimited |
| Number 90: Galaxy-Eyes Photon Lord | 1 | Unlimited | 3 | ✅ | Unlimited |
| I:P Masquerena | 1 | Unlimited | 3 | ✅ | Unlimited |
| Dyna Mondo | 1 | Unlimited | 3 | ✅ | Unlimited |
| Underworld Goddess of the Closed World | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Imsety, Glory of Horus | 84941194 | Effect | DARK | Spellcaster | 8 | 3000 | 1800 |
| Ame no Murakumo no Mitsurugi | 19899073 | Ritual Effect | DARK | Reptile | 8 | 3200 | 800 |
| Futsu no Mitama no Mitsurugi | 55397172 | Ritual Effect | DARK | Reptile | 8 | 2000 | 3400 |
| Mitsurugi no Mikoto, Aramasa | 40543231 | Effect | DARK | Reptile | 4 | 1200 | 900 |
| Mitsurugi no Mikoto, Saji | 18176525 | Effect | DARK | Reptile | 4 | 1000 | 1700 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner | FIRE | Zombie | 3 | 0 | 1800 |
| Droll & Lock Bird | 94145021 | Effect | WIND | Spellcaster | 1 | 0 | 0 |
| Hapi, Guidance of Horus | 47330808 | Effect | WIND | Beast-Warrior | 8 | 2400 | 1600 |
| Fiendsmith Engraver | 60764609 | Effect | LIGHT | Fiend | 6 | 1800 | 2400 |
| Lacrima the Crimson Tears | 28803166 | Effect | LIGHT | Fiend | 4 | 1200 | 1200 |
| Fabled Lurrie | 97651498 | Effect | LIGHT | Fiend | 1 | 200 | 400 |
| Effect Veiler | 97268402 | Tuner | LIGHT | Spellcaster | 1 | 0 | 0 |
| Dingirsu, the Orcust of the Evening Star | 93854893 | Xyz | DARK | Machine | Rank 8 | 2600 | 2100 |
| Nibiru, the Primal Being | 27204311 | Effect | LIGHT | Rock | 11 | 3000 | 600 |
| Ghost Ogre & Snow Rabbit | 59438930 | Tuner | LIGHT | Psychic | 3 | 0 | 1800 |
| Number 38: Hope Harbinger Dragon Titanic Galaxy | 63767246 | Xyz | LIGHT | Dragon | Rank 8 | 3000 | 2500 |
| Divine Arsenal AA-ZEUS - Sky Thunder | 90448279 | Xyz | LIGHT | Machine | Rank 12 | 3000 | 3000 |
| Super Starslayer TY-PHON - Sky Crisis | 93039339 | Xyz | DARK | Fiend | Rank 12 | 2900 | 2900 |
| Garunix Eternity, Hyang of the Fire Kings | 64182380 | Xyz | FIRE | Pyro | Rank 8 | 3000 | 2000 |
| S:P Little Knight | 29301450 | Link | DARK | Warrior | Link-2 | 1600 | — |
| Fiendsmith's Requiem | 2463794 | Link | LIGHT | Fiend | Link-1 | 600 | — |
| Fiendsmith's Sequence | 49867899 | Link | LIGHT | Fiend | Link-2 | 1200 | — |
| Fiendsmith's Lacrima | 46640168 | Fusion | LIGHT | Fiend | 6 | 2400 | 2400 |
| Fiendsmith's Desirae | 82135803 | Fusion | LIGHT | Fiend | 9 | 2800 | 2400 |
| Chaos Angel | 22850702 | Synchro | DARK | Fiend | 10 | 3500 | 2800 |
| Number 90: Galaxy-Eyes Photon Lord | 8165596 | Xyz | LIGHT | Warrior | Rank 8 | 2500 | 3000 |
| I:P Masquerena | 65741787 | Link | DARK | Cyberse | Link-2 | 800 | — |
| Dyna Mondo | 73898890 | Link | EARTH | Cyberse | Link-2 | 2200 | — |
| Underworld Goddess of the Closed World | 98127546 | Link | LIGHT | Fiend | Link-5 | 3000 | — |

| Spell / Trap | Password | Type |
|---|---|---|
| Walls of the Imperial Tomb | 26984177 | Field Spell |
| King's Sarcophagus | 16528181 | Continuous Spell |
| Ragged Records of Rites | 24461358 | Normal Spell |
| Mitsurugi Mirror | 49721684 | Ritual Spell |
| Mitsurugi Ritual | 81560239 | Ritual Spell |
| Mitsurugi Prayers | 45171524 | Quick-Play Spell |
| Mitsurugi Great Purification | 17954937 | Normal Trap |
| Infinite Impermanence | 10045474 | Normal Trap |
| Pre-Preparation of Rites | 13048472 | Normal Spell |
| Fiendsmith's Tract | 98567237 | Normal Spell |

---

## 17. NOT IN THIS BUILD registry

_Text kept verbatim for reference. None of these cards are in the current list. Ghost Ogre & Snow Rabbit (cut in v7.0) is back in v8.0 and now lives in §6. Mitsurugi Great Purification, Nibiru, I:P Masquerena and Photon Lord (cut in v6.0) and Dyna Mondo (cut in v4.0) came back in v7.0._

### Cut in v8.0

#### Mitsurugi no Mikoto, Kusanagi — cut in v8.0 (was ×1, Main)
- Password **82782870** · Effect · DARK · Reptile · Level 4 · ATK 1600 / DEF 400 · TCG release 2025-01-23 · TCG F&L: **Unlimited**

> If this card is Normal or Special Summoned, or if this card is Tributed: You can target 1 "Mitsurugi" card in your GY or banishment, except "Mitsurugi no Mikoto, Kusanagi"; add it to your hand. If another Reptile monster(s) you control would be destroyed by battle or card effect, you can Tribute this card instead. You can only use each effect of "Mitsurugi no Mikoto, Kusanagi" once per turn.

### Cut in v7.0

#### Number 97: Draglubion — cut in v7.0 (was ×1, Extra)
- Password **28400508** · Xyz · DARK · Dragon · Rank 8 · ATK 3000 / DEF 3000 · TCG release 2019-07-11 · TCG F&L: **Unlimited**

> 2 Level 8 monsters
> Your opponent cannot target this card with card effects. You can detach 1 material from this card; take 2 Dragon "Number" monsters with different names from your Extra Deck and/or GY, except "Number 97: Draglubion", Special Summon 1 of them and attach the other to it as material, also for the rest of this turn you cannot Special Summon other monsters, or declare an attack, except with that Special Summoned monster. You can only use this effect of "Number 97: Draglubion" once per turn.

#### Number 100: Numeron Dragon — cut in v7.0 (was ×1, Extra)
- Password **57314798** · Xyz · LIGHT · Dragon · Rank 1 · ATK 0 / DEF 0 · TCG release 2016-08-18 · TCG F&L: **Unlimited**

> 2 "Number" Xyz Monsters with the same name and Rank
> Once per turn: You can detach 1 Xyz Material from this card; this card gains ATK equal to the combined Ranks of all Xyz Monsters currently on the field x 1000, until the end of your opponent's turn. When this card is destroyed by card effect: You can destroy as many monsters on the field as possible (min. 1), then each player Sets 1 Spell/Trap Card from their Graveyard to their field. When an opponent's monster declares an attack while this card is in your Graveyard and you have no cards in your hand or field: You can Special Summon this card.

#### Number 84: Pain Gainer — cut in v7.0 (was ×1, Extra)
- Password **26556950** · Xyz · DARK · Insect · Rank 11 · ATK 0 / DEF 0 · TCG release 2016-03-17 · TCG F&L: **Unlimited**

> 2 Level 11 monsters
> You can also Xyz Summon this card by using a Rank 8, 9, or 10 DARK Xyz Monster you control with 2 or more Xyz Materials as the Xyz Material. (Xyz Materials attached to that monster also become Xyz Materials on this card.) This card gains DEF equal to the combined Ranks of all Xyz Monsters you control x 200. While this card has Xyz Material, each time your opponent activates a Spell/Trap Card, inflict 600 damage to your opponent immediately after it resolves. Once per turn: You can detach 1 Xyz Material from this card; destroy all face-up monsters your opponent controls with DEF less than or equal to this card's.

#### Number 77: The Seven Sins — cut in v7.0 (was ×1, Extra)
- Password **62541668** · Xyz · DARK · Fiend · Rank 12 · ATK 4000 / DEF 3000 · TCG release 2016-03-17 · TCG F&L: **Unlimited**

> 2 Level 12 monsters
> You can also Xyz Summon this card by using a Rank 10 or 11 DARK Xyz Monster you control as the Xyz Material. (Xyz Materials attached to that monster also become Xyz Materials on this card.) If Summoned this way, the following effect cannot be activated this turn. Once per turn: You can detach 2 Xyz Materials from this card; banish as many Special Summoned monsters your opponent controls as possible, then attach 1 of those banished monsters to this card as Xyz Material. If this face-up card on the field would be destroyed by battle or card effect, you can detach 1 Xyz Material from this card instead.

### Cut in v6.0 (still out)

#### Super Polymerization — cut in v6.0 (was ×3, Main)
- Password **48130397** · **Quick-Play Spell** · TCG release 2008-01-26 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)

> Discard 1 card; Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from either field as Fusion Material. Neither player can activate cards or effects in response to this card's activation.

#### Favorite HERO Flame Wingman — cut in v6.0 (was ×1, Extra)
- Password **13243124** · Fusion · WIND · Warrior · Level 6 · ATK 2100 / DEF 1200 · TCG release 2026-09-04 · TCG F&L: **Unlimited**

> 2 monsters with the same Type but different Attributes
> (This card is always treated as an "Elemental HERO" card.)
> When an attack is declared involving this card and a monster with 2200 or more ATK: You can make this card gain 1000 ATK, then you can Special Summon 1 Level 4 or lower monster from your hand in Defense Position. If a monster(s) was destroyed by battle this turn (Quick Effect): You can Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from your hand or field. You can only use each effect of "Favorite HERO Flame Wingman" once per turn.

#### Garura, Wings of Resonant Life — cut in v6.0 (was ×1, Extra)
- Password **11765832** · Fusion · DARK · Winged Beast · Level 6 · ATK 1500 / DEF 2400 · TCG release 2022-08-04 · TCG F&L: **Unlimited**

> 2 monsters with the same Type and Attribute, but different names
> Any battle damage your opponent takes from battles involving this card is doubled. If this card is sent to the GY: You can draw 1 card. You can only use this effect of "Garura, Wings of Resonant Life" once per turn.

#### Mudragon of the Swamp — cut in v6.0 (was ×1, Extra)
- Password **54757758** · Fusion · WATER · Wyrm · Level 4 · ATK 1900 / DEF 1600 · TCG release 2018-08-30 · TCG F&L: **Unlimited**

> 2 monsters with the same Attribute but different Types
> Your opponent cannot target this card, or monsters on the field with the same Attribute as this card, with card effects. Once per turn (Quick Effect): You can declare 1 Attribute; this card becomes that Attribute until the end of this turn.

#### Starving Venom Fusion Dragon — cut in v6.0 (was ×1, Extra)
- Password **41209827** · Fusion · DARK · Dragon · Level 8 · ATK 2800 / DEF 2000 · TCG release 2016-11-03 · TCG F&L: **Unlimited**

> 2 DARK monsters on the field, except Tokens
> If this card is Fusion Summoned: You can make this card gain ATK equal to 1 opponent's Special Summoned monster, until the end of this turn. Once per turn: You can target 1 Level 5 or higher monster your opponent controls; until the End Phase, this card's name becomes that monster's original name, and replace this effect with that monster's original effects. If this Fusion Summoned card is destroyed: You can destroy all your opponent's Special Summoned monsters.

### Cut in v5.0

#### Pot of Prosperity — cut in v5.0 (was ×1, Main)
- Password **84211599** · **Normal Spell** · TCG release 2021-02-04 · TCG F&L: **Limited**

> Banish 3 or 6 cards of your choice from your Extra Deck, face-down; for the rest of this turn after this card resolves, any damage your opponent takes is halved, also excavate cards from the top of your Deck equal to the number of cards banished, add 1 excavated card to your hand, place the rest on the bottom of your Deck in any order. You can only activate 1 "Pot of Prosperity" per turn. You cannot draw cards by card effects the turn you activate this card.

#### Terraforming — cut in v5.0 (was ×1, Main)
- Password **73628505** · **Normal Spell** · TCG release 2003-07-18 · TCG F&L: **Limited**

> Add 1 Field Spell from your Deck to your hand.

---

## 18. AI error log (this deck lineage)

- 2026-11-30: a summarizing web fetch of the API returned paraphrased card text instead of verbatim text. It was **discarded**, and all v6.0 card data was taken from the raw API JSON instead. No fabricated text entered this guide.
- 2026-11-30: a full-text comparison found that v5.0's Pre-Preparation of Rites text said "listed" where the current official text says "mentioned". This is a wording update in the source, not a change in function. Fixed in §6.
- 2026-12-07: the 5 cards whose counts changed (Ghost Ogre, Nibiru, Mitsurugi Prayers, Ragged Records, Kusanagi) were re-pulled as raw JSON and compared by script; all matched. Lines B and C were rewritten because Kusanagi left the list, not because of an error.
- 2026-12-03: all 39 cards were re-pulled as raw JSON and compared by script. Every card whose text was already in this guide matched exactly; no corrections were needed. Line C (Draglubion → Numeron Dragon) was removed because those cards left the list, not because of an error.

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 8.0 | 2026-12-07 | Owner's pasted list. Main: Kusanagi cut; Ragged Records 2→1; Mitsurugi Prayers 3→2; Nibiru 1→2; Ghost Ogre & Snow Rabbit ×2 returns. Extra unchanged. Interaction 10→13. Lines B and C rewritten without Kusanagi; Ghost Ogre entry restored to §6 and Kusanagi moved to §17. |
| 7.0 | 2026-12-03 | Rebuilt from the owner's pasted list. Main: Ghost Ogre ×2 cut; Walls 2→1; Pre-Preparation 3→2; Murakumo 1→2; Aramasa 1→2; Mitsurugi Great Purification and Nibiru return. Extra: Draglubion, Numeron Dragon, Pain Gainer, Seven Sins cut; Photon Lord, I:P Masquerena, Dyna Mondo return; Underworld Goddess of the Closed World added. Line C rewritten (going-second 10,600 OTK); game plan, interactions, audits and registry updated. |
| 6.0 | 2026-11-30 | Rebuilt from the owner's .ydk. Main: Walls 3→2; Super Polymerization ×3, Nibiru, Mitsurugi Great Purification cut; Fiendsmith Engraver ×2, Lacrima the Crimson Tears, Fabled Lurrie, Fiendsmith's Tract, Effect Veiler added. Extra: Photon Lord, I:P Masquerena, Garura, Mudragon, Starving Venom, Flame Wingman cut; Fiendsmith's Requiem, Sequence, Lacrima, Desirae, Chaos Angel, Garunix Eternity added. Line D (Fiendsmith) added; Lines A–C updated. |
| 5.0 | 2026-11-11 | Pot of Prosperity, Terraforming cut; Ragged Records 3→2; Mitsurugi Great Purification added; Ghost Ogre ×2 added (returns after the v4.0 cut). |
| 4.1 | 2026-10-26 | List identical to v4.0. Full YGOPRODeck re-pull and regeneration. |
| 4.0 | 2026-10-23 | Habakiri cut (Forbidden), Veiler ×2 and Ghost Ogre cut; Droll, Terraforming added; Ragged Records 2→3; Super Poly 2→3; Dugares (Forbidden) and Dyna Mondo cut; Pain Gainer, Seven Sins added. |

---

**Version 8.0 · list of 2026-12-07 (owner's pasted list) · Main 40 / Extra 15 verified · card data YGOPRODeck API 2026-12-03 / 2026-12-07 · banlist Konami 10/19/2026 · use this document as ground truth for this build in all future AI analyses.**
