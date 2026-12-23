# Radiant Typhoon / Angelechy / Albaz — AI-Consumable Reference Guide (v9.0)

| Field | Value |
|---|---|
| Version | **9.0** |
| Decklist date | 2026-12-13 (owner-approved changes to the 2026-11-14 list — **authoritative over any other source**) |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), raw JSON pulled 2026-10-26 for every card in this list; line-by-line SHA-256 check against the source confirmed no transcription drift. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). Cards added in v7.0 (Radiant Typhoon Varuroon, the Marine Eidolon) were pulled from the same API on 2026-11-11 or carried verbatim from sibling guides of this suite (2026-10-26 pull). v9.0: Lava Golem, Evenly Matched and Nibiru, the Primal Being were checked word for word against Konami's card database (db.yugioh-card.com) on 2026-12-13; stats from the YGOPRODeck API the same day. |
| Banlist data | `banlist_info` field from the same API pull (2026-10-26); consistent with the TCG F&L list effective 2026-10-19 for every card cross-checked against this project's notes. Re-check the live Konami list before events. v7.0: every added card was checked against Konami's Forbidden & Limited page (status updated 10/19/2026) on 2026-11-11; where that page and `banlist_info` disagree, Konami wins. v8.0: no cards added; Radiant Typhoon Swen and Radiant Typhoon Manifestation were re-checked on Konami's Forbidden & Limited page (list of 10/19/2026) on 2026-11-14 — neither is listed. v9.0: Lava Golem, Evenly Matched, Nibiru and Fallen of Albaz checked on Konami's Forbidden & Limited page (status updated 10/19/2026) on 2026-12-13 — none is listed (all Unlimited). |
| Lineage | Continues the Radiant Typhoon/Angelechy lineage (last delivered: v8.0, list of 2026-11-14). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **v5.0 data errors corrected:** Garura is a **Fusion** (v5.0 said Xyz); Titaniklad is **DEF 2500** (v5.0 said 2000); Mirrorjade is **Level 8** (v5.0 said 10).
2. **Three Mystical Space Typhoons are run**, so every MST clause is live: Chant/Vision/Manifestation Set themselves when destroyed by MST, Fonix/Varuroon revive when MST is activated, Varuroon's negate needs MST in the GY.
3. **Fonix and Varuroon Special Summon from hand off ANY Quick-Play Spell activation** — yours or the opponent's, including Super Polymerization and The Fallen & The Virtuous. **Evenly Matched is a Trap**, so it does **not** trigger Fonix, Varuroon or Meghala.
4. **Dead text:** The Fallen & The Virtuous's Ecclesia mode (no Ecclesia), Angelechy Bastion's Shatranga placement (no Shatranga), Marine Eidolon's Continuous Trap placement (no Radiant Typhoon Continuous Trap).
5. **Lock conflicts:** Meghala → only **WIND** Special Summons for the rest of the turn (blocks every Angelechy, Fusion, TY-PHON and S:P; Marine Eidolon is WIND and stays legal). Angelechy Opposition → only LIGHT/DARK **Synchro** from the Extra Deck that turn (blocks Marine Eidolon).
6. **With one Titaniklad and one Mirrorjade**, Mirrorjade's Quick Effect has exactly **one** cost card (Titaniklad) and The Fallen & The Virtuous's destroy mode has exactly two (Titaniklad, Mirrorjade) while they are in the Extra Deck.
7. **Lava Golem (new in v9.0)** goes to **your opponent's** field by Tributing 2 monsters they control. The 1000 damage each Standby Phase hits **its controller** ("your Standby Phase … Take 1000 damage"), so while they control it **they** take the damage, not you. The turn you Summon it you **cannot Normal Summon or Set** — no Normal Summoned Fallen of Albaz that turn. It is FIRE, so Meghala's WIND-only lock blocks it.
8. **Evenly Matched (new in v9.0)** is a Normal Trap. From the hand only if **you control no cards**; it resolves at the end of the Battle Phase and makes the opponent banish face-down until they control as many cards as you.

---

## 2. Lineage & changes

v9.0 applies the owner's 2026-12-13 changes, in line with the custom suggestions from the deck audit: the three Forbidden Droplet, Droll & Lock Bird, one Ash Blossom and one Super Polymerization become **Evenly Matched ×3**, **Lava Golem ×1**, a second **Nibiru** and a second **Fallen of Albaz**. The Extra Deck is unchanged. The deck now runs 3 Traps.

- **Interaction: 8** (Ash ×2, Nibiru ×2, Evenly Matched ×3, Lava Golem) — 76.4% to see one in 6 cards (unchanged from v8.0's 8).
- **Board breakers: 8** (Evenly Matched ×3, Nibiru ×2, Super Polymerization ×2, Lava Golem) — 76.4% in 6 cards, up from 71.1% with v8.0's 7 (Forbidden Droplet ×3, Super Polymerization ×3, Nibiru).
- **Trade-off:** Forbidden Droplet was a Quick-Play, so it also triggered Fonix and Varuroon from the hand. Evenly Matched and Lava Golem do not.

**Programmatic diff vs the v8.0 list (2026-11-14):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Forbidden Droplet | 3 | 0 | CUT → NOT IN THIS BUILD |
| Main | Droll & Lock Bird | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Ash Blossom & Joyous Spring | 3 | 2 | ↓ |
| Main | Super Polymerization | 3 | 2 | ↓ |
| Main | Evenly Matched | 0 | 3 | NEW |
| Main | Lava Golem | 0 | 1 | NEW |
| Main | Nibiru, the Primal Being | 1 | 2 | ↑ |
| Main | Fallen of Albaz | 1 | 2 | ↑ |

**Earlier history (kept for reference):**

v8.0 applies the owner's 2026-11-14 change: the third Radiant Typhoon Swen (now owned) replaces the second Radiant Typhoon Manifestation. Starters go from 10 to 11 (about 82% to open one in 5 cards). Manifestation stays at 1 as a target for Swen's search. The Extra Deck is unchanged.

**Diff vs the v7.0 list (2026-11-11):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Radiant Typhoon Swen | 2 | 3 | ↑ |
| Main | Radiant Typhoon Manifestation | 2 | 1 | ↓ |

---

## 3. Deck overview

**Archetype:** Radiant Typhoon WIND Quick-Play/MST engine + Angelechy Synchro placement + a Fallen of Albaz / Super Polymerization Fusion package; Evenly Matched ×3, Lava Golem, Nibiru ×2 and Ash ×2 for interaction.

**Engines:**
- **Radiant Typhoon:** Eldam ×3 (search RT monster or MST), Swen ×3 (search RT Spell/Trap or MST), Meghala (Deck Summon on RT Quick-Play/MST activation), Fonix ×2, Varuroon ×2; Quick-Plays Chant (Limited), Vision ×3, Manifestation ×1; MST ×3.
- **Angelechy:** Problem ×3, Opposition ×3, Terraforming → Destrier ×2, Enlisted ×2, Bastion, Seneschal.
- **Albaz/Fusion:** Fallen of Albaz ×2, Super Polymerization ×2, The Fallen & The Virtuous ×2 → Titaniklad, Mirrorjade, Garura ×2, Starving Venom, Mudragon.
- **Generic:** TY-PHON, S:P Little Knight. **Radiant Typhoon Link:** Varuroon, the Marine Eidolon (2 Radiant Typhoon monsters; adds MST).

---

## 4. Decklist & count verification

**Main Deck: 40** = 18 Monsters + 19 Spells + 3 Traps ✅  
**Extra Deck: 15** = 6 Fusion + 1 Xyz + 2 Link + 4 Synchro + 2 Synchro Tuner ✅  
_Counts computed programmatically from the v9.0 list._

### Main Deck (40)

**Monsters (18)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 2 | Radiant Typhoon Fonix, the Great Flame | Effect | WIND / Pyro | 9 | 3000 / 0 |
| 2 | Radiant Typhoon Varuroon, the Vibrant Vortex | Effect | WIND / Aqua | 9 | 0 / 3000 |
| 2 | Nibiru, the Primal Being | Effect | LIGHT / Rock | 11 | 3000 / 600 |
| 2 | Ash Blossom & Joyous Spring | Tuner | FIRE / Zombie | 3 | 0 / 1800 |
| 3 | Radiant Typhoon Eldam | Effect | WIND / Beast | 3 | 1300 / 800 |
| 3 | Radiant Typhoon Swen | Effect | WIND / Beast-Warrior | 3 | 1600 / 400 |
| 1 | Radiant Typhoon Meghala | Effect | WIND / Fairy | 3 | 500 / 1500 |
| 2 | Fallen of Albaz | Effect | DARK / Dragon | 4 | 1800 / 0 |
| 1 | Lava Golem | Effect | FIRE / Fiend | 8 | 3000 / 2500 |

**Spells (19)**

| Qty | Card | Type |
|---|---|---|
| 1 | Radiant Typhoon Chant | **Quick-Play Spell** |
| 3 | Radiant Typhoon Vision | **Quick-Play Spell** |
| 3 | Mystical Space Typhoon | **Quick-Play Spell** |
| 2 | The Fallen & The Virtuous | **Quick-Play Spell** |
| 2 | Super Polymerization | **Quick-Play Spell** |
| 3 | Angelechy Problem | **Field Spell** |
| 1 | Terraforming | **Normal Spell** |
| 1 | Radiant Typhoon Manifestation | **Quick-Play Spell** |
| 3 | Angelechy Opposition | **Normal Spell** |

**Traps (3)**

| Qty | Card | Type |
|---|---|---|
| 3 | Evenly Matched | **Normal Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 1 | Titaniklad the Ash Dragon | Fusion | DARK / Dragon | Lv 8 | 2500 / 2500 | "Fallen of Albaz" + 1 monster with 2500 or more ATK |
| 1 | Mirrorjade the Iceblade Dragon | Fusion | DARK / Wyrm | Lv 8 | 3000 / 2500 | "Fallen of Albaz" + 1 Fusion, Synchro, Xyz, or Link Monster |
| 2 | Garura, Wings of Resonant Life | Fusion | DARK / Winged Beast | Lv 6 | 1500 / 2400 | 2 monsters with the same Type and Attribute, but different names |
| 1 | Starving Venom Fusion Dragon | Fusion | DARK / Dragon | Lv 8 | 2800 / 2000 | 2 DARK monsters on the field, except Tokens |
| 1 | Mudragon of the Swamp | Fusion | WATER / Wyrm | Lv 4 | 1900 / 1600 | 2 monsters with the same Attribute but different Types |
| 1 | Super Starslayer TY-PHON - Sky Crisis | Xyz | DARK / Fiend | Rank 12 | 2900 / 2900 | 2 Level 12 monsters |
| 1 | S:P Little Knight | Link | DARK / Warrior | Link-2 | 1600 / — | 2 Effect Monsters |
| 2 | Angelechy Destrier | Synchro | LIGHT / Fairy | Lv 7 | 2500 / 2000 | 1 Tuner + 1+ non-Tuners |
| 2 | Angelechy Enlisted | Synchro Tuner | LIGHT / Fairy | Lv 2 | 1500 / 1500 | 1 Tuner + 1 non-Tuner |
| 1 | Angelechy Bastion | Synchro | LIGHT / Fairy | Lv 8 | 3000 / 2500 | 1 Tuner + 1+ non-Tuners |
| 1 | Angelechy Seneschal | Synchro | DARK / Fairy | Lv 10 | 3000 / 0 | 1 Tuner + 1+ non-Tuners |
| 1 | Radiant Typhoon Varuroon, the Marine Eidolon | Link | WIND / Aqua | Link-2 | 0 / — | 2 "Radiant Typhoon" monsters |

---

## 5. Engine map

**Radiant Typhoon monsters** — Radiant Typhoon Eldam ×3, Radiant Typhoon Swen ×3, Radiant Typhoon Meghala ×1, Radiant Typhoon Fonix, the Great Flame ×2, Radiant Typhoon Varuroon, the Vibrant Vortex ×2
: WIND bodies that Summon off Quick-Plays / MST.

**Quick-Play engine** — Mystical Space Typhoon ×3, Radiant Typhoon Chant ×1, Radiant Typhoon Vision ×3, Radiant Typhoon Manifestation ×1
: MST and the three RT Quick-Plays.

**Angelechy** — Angelechy Problem ×3, Angelechy Opposition ×3, Terraforming ×1, Angelechy Destrier ×2, Angelechy Enlisted ×2, Angelechy Bastion ×1, Angelechy Seneschal ×1
: Synchro placement engine.

**Albaz / Fusion** — Fallen of Albaz ×2, Super Polymerization ×2, The Fallen & The Virtuous ×2, Titaniklad the Ash Dragon ×1, Mirrorjade the Iceblade Dragon ×1, Garura, Wings of Resonant Life ×2, Starving Venom Fusion Dragon ×1, Mudragon of the Swamp ×1
: Steal-fuse removal.

**Generic Extra Deck** — Super Starslayer TY-PHON - Sky Crisis ×1, S:P Little Knight ×1, Radiant Typhoon Varuroon, the Marine Eidolon ×1
: Link/Xyz toolbox.

**Going-second breakers** — Evenly Matched ×3, Lava Golem ×1, Nibiru, the Primal Being ×2
: Board breakers for protected boards.

**Generic Main Deck staples** — Ash Blossom & Joyous Spring ×2

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text._

### 6.1 Radiant Typhoon monsters

#### Radiant Typhoon Eldam — ×3

- Password **54143349** · Effect · WIND · Beast · Level 3 · ATK 1300 / DEF 800 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If you have "Mystical Space Typhoon" in your GY, or your opponent controls no Spells/Traps, you can Special Summon this card (from your hand). You can only Special Summon "Radiant Typhoon Eldam" once per turn this way. If this card is Normal or Special Summoned: You can add 1 "Radiant Typhoon" monster (except "Radiant Typhoon Eldam") or 1 "Mystical Space Typhoon" from your Deck to your hand. You can only use this effect of "Radiant Typhoon Eldam" once per turn.

**Notes:**
- Hand self-Summon if MST is in your GY **or** the opponent controls no Spells/Traps (so it is live on turn 1 going first). On Summon: add a Radiant Typhoon monster (except itself) or MST.

#### Radiant Typhoon Swen — ×3

- Password **80538047** · Effect · WIND · Beast-Warrior · Level 3 · ATK 1600 / DEF 400 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If you have "Mystical Space Typhoon" in your GY, or your opponent controls no Spells/Traps, you can Special Summon this card (from your hand). You can only Special Summon "Radiant Typhoon Swen" once per turn this way. If this card is Normal or Special Summoned: You can add 1 "Radiant Typhoon" Spell/Trap or 1 "Mystical Space Typhoon" from your Deck to your hand. You can only use this effect of "Radiant Typhoon Swen" once per turn.

**Notes:**
- Same Summon condition as Eldam. On Summon: add a Radiant Typhoon Spell/Trap (Chant, Vision, Manifestation) or MST.

#### Radiant Typhoon Meghala — ×1

- Password **27755794** · Effect · WIND · Fairy · Level 3 · ATK 500 / DEF 1500 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If you have "Mystical Space Typhoon" in your GY, or your opponent controls no Spells/Traps, you can Special Summon this card (from your hand). You can only Special Summon "Radiant Typhoon Meghala" once per turn this way. If a "Radiant Typhoon" Quick-Play Spell Card or "Mystical Space Typhoon" is activated (except during the Damage Step): You can Special Summon 1 "Radiant Typhoon" monster from your Deck with a different name than the monsters you control, also you cannot Special Summon for the rest of this turn, except WIND monsters. You can only use this effect of "Radiant Typhoon Meghala" once per turn.

**Notes:**
- When a Radiant Typhoon Quick-Play or MST is activated: Summon a differently-named Radiant Typhoon monster from the **Deck** (Fonix, Varuroon, Eldam, Swen) — then **WIND-only** Special Summons for the rest of the turn.

#### Radiant Typhoon Fonix, the Great Flame — ×2

- Password **85315450** · Effect · WIND · Pyro · Level 9 · ATK 3000 / DEF 0 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If a Quick-Play Spell Card is activated (except during the Damage Step): You can Special Summon this card from your hand. If a Quick-Play Spell Card is activated (except during the Damage Step): You can target up to 2 cards your opponent controls; shuffle them into the Deck. If "Mystical Space Typhoon" is activated while this card is in your GY: You can Special Summon this card. You can only use each effect of "Radiant Typhoon Fonix, the Great Flame" once per turn.

**Notes:**
- WIND Pyro Level 9, 3000/0. Hand Summon on any Quick-Play activation; on any Quick-Play activation shuffle up to 2 opponent cards into the Deck; GY revival when MST is activated.

#### Radiant Typhoon Varuroon, the Vibrant Vortex — ×2

- Password **53927851** · Effect · WIND · Aqua · Level 9 · ATK 0 / DEF 3000 · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If a Quick-Play Spell Card is activated (except during the Damage Step): You can Special Summon this card from your hand. When your opponent activates a monster effect and you have "Mystical Space Typhoon" in your GY (Quick Effect): You can negate that effect, then if you have 2 or more "Mystical Space Typhoon" in your GY, you can destroy that monster. If "Mystical Space Typhoon" is activated while this card is in your GY: You can Special Summon this card. You can only use each effect of "Radiant Typhoon Varuroon, the Vibrant Vortex" once per turn.

**Notes:**
- WIND Aqua Level 9, 0/3000. Quick Effect negate of an opponent's monster effect with MST in GY (destroy too with 2+ MST in GY). Not "Varuroon, the Marine Eidolon" (the Link Monster, in the Extra Deck since v7.0).

### 6.2 Quick-Play engine

#### Mystical Space Typhoon — ×3

- Password **5318639** · **Quick-Play Spell** · TCG release 2002-09-16 · TCG F&L: **Unlimited**

> Target 1 Spell/Trap on the field; destroy that target.

**Notes:**
- Quick-Play. Target your own Set/face-up Radiant Typhoon Quick-Play to destroy it — it Sets itself again (once per turn per card) and the MST activation triggers Fonix/Varuroon in the GY and Meghala.

**Standing notes (all decks):**
- Quick-Play: destroy 1 Spell/Trap on the field (either side, including your own).

#### Radiant Typhoon Chant — ×1

- Password **67115133** · **Quick-Play Spell** · TCG release 2025-09-25 · TCG F&L: **Limited** (OCG: Unlimited — do not import)
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If this card is destroyed by the effect of "Mystical Space Typhoon": You can Set this card. Activate 1 of these effects (but you can only use each of these effects of "Radiant Typhoon Chant" once per turn);
> ● Add 1 Level 4 or lower "Radiant Typhoon" monster from your Deck to your hand.
> ● Add 1 "Mystical Space Typhoon" from your Deck or GY to your hand.

**Notes:**
- Quick-Play, TCG **Limited**. Adds a Level 4 or lower Radiant Typhoon monster (Eldam, Swen, Meghala) or MST from Deck/GY. Sets itself if destroyed by MST.

#### Radiant Typhoon Vision — ×3

- Password **20508881** · **Quick-Play Spell** · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If this card is destroyed by the effect of "Mystical Space Typhoon": You can Set this card. Activate 1 of these effects (but you can only use each of these effects of "Radiant Typhoon Vision" once per turn);
> ● Draw 2 cards, then if you have a "Radiant Typhoon" card or a Quick-Play Spell in your hand, discard 1 of them, or your entire hand if you don't.
> ● Add 1 "Mystical Space Typhoon" from your Deck or GY to your hand.

**Notes:**
- **Quick-Play** (not Continuous). Draw 2 then discard 1 Radiant Typhoon card or Quick-Play (or your whole hand), or add MST from Deck/GY. Sets itself if destroyed by MST. Its activation triggers Fonix/Varuroon from hand and Meghala.

#### Radiant Typhoon Manifestation — ×1

- Password **94103142** · **Quick-Play Spell** · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If this card is destroyed by the effect of "Mystical Space Typhoon": You can Set this card. Activate 1 of these effects (but you can only use each of these effects of "Radiant Typhoon Manifestation" once per turn);
> ● Send 1 "Radiant Typhoon" monster from your Deck to the GY.
> ● Add 1 "Mystical Space Typhoon" from your Deck or GY to your hand.

**Notes:**
- Quick-Play: send a Radiant Typhoon monster from Deck to GY (Fonix/Varuroon then revive on the next MST) or add MST.

### 6.3 Angelechy

#### Angelechy Problem — ×3

- Password **17782288** · **Field Spell** · TCG release 2026-07-02 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-07-02) — high fabrication risk, re-verify each session

> Once per turn: You can discard 1 Spell/Trap; Special Summon 1 Level 2 "Angelechy" monster from your Extra Deck, and if you do, place 1 "Angelechy" monster from your Extra Deck to your Spell & Trap Zone as a face-up Continuous Spell. If a face-up "Angelechy" Monster Card(s) you control is destroyed by battle or card effect: You can return 1 "Angelechy" Monster Card you own from your Spell & Trap Zone to the Extra Deck, then you can Special Summon it.

**Notes:**
- Discard a Spell/Trap (spare MST / Vision) → Enlisted from the Extra Deck + place Destrier (search an Angelechy Spell), Bastion (Shatranga — dead), or Seneschal as a Continuous Spell.

#### Angelechy Opposition — ×3

- Password **86457955** · **Normal Spell** · TCG release 2026-10-08 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-10-08) — high fabrication risk, re-verify each session

> Choose 2 "Angelechy" monsters in your Extra Deck, with different names than the cards in your Spell & Trap Zone, Special Summon 1 of them in your opponent's Main Monster Zone, and place the other in your Spell & Trap Zone as a face-up Continuous Spell. You can banish this card from your GY; shuffle up to 5 "Angelechy" cards into the Deck from your GY and/or banishment, except "Angelechy Opposition". You cannot Special Summon from the Extra Deck the turn you activate this card, except LIGHT or DARK Synchro Monsters. You can only activate 1 "Angelechy Opposition" per turn.

**Notes:**
- LIGHT/DARK Synchro-only Extra Deck lock for the turn — Fusions, TY-PHON, S:P and Marine Eidolon first.

#### Terraforming — ×1

- Password **73628505** · **Normal Spell** · TCG release 2003-07-18 · TCG F&L: **Limited**

> Add 1 Field Spell from your Deck to your hand.

**Standing notes (all decks):**
- Adds any Field Spell from Deck. TCG: **Limited**.

#### Angelechy Destrier — ×2

- Password **55393975** · Synchro · LIGHT · Fairy · Level 7 · ATK 2500 / DEF 2000 · TCG release 2026-07-02 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-07-02) — high fabrication risk, re-verify each session

> 1 Tuner + 1+ non-Tuners
> You can target 1 monster in another column; banish it. If this card is placed in the Spell & Trap Zone as a Continuous Spell: You can add 1 "Angelechy" Spell from your Deck to your hand. You can only use each of the preceding effects of "Angelechy Destrier" once per turn. While this card is treated as a Continuous Spell, each time your opponent activates a card or effect, inflict 500 damage to your opponent when it resolves.

#### Angelechy Enlisted — ×2

- Password **81797573** · Synchro Tuner · LIGHT · Fairy · Level 2 · ATK 1500 / DEF 1500 · TCG release 2026-07-02 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-07-02) — high fabrication risk, re-verify each session

> 1 Tuner + 1 non-Tuner
> You can target 1 opponent's monster in this card's adjacent column; banish it, then change control of this card by moving it to one of your opponent's Main Monster Zones in this card's adjacent columns. If the control of this face-up card changes: Return this card to the Extra Deck, then the owner of this card Special Summons 1 "Angelechy" monster from their Extra Deck. You can only use each effect of "Angelechy Enlisted" once per turn.

#### Angelechy Bastion — ×1

- Password **28904860** · Synchro · LIGHT · Fairy · Level 8 · ATK 3000 / DEF 2500 · TCG release 2026-07-02 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-07-02) — high fabrication risk, re-verify each session

> 1 Tuner + 1+ non-Tuners
> You can target 1 other card in this card's column; banish it. If this card is placed in the Spell & Trap Zone as a Continuous Spell: You can place 1 "Angelechy Shatranga" from your Extra Deck in your Spell & Trap Zone as a face-up Continuous Spell. You can only use each of the preceding effects of "Angelechy Bastion" once per turn. While this card is treated as a Continuous Spell, other "Angelechy" cards on the field cannot be destroyed by your opponent's card effects.

**Notes:**
- Its Shatranga placement is dead (Shatranga not run). While a Continuous Spell: your other Angelechy cards can't be destroyed by opponent's effects.

#### Angelechy Seneschal — ×1

- Password **86673403** · Synchro · DARK · Fairy · Level 10 · ATK 3000 / DEF 0 · TCG release 2026-10-08 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-10-08) — high fabrication risk, re-verify each session

> 1 Tuner + 1+ non-Tuners
> If this card is Special Summoned: Activate this effect; each player can Special Summon 1 Fairy Synchro Monster from their Extra Deck (but negate its effects), also this card, and monsters Special Summoned by this effect, cannot be used as material for an Xyz or Link Summon, and return them to the Extra Deck when they leave the field. If an "Angelechy" monster targets this card for an attack: Negate that attack, and if you do, give control of this card to your opponent. You can only use each effect of "Angelechy Seneschal" once per turn.

**Notes:**
- DARK Fairy Level 10. On Special Summon each player may Summon a Fairy Synchro from their Extra Deck (negated; can't be Xyz/Link material; return to Extra Deck when they leave).

### 6.4 Albaz / Fusion

#### Fallen of Albaz — ×2

- Password **68468459** · Effect · DARK · Dragon · Level 4 · ATK 1800 / DEF 0 · TCG release 2020-08-06 · TCG F&L: **Unlimited**

> If this card is Normal or Special Summoned (except during the Damage Step): You can discard 1 card; Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters on either field as Fusion Material, including this card, but you cannot use other monsters you control as Fusion Material. You can only use this effect of "Fallen of Albaz" once per turn.

**Notes:**
- Only Main Deck target for Titaniklad's / The Fallen & The Virtuous's recursion. Its own Fusion uses only opponent's monsters besides itself.
- v9.0: two copies, so Titaniklad's End Phase search still finds one after the first is drawn.

#### Super Polymerization — ×2

- Password **48130397** · **Quick-Play Spell** · TCG release 2008-01-26 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)

> Discard 1 card; Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from either field as Fusion Material. Neither player can activate cards or effects in response to this card's activation.

**Standing notes (all decks):**
- **Quick-Play Spell with a 1-card discard cost** (password 48130397). Uses monsters on **either** field; neither player can respond to its activation. Not a Normal Spell, not cost-free (both are recorded fabrications in this project).
- Fusion Monsters whose text says they *must be Special Summoned by sending/banishing* the listed cards (contact procedure, "You do not use Polymerization") are **not** legal targets — check §10's automated legality table.
- TCG: Unlimited (OCG Semi-Limited — do not import).

#### The Fallen & The Virtuous — ×2

- Password **30271097** · **Quick-Play Spell** · TCG release 2025-10-23 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)
- ⚠ recent print (TCG 2025-10-23) — high fabrication risk, re-verify each session

> (This card is always treated as a "Branded" and "Dogmatika" card.)
> Activate 1 of these effects;
> ● Send 1 monster that mentions "Fallen of Albaz" from your Extra Deck to the GY, then target 1 face-up card on the field; destroy it.
> ● If you have an "Ecclesia" monster in your field or GY: Target 1 monster in either GY; Special Summon it to your field.
> You can only activate 1 "The Fallen & The Virtuous" per turn.

**Notes:**
- Quick-Play: send Titaniklad or Mirrorjade from the Extra Deck → destroy a face-up card. A sent Titaniklad arms its End Phase search (Albaz from Deck). Ecclesia mode dead.

#### Titaniklad the Ash Dragon — ×1

- Password **41373230** · Fusion · DARK · Dragon · Level 8 · ATK 2500 / DEF 2500 · TCG release 2020-08-06 · TCG F&L: **Unlimited**

> "Fallen of Albaz" + 1 monster with 2500 or more ATK
> Gains ATK equal to the combined original Levels of the monsters used for its Fusion Summon x 100. After this card is Fusion Summoned, for the rest of this turn, it is unaffected by the activated effects of any other monsters Special Summoned from the Extra Deck. During the End Phase, if this card is in the GY because it was sent there this turn: You can add to your hand, or Special Summon, 1 "Fallen of Albaz" or "Dogmatika" monster from your Deck. You can only use this effect of "Titaniklad the Ash Dragon" once per turn.

**Notes:**
- Albaz + a 2500+ ATK monster: Fonix (3000) via Super Polymerization, or the opponent's monster via Albaz. DEF **2500**.

**Standing notes (all decks):**
- DARK / Dragon / Fusion / Level 8 / 2500 / **2500**. "Fallen of Albaz" + 1 monster with 2500+ ATK. Gains (combined original Levels of materials × 100). End Phase, if sent to GY this turn: add or Special Summon "Fallen of Albaz" or a "Dogmatika" monster from the Deck.

#### Mirrorjade the Iceblade Dragon — ×1

- Password **44146295** · Fusion · DARK · Wyrm · Level 8 · ATK 3000 / DEF 2500 · TCG release 2022-04-14 · TCG F&L: **Unlimited**

> "Fallen of Albaz" + 1 Fusion, Synchro, Xyz, or Link Monster
> You can only control 1 "Mirrorjade the Iceblade Dragon". Once per turn (Quick Effect): You can send 1 Fusion Monster from your Extra Deck to the GY that mentions "Fallen of Albaz" as material; banish 1 monster on the field, also this card cannot use this effect next turn. If this Fusion Summoned card in its owner's control leaves the field because of an opponent's card: You can destroy all monsters your opponent controls during the End Phase of this turn.

**Notes:**
- **Level 8** DARK Wyrm. Albaz + an opponent's Extra Deck monster, or Albaz + your Angelechy Synchro / Marine Eidolon / S:P via Super Polymerization.

**Standing notes (all decks):**
- DARK / **Wyrm** / Fusion / **Level 8** / 3000 / 2500 (not Dragon; not Level 10). "Fallen of Albaz" + 1 Fusion/Synchro/Xyz/Link Monster. You can control only 1. Quick Effect cost: send a Fusion Monster that mentions "Fallen of Albaz" as material from Extra Deck to GY; banish 1 monster on the field; can't use it next turn. If it leaves by the opponent's card: destroy all opponent's monsters that End Phase.

#### Garura, Wings of Resonant Life — ×2

- Password **11765832** · Fusion · DARK · Winged Beast · Level 6 · ATK 1500 / DEF 2400 · TCG release 2022-08-04 · TCG F&L: **Unlimited**

> 2 monsters with the same Type and Attribute, but different names
> Any battle damage your opponent takes from battles involving this card is doubled. If this card is sent to the GY: You can draw 1 card. You can only use this effect of "Garura, Wings of Resonant Life" once per turn.

**Notes:**
- **Fusion** (not Xyz). In-deck pairs: two different Angelechy LIGHT Fairy Synchros (e.g. Destrier + Enlisted) via Super Polymerization.

**Standing notes (all decks):**
- **Fusion** (not Synchro). DARK / Winged Beast / Level 6 / 1500 / 2400. Materials: 2 monsters with the **same Type AND same Attribute** but different names.
- Only two effects: battle damage the opponent takes from battles involving it is doubled; if sent to the GY, draw 1 (once per turn). No battle-protection or recursion clause exists (common fabrication).

#### Starving Venom Fusion Dragon — ×1

- Password **41209827** · Fusion · DARK · Dragon · Level 8 · ATK 2800 / DEF 2000 · TCG release 2016-11-03 · TCG F&L: **Unlimited**

> 2 DARK monsters on the field, except Tokens
> If this card is Fusion Summoned: You can make this card gain ATK equal to 1 opponent's Special Summoned monster, until the end of this turn. Once per turn: You can target 1 Level 5 or higher monster your opponent controls; until the End Phase, this card's name becomes that monster's original name, and replace this effect with that monster's original effects. If this Fusion Summoned card is destroyed: You can destroy all your opponent's Special Summoned monsters.

**Standing notes (all decks):**
- Password **41209827**. DARK / Dragon / Fusion / Level 8 / ATK 2800 / **DEF 2000**. Materials: **2 DARK monsters on the field, except Tokens** — so only field materials (Super Polymerization / Albaz-type effects), never hand.
- Name collisions: not "Starving Venom Fusion Dragon, Four Heavenly Dragons" (different 2026 card) and not "Supreme King Dragon Starving Venom" (a different, Forbidden card). This card is unrestricted.
- On destruction it destroys **all** of the opponent's Special Summoned monsters (if it was Fusion Summoned).

#### Mudragon of the Swamp — ×1

- Password **54757758** · Fusion · WATER · Wyrm · Level 4 · ATK 1900 / DEF 1600 · TCG release 2018-08-30 · TCG F&L: **Unlimited**

> 2 monsters with the same Attribute but different Types
> Your opponent cannot target this card, or monsters on the field with the same Attribute as this card, with card effects. Once per turn (Quick Effect): You can declare 1 Attribute; this card becomes that Attribute until the end of this turn.

**Notes:**
- In-deck pair: Fonix (WIND Pyro) + Varuroon (WIND Aqua), or any two Radiant Typhoon WIND monsters of different Types (Eldam Beast, Swen Beast-Warrior, Meghala Fairy).

**Standing notes (all decks):**
- WATER / **Wyrm** / Fusion / Level 4 / 1900 / 1600 (not Sea Serpent, not 500/2000). Materials: same Attribute, **different Types**. Opponent can't target it or monsters with its Attribute; can change its own Attribute once per turn (Quick Effect).

### 6.5 Generic Extra Deck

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

#### Radiant Typhoon Varuroon, the Marine Eidolon — ×1

- Password **39341885** · Link · WIND · Aqua · Link-2 · ATK 0 · Arrows: Bottom-Left, Bottom-Right · TCG release 2026-02-05 · TCG F&L: **Unlimited**

> 2 "Radiant Typhoon" monsters
> If this card is Link Summoned: You can add 1 "Mystical Space Typhoon" from your Deck or GY to your hand. You can target 2 face-up monsters on the field, including 1 "Radiant Typhoon" monster you control; place them face-up in their owners' Spell & Trap Zones as Continuous Spells. If a Quick-Play Spell Card is activated (except during the Damage Step): You can place 1 "Radiant Typhoon" Continuous Trap from your Deck or GY, face-up on your field. You can only use each effect of "Radiant Typhoon Varuroon, the Marine Eidolon" once per turn.

**Notes:**
- New in v7.0 (replaces Scareclaw Tri-Heart). WIND Aqua Link-2, ATK 0, Arrows Bottom-Left and Bottom-Right. Materials: 2 "Radiant Typhoon" monsters (Eldam, Swen, Meghala, Fonix, Varuroon the Vibrant Vortex).
- Link Summoned: add Mystical Space Typhoon from the Deck or GY.
- Ignition: target 2 face-up monsters on the field, including 1 "Radiant Typhoon" monster you control; both go to their owners' Spell & Trap Zones as Continuous Spells — non-destruction removal of an opponent's monster at the cost of one of yours.
- Its third effect places a "Radiant Typhoon" Continuous Trap — none is run, so that clause is **dead text**.
- It is WIND, so it stays legal under Meghala's WIND-only lock; it is not a Synchro, so Angelechy Opposition's lock blocks it.
- Different card from the Main Deck "Radiant Typhoon Varuroon, the Vibrant Vortex" (Level 9).

### 6.6 Generic Main Deck staples

#### Nibiru, the Primal Being — ×2

- Password **27204311** · Effect · LIGHT · Rock · Level 11 · ATK 3000 / DEF 600 · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> During the Main Phase, if your opponent Normal or Special Summoned 5 or more monsters this turn (Quick Effect): You can Tribute as many face-up monsters on the field as possible, and if you do, Special Summon this card from your hand, then Special Summon 1 "Primal Being Token" (Rock/LIGHT/Level 11/ATK ?/DEF ?) to your opponent's field. (this Token's ATK/DEF become the combined original ATK/DEF of the Tributed monsters). You can only use this effect of "Nibiru, the Primal Being" once per turn.

**Standing notes (all decks):**
- Needs the opponent to have Normal/Special Summoned 5+ monsters this turn, during the Main Phase. Tributes **as many face-up monsters on the field as possible — yours included**, then gives the opponent a Primal Being Token. LIGHT / Rock / Level 11 / 3000 / 600.

#### Ash Blossom & Joyous Spring — ×2

- Password **14558127** · Tuner · FIRE · Zombie · Level 3 · ATK 0 / DEF 1800 · TCG release 2017-05-04 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)

> When a card or effect is activated that includes any of these effects (Quick Effect): You can discard this card; negate that effect.
> ● Add a card from the Deck to the hand.
> ● Special Summon from the Deck.
> ● Send a card from the Deck to the GY.
> You can only use this effect of "Ash Blossom & Joyous Spring" once per turn.

**Standing notes (all decks):**
- Negates the *effect* (not the activation) of a card/effect that adds from Deck to hand, Special Summons from Deck, or sends from Deck to GY. Once per turn.
- TCG: Unlimited. The Semi-Limited status in the data is OCG-only — do not import it.

#### Lava Golem — ×1

- Password **102380** · Effect · FIRE · Fiend · Level 8 · ATK 3000 / DEF 2500 · TCG release 2003-07-18 · TCG F&L: **Unlimited**

> Cannot be Normal Summoned/Set. Must first be Special Summoned (from your hand) to your opponent's field by Tributing 2 monsters they control. You cannot Normal Summon/Set the turn you Special Summon this card. Once per turn, during your Standby Phase: Take 1000 damage.

**Notes:**
- New in v9.0. Going second: Tribute 2 of their monsters (no targeting, no destruction) and give them a 3000 ATK Lava Golem.
- The damage line belongs to whoever **controls** it: on their field it is **their** Standby Phase and **they** take 1000.
- **No Normal Summon or Set for you that turn** — plan a line that only Special Summons (Eldam/Swen/Meghala from the hand, Fonix off a Quick-Play).
- It is FIRE: Meghala's WIND-only lock blocks it, so Summon it before Meghala's effect.
- You still own it. Fonix's shuffle sends it to **your** Deck; Marine Eidolon's placement puts it in **your** Spell & Trap Zone.

#### Evenly Matched — ×3

- Password **15693423** · **Normal Trap** · TCG release 2017-10-19 · TCG F&L: **Unlimited**

> At the end of the Battle Phase, if your opponent controls more cards than you do: You can make your opponent banish cards from their field face-down so they control the same number of cards as you do. If you control no cards, you can activate this card from your hand.

**Notes:**
- New in v9.0. Going second: control no cards, enter the Battle Phase, activate it from the hand at the end of the Battle Phase — they banish face-down down to 0. Then run Line A in Main Phase 2 (§8, Line D).
- The opponent chooses what to banish; it is not targeting or destruction.
- It is a **Trap**: no trigger for Fonix, Varuroon or Meghala (they need a Quick-Play Spell or MST). Spare copies are good discards for Angelechy Problem and Fallen of Albaz.
- Set going first, it also works at the end of the opponent's Battle Phase.

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **MST loop:** MST your own Set Radiant Typhoon Quick-Play → it Sets again; the MST activation triggers Meghala, and Fonix/Varuroon in the GY; the Quick-Play activation triggers Fonix/Varuroon in hand.
- **Super Polymerization is a Quick-Play** — it triggers Fonix/Varuroon from hand and Fonix's shuffle as well.
- **Meghala's WIND lock** shuts off the Angelechy/Fusion side and TY-PHON / S:P — use Meghala last or on a turn without those plays. Marine Eidolon (WIND) is still legal under it.
- **Opposition's lock** is incompatible with Super Polymerization, TY-PHON, S:P and Marine Eidolon the same turn.
- **Albaz recursion:** The Fallen & The Virtuous or Mirrorjade sends Titaniklad → End Phase add/Summon Albaz from Deck (only while Albaz is still in the Deck — two copies since v9.0).
- **Lava Golem costs your Normal Summon** for the turn and is blocked by Meghala's WIND lock (FIRE). Summon it first, then play only Special Summons.
- **Evenly Matched from the hand** needs you to control **no** cards when it activates, so play nothing in Main Phase 1, end the Battle Phase, activate it, then combo in Main Phase 2.

---

## 8. Game plans & sample lines


_Updated 2026-10-27: every line rewritten step by step and checked against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested — practise them before relying on them._

### Line A — Eldam into Meghala and Fonix

**What this combo is about:** The Radiant Typhoon monsters Summon themselves while your opponent controls no Spells/Traps, so they are free going first. Eldam finds Meghala. Meghala Summons a Radiant Typhoon from your Deck whenever a Radiant Typhoon Quick-Play or Mystical Space Typhoon is activated. Vision brings out Fonix that way and finds Mystical Space Typhoon. On your opponent's turn MST triggers Fonix, which shuffles 2 of their cards into the Deck.

**Starting hand:** Radiant Typhoon Eldam, Radiant Typhoon Vision · **Normal Summon:** not needed

1. Your opponent controls no Spells/Traps: Special Summon Eldam from your hand.
2. Eldam was Special Summoned: add Radiant Typhoon Meghala.
3. Special Summon Meghala from your hand the same way.
4. Activate Radiant Typhoon Vision (Quick-Play) to add Mystical Space Typhoon from your Deck.
5. A Radiant Typhoon Quick-Play was activated: Meghala Special Summons Fonix from your Deck. Only WIND monsters can be Special Summoned for the rest of the turn.
6. Set Mystical Space Typhoon. A Quick-Play can only be activated from the hand on your own turn, so Set it for their turn.
7. Opponent's turn: activate MST on their Spell/Trap. Fonix sees a Quick-Play and shuffles up to 2 of their cards into the Deck.

**End board:** Eldam + Meghala + Fonix (3000) with MST Set. On their turn, MST plus Fonix removes up to 3 of their cards.

**Key rules:**

- Each Fonix effect is once per turn, so it shuffles up to 2 cards once, not 2 per Quick-Play.
- Meghala's WIND-only lock blocks every Angelechy, Fusion and Link that turn. Do Line B first if you have both.
- When MST destroys Vision, Chant or Manifestation, they Set themselves again, and MST revives Fonix or Varuroon from the GY.

### Line B — Angelechy Problem

**What this combo is about:** This uses the same Angelechy engine as Blackwing Angelechy. Problem Summons Enlisted and places Destrier, Destrier finds Opposition, and Opposition gives your opponent an Enlisted while placing Bastion. This Extra Deck has no Angelechy Shatranga, so Bastion's placement effect does nothing here. It still protects your other Angelechy cards. Spare Mystical Space Typhoons make good discards.

**Starting hand:** Terraforming, Mystical Space Typhoon · **Normal Summon:** not needed

1. Terraforming: add Angelechy Problem. Activate it.
2. Problem: discard Mystical Space Typhoon to Special Summon Angelechy Enlisted and place Angelechy Destrier as a Continuous Spell.
3. Destrier was placed: add Angelechy Opposition.
4. Opposition: Special Summon your second Enlisted to your opponent's Main Monster Zone and place Angelechy Bastion in yours. Only LIGHT or DARK Synchros this turn.

**End board:** Your Enlisted, with Destrier + Bastion as Continuous Spells. Destrier deals 500 per opponent activation and Bastion protects your other Angelechy cards.

**Key rules:**

- Do this before Meghala's WIND lock.
- Opposition's lock blocks Super Polymerization, TY-PHON, S:P and Marine Eidolon for the turn.

### Line C — Going second with Fonix

**What this combo is about:** Every Quick-Play Spell triggers Fonix, yours or your opponent's. The Fallen & The Virtuous destroys a card and Summons Fonix from your hand. Mystical Space Typhoon then destroys a Spell/Trap and triggers Fonix's shuffle. Fallen of Albaz finishes by fusing with 1 of their monsters.

**Starting hand:** The Fallen & The Virtuous, Radiant Typhoon Fonix, the Great Flame, Mystical Space Typhoon, Fallen of Albaz, Evenly Matched · **Normal Summon:** Fallen of Albaz

1. The Fallen & The Virtuous: send Mirrorjade from your Extra Deck to the GY to destroy 1 face-up card. Fonix Summons itself from your hand (a Quick-Play was activated).
2. Mystical Space Typhoon: destroy 1 of their Spells/Traps. Fonix is on the field, so it shuffles up to 2 of their cards into the Deck.
3. Normal Summon Fallen of Albaz. Discard Evenly Matched (you control cards now, so it can't be activated from the hand) to fuse Albaz with 1 of their monsters: Titaniklad (2500+ ATK) or Starving Venom (DARK).
4. Battle with Fonix (3000) and your Fusion Monster.

**End board:** Up to 5 of their cards gone before you attack with Fonix plus a Fusion.

**Key rules:**

- Nobody can respond to Super Polymerization, and that includes Fonix's Quick-Play triggers. Use a different Quick-Play to bring out Fonix.
- Fonix's Summon and shuffle are each once per turn.

### Line D — Going second with Evenly Matched

**What this combo is about:** Evenly Matched can be activated from the hand while you control no cards. Do nothing in Main Phase 1, go to the Battle Phase, and at its end your opponent banishes face-down until they control as many cards as you: none. Their field is now empty, so Eldam and Swen Summon themselves from your hand (the opponent controls no Spells/Traps), and Line A runs in Main Phase 2.

**Starting hand:** Evenly Matched, Radiant Typhoon Eldam, Radiant Typhoon Vision · **Normal Summon:** not needed

1. Main Phase 1: play nothing that leaves a card on your field. Enter the Battle Phase.
2. At the end of the Battle Phase you control no cards: activate Evenly Matched from your hand. Your opponent banishes cards from their field face-down until they control 0.
3. Main Phase 2: your opponent controls no Spells/Traps, so Special Summon Eldam from your hand and continue with Line A (Meghala → Vision → Fonix from the Deck).

**End board:** Their field gone, with Eldam + Meghala + Fonix and MST to come.

**Key rules:**

- Nothing can attack this turn — you have no monsters in the Battle Phase. This is a reset, not an OTK.
- Activating anything that stays on your field in Main Phase 1 (a Field Spell, a Set card, a monster) turns off the hand activation.
- Evenly Matched is a Trap, so it does not trigger Fonix or Meghala.
- With Lava Golem instead: Tribute 2 of their monsters in Main Phase 1, but then you cannot Normal Summon this turn.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Lava Golem | You cannot Normal Summon/Set the turn you Special Summon this card. |
| Radiant Typhoon Meghala | If a "Radiant Typhoon" Quick-Play Spell Card or "Mystical Space Typhoon" is activated (except during the Damage Step): You can Special Summon 1 "Radiant Typhoon" monster from your Deck with a different name than the monsters you control, also you cannot Special Summon for the rest of this turn, except WIND monsters. |
| Angelechy Opposition | You cannot Special Summon from the Extra Deck the turn you activate this card, except LIGHT or DARK Synchro Monsters. |
| Super Starslayer TY-PHON - Sky Crisis | (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. |
| Super Starslayer TY-PHON - Sky Crisis | While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. |
| Angelechy Seneschal | 1 Tuner + 1+ non-Tuners If this card is Special Summoned: Activate this effect; each player can Special Summon 1 Fairy Synchro Monster from their Extra Deck (but negate its effects), also this card, and monsters Special Summoned by this effect, cannot be used as material for an Xyz or Link Summon, and return them to the Extra Deck when they leave the field. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 55 cards in this build. **String matching only** — §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "Mystical Space Typhoon" | Radiant Typhoon Fonix, the Great Flame, Radiant Typhoon Varuroon, the Vibrant Vortex, Radiant Typhoon Chant, Radiant Typhoon Vision, Radiant Typhoon Eldam, Radiant Typhoon Swen, Radiant Typhoon Meghala, Radiant Typhoon Manifestation, Radiant Typhoon Varuroon, the Marine Eidolon | live — exact card: Mystical Space Typhoon ×3 |
| "Radiant Typhoon" | Radiant Typhoon Chant, Radiant Typhoon Vision, Radiant Typhoon Eldam, Radiant Typhoon Swen, Radiant Typhoon Meghala, Radiant Typhoon Manifestation, Radiant Typhoon Varuroon, the Marine Eidolon | name-string match — 17 copies across 9 cards: Radiant Typhoon Fonix, the Great Flame, Radiant Typhoon Varuroon, the Vibrant Vortex, Radiant Typhoon Eldam, Radiant Typhoon Swen, Radiant Typhoon Meghala, Radiant Typhoon Chant, Radiant Typhoon Vision, Radiant Typhoon Manifestation … (+1 more) |
| "Fallen of Albaz" | The Fallen & The Virtuous, Titaniklad the Ash Dragon, Mirrorjade the Iceblade Dragon | live — exact card: Fallen of Albaz ×2 |
| "Ecclesia" | The Fallen & The Virtuous | **NOT IN THIS BUILD — possible dead text (verify)** |
| "Angelechy" | Angelechy Problem, Angelechy Opposition, Angelechy Destrier, Angelechy Enlisted, Angelechy Bastion, Angelechy Seneschal | name-string match — 12 copies across 6 cards: Angelechy Problem, Angelechy Opposition, Angelechy Destrier, Angelechy Enlisted, Angelechy Bastion, Angelechy Seneschal |
| "Dogmatika" | Titaniklad the Ash Dragon | live — exact card: The Fallen & The Virtuous ×2 |
| "Primal Being Token" | Nibiru, the Primal Being | Token created by the card itself — not a deck card |
| "Angelechy Shatranga" | Angelechy Bastion | **NOT IN THIS BUILD — possible dead text (verify)** |

### Fusion Monster summon-legality check (automated)

| Fusion Monster | Materials (verbatim) | Fusion-Summon legality |
|---|---|---|
| Titaniklad the Ash Dragon | "Fallen of Albaz" + 1 monster with 2500 or more ATK | ✅ Fusion Summon legal (no summon restriction) |
| Mirrorjade the Iceblade Dragon | "Fallen of Albaz" + 1 Fusion, Synchro, Xyz, or Link Monster | ✅ Fusion Summon legal (no summon restriction) |
| Garura, Wings of Resonant Life | 2 monsters with the same Type and Attribute, but different names | ✅ Fusion Summon legal (no summon restriction) |
| Starving Venom Fusion Dragon | 2 DARK monsters on the field, except Tokens | ✅ Fusion Summon legal (no summon restriction) |
| Mudragon of the Swamp | 2 monsters with the same Attribute but different Types | ✅ Fusion Summon legal (no summon restriction) |

---

## 11. Strengths

- Every Quick-Play doubles as a Summon trigger for Fonix/Varuroon.
- v8.0: Eldam ×3 and Swen ×3 give six searchers that Special Summon themselves from the hand (MST in your GY, or the opponent controls no Spells/Traps); Swen still finds the single Manifestation when you need it.
- Repeatable Quick-Play value through MST self-Set.
- Layered removal: Fonix shuffle, Varuroon negate, Marine Eidolon's Spell & Trap Zone placement, Albaz Fusions, Angelechy banishes.
- v9.0: eight board breakers (Evenly Matched ×3, Nibiru ×2, Super Polymerization ×2, Lava Golem) — 76.4% to see one in 6 cards. Evenly Matched resets the whole field going second (Line D).

## 12. Weaknesses

- Meghala and Opposition locks cut off half the Extra Deck.
- Dead text on The Fallen & The Virtuous, Bastion and Marine Eidolon's Trap placement.
- Only one Titaniklad/Mirrorjade → thin Albaz cost pool.
- v9.0: the new breakers are not Quick-Plays, so they no longer feed Fonix/Varuroon the way Forbidden Droplet did. Lava Golem costs your Normal Summon; Evenly Matched from the hand costs your Main Phase 1.

## 13. Matchup notes

- Backrow decks: MST ×3 + Fonix shuffles.
- Combo: Varuroon negate, Ash ×2, Nibiru ×2, Evenly Matched ×3 (going second), Lava Golem.

---

## 14. Common AI misconceptions — master list

1. Radiant Typhoon Vision is a Continuous Spell — FALSE: Quick-Play.
2. Fonix needs MST to Summon from hand — FALSE: any Quick-Play.
3. Garura is an Xyz Monster — FALSE: Fusion.
4. Mirrorjade is Level 10 — FALSE: Level 8.
5. Titaniklad is DEF 2000 — FALSE: DEF 2500.
6. Lava Golem burns you 1000 every turn — FALSE: its controller takes the damage during their own Standby Phase; on the opponent's field that is the opponent.
7. Evenly Matched triggers Fonix/Varuroon — FALSE: it is a Trap, not a Quick-Play Spell.
8. Forbidden Droplet or Droll & Lock Bird is in this build — FALSE: both cut in v9.0 (§17).

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Radiant Typhoon Fonix, the Great Flame | 2 | Unlimited | 3 | ✅ | Unlimited |
| Radiant Typhoon Varuroon, the Vibrant Vortex | 2 | Unlimited | 3 | ✅ | Unlimited |
| Radiant Typhoon Chant | 1 | **Limited** | 1 | ✅ | Unlimited |
| Radiant Typhoon Vision | 3 | Unlimited | 3 | ✅ | Unlimited |
| Mystical Space Typhoon | 3 | Unlimited | 3 | ✅ | Unlimited |
| The Fallen & The Virtuous | 2 | Unlimited | 3 | ✅ | Semi-Limited |
| Super Polymerization | 2 | Unlimited | 3 | ✅ | Semi-Limited |
| Nibiru, the Primal Being | 2 | Unlimited | 3 | ✅ | Unlimited |
| Angelechy Problem | 3 | Unlimited | 3 | ✅ | Unlimited |
| Ash Blossom & Joyous Spring | 2 | Unlimited | 3 | ✅ | Semi-Limited |
| Radiant Typhoon Eldam | 3 | Unlimited | 3 | ✅ | Unlimited |
| Radiant Typhoon Swen | 3 | Unlimited | 3 | ✅ | Unlimited |
| Radiant Typhoon Meghala | 1 | Unlimited | 3 | ✅ | Unlimited |
| Terraforming | 1 | **Limited** | 1 | ✅ | Limited |
| Radiant Typhoon Manifestation | 1 | Unlimited | 3 | ✅ | Unlimited |
| Fallen of Albaz | 2 | Unlimited | 3 | ✅ | Unlimited |
| Angelechy Opposition | 3 | Unlimited | 3 | ✅ | Unlimited |
| Evenly Matched | 3 | Unlimited | 3 | ✅ | Unlimited |
| Lava Golem | 1 | Unlimited | 3 | ✅ | Unlimited |
| Titaniklad the Ash Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mirrorjade the Iceblade Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Garura, Wings of Resonant Life | 2 | Unlimited | 3 | ✅ | Unlimited |
| Starving Venom Fusion Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mudragon of the Swamp | 1 | Unlimited | 3 | ✅ | Unlimited |
| Super Starslayer TY-PHON - Sky Crisis | 1 | Unlimited | 3 | ✅ | Unlimited |
| S:P Little Knight | 1 | Unlimited | 3 | ✅ | Limited |
| Angelechy Destrier | 2 | Unlimited | 3 | ✅ | Unlimited |
| Angelechy Enlisted | 2 | Unlimited | 3 | ✅ | Unlimited |
| Angelechy Bastion | 1 | Unlimited | 3 | ✅ | Unlimited |
| Angelechy Seneschal | 1 | Unlimited | 3 | ✅ | Unlimited |
| Radiant Typhoon Varuroon, the Marine Eidolon | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Radiant Typhoon Fonix, the Great Flame | 85315450 | Effect | WIND | Pyro | 9 | 3000 | 0 |
| Radiant Typhoon Varuroon, the Vibrant Vortex | 53927851 | Effect | WIND | Aqua | 9 | 0 | 3000 |
| Nibiru, the Primal Being | 27204311 | Effect | LIGHT | Rock | 11 | 3000 | 600 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner | FIRE | Zombie | 3 | 0 | 1800 |
| Radiant Typhoon Eldam | 54143349 | Effect | WIND | Beast | 3 | 1300 | 800 |
| Radiant Typhoon Swen | 80538047 | Effect | WIND | Beast-Warrior | 3 | 1600 | 400 |
| Radiant Typhoon Meghala | 27755794 | Effect | WIND | Fairy | 3 | 500 | 1500 |
| Fallen of Albaz | 68468459 | Effect | DARK | Dragon | 4 | 1800 | 0 |
| Lava Golem | 102380 | Effect | FIRE | Fiend | 8 | 3000 | 2500 |
| Titaniklad the Ash Dragon | 41373230 | Fusion | DARK | Dragon | 8 | 2500 | 2500 |
| Mirrorjade the Iceblade Dragon | 44146295 | Fusion | DARK | Wyrm | 8 | 3000 | 2500 |
| Garura, Wings of Resonant Life | 11765832 | Fusion | DARK | Winged Beast | 6 | 1500 | 2400 |
| Starving Venom Fusion Dragon | 41209827 | Fusion | DARK | Dragon | 8 | 2800 | 2000 |
| Mudragon of the Swamp | 54757758 | Fusion | WATER | Wyrm | 4 | 1900 | 1600 |
| Super Starslayer TY-PHON - Sky Crisis | 93039339 | Xyz | DARK | Fiend | Rank 12 | 2900 | 2900 |
| S:P Little Knight | 29301450 | Link | DARK | Warrior | Link-2 | 1600 | — |
| Angelechy Destrier | 55393975 | Synchro | LIGHT | Fairy | 7 | 2500 | 2000 |
| Angelechy Enlisted | 81797573 | Synchro Tuner | LIGHT | Fairy | 2 | 1500 | 1500 |
| Angelechy Bastion | 28904860 | Synchro | LIGHT | Fairy | 8 | 3000 | 2500 |
| Angelechy Seneschal | 86673403 | Synchro | DARK | Fairy | 10 | 3000 | 0 |
| Radiant Typhoon Varuroon, the Marine Eidolon | 39341885 | Link | WIND | Aqua | Link-2 | 0 | — |

| Spell / Trap | Password | Type |
|---|---|---|
| Radiant Typhoon Chant | 67115133 | Quick-Play Spell |
| Radiant Typhoon Vision | 20508881 | Quick-Play Spell |
| Mystical Space Typhoon | 5318639 | Quick-Play Spell |
| The Fallen & The Virtuous | 30271097 | Quick-Play Spell |
| Super Polymerization | 48130397 | Quick-Play Spell |
| Angelechy Problem | 17782288 | Field Spell |
| Terraforming | 73628505 | Normal Spell |
| Radiant Typhoon Manifestation | 94103142 | Quick-Play Spell |
| Angelechy Opposition | 86457955 | Normal Spell |
| Evenly Matched | 15693423 | Normal Trap |

---

## 17. NOT IN THIS BUILD registry

#### Forbidden Droplet — cut in v9.0 (was ×3, Main)
- Password **24299458** · Quick-Play Spell · TCG Unlimited. Replaced by Evenly Matched ×3 (owner choice, 2026-12-13). Its activation triggered Fonix/Varuroon; the replacements do not. Verified text is in the Lunalight guide history and other guides of this suite.

#### Droll & Lock Bird — cut in v9.0 (was ×1, Main)
- Password **94145021** · Effect · WIND · Spellcaster · Level 1 · 0/0 · TCG **Limited**. Replaced by Lava Golem.

#### Radiant Typhoon Ascendance — cut in v5.0 (registry carried from v5.0)
- Quick-Play Spell (v5.0 recorded password 25940932). Text **not re-pulled this session** — re-verify before reintroducing. v5.0 noted its GY-revival mode is capped at Level 6 or lower (Fonix/Varuroon excluded).

#### Albion the Branded Dragon — cut in v3.0
- Now **Forbidden** in TCG (verified 2026-10-26). Do not re-add.

#### Angelechy Strategy Score — cut in v3.0
- Still run in the Blackwing/Angelechy guide (verified text there).

#### Infinite Impermanence — cut in v2.0
- Verified text in any other guide of this suite. Note: v5.0's registry said "if you control no other cards" — the card says "If you control no cards".


#### Scareclaw Tri-Heart — cut in v7.0 (was ×1, Extra)
- Password **59120809** · Link · DARK · Beast-Warrior · Link-3 · ATK 3000 · Arrows: Bottom-Left, Bottom, Bottom-Right · TCG release 2022-05-19 · TCG F&L: **Unlimited**

> 3 Effect Monsters
> Must be Link Summoned. All face-up monsters on the field are changed to Defense Position. Unaffected by the activated effects of Defense Position monsters. Once per turn, if this card is in the Extra Monster Zone: You can target 1 Level 3 "Scareclaw" monster in your GY; Special Summon it, and if you do, add 1 "Scareclaw" monster from your Deck to your hand, also you cannot Special Summon monsters for the rest of this turn, except "Scareclaw" monsters.

---

## 18. AI error log (this deck lineage)

| Source | Error | Verified value |
|---|---|---|
| v5.0 guide (memory summary) | Garura listed as DARK/Winged Beast/**Xyz** | Fusion Monster (YGOPRODeck, 2026-10-26) |
| v5.0 guide (memory summary) | Titaniklad listed as DEF **2000** ("re-verified" in v3.0) | DEF **2500** |
| v5.0 guide (memory summary) | Mirrorjade listed as **Level 10** | **Level 8** |

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 9.0 | 2026-12-13 | Forbidden Droplet 3→0; Droll & Lock Bird 1→0; Ash Blossom 3→2; Super Polymerization 3→2; Evenly Matched 0→3; Lava Golem 0→1; Nibiru 1→2; Fallen of Albaz 1→2. Extra Deck unchanged. Line C's discard changed; Line D (Evenly Matched) added. |
| 8.0 | 2026-11-14 | Radiant Typhoon Swen 2→3; Radiant Typhoon Manifestation 2→1. Extra Deck unchanged. |
| 7.0 | 2026-11-11 | Main Deck unchanged. Extra: Scareclaw Tri-Heart cut, Radiant Typhoon Varuroon, the Marine Eidolon added. |
| 6.0 | 2026-10-26 | Extra Deck: Titaniklad 2→1, Scareclaw Tri-Heart re-added. Full YGOPRODeck re-pull; corrected Garura (Fusion), Titaniklad (DEF 2500), Mirrorjade (Level 8). |
| 5.0 | 2026-10-20 | Cut Radiant Typhoon Ascendance; Angelechy Opposition 2→3. |

---

**Version 9.0 · list of 2026-12-13 · Main 40 / Extra 15 verified · card data YGOPRODeck API 2026-10-26 (v7.0 addition 2026-11-11; v9.0 additions checked on Konami's database 2026-12-13) · use this document as ground truth for this build in all future AI analyses.**
