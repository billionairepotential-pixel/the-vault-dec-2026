# Runick / Radiant Typhoon floodgate — AI-Consumable Reference Guide (v6.0)

| Field | Value |
|---|---|
| Version | **6.0** |
| Decklist date | 2026-11-30 (owner-submitted list, v6.0 — **authoritative over any other source**) |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), raw JSON pulled 2026-10-26 for every card in this list; line-by-line SHA-256 check against the source confirmed no transcription drift. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). Cards added in v5.0 (Forbidden Droplet, Harpie's Feather Duster) were pulled from the same API on 2026-11-11 or carried verbatim from sibling guides of this suite (2026-10-26 pull). **v6.0:** the five new cards (Super Polymerization, Garura, Wings of Resonant Life, Mudragon of the Swamp, Starving Venom Fusion Dragon, Favorite HERO Flame Wingman) were pulled by password from the same API on 2026-11-30; their text matches the Vault site's card database. All other text is carried over unchanged. |
| Banlist data | `banlist_info` field from the same API pull (2026-10-26); consistent with the TCG F&L list effective 2026-10-19 for every card cross-checked against this project's notes. Re-check the live Konami list before events. v5.0: every added card was checked against Konami's Forbidden & Limited page (status updated 10/19/2026) on 2026-11-11; where that page and `banlist_info` disagree, Konami wins. v5.1: Pot of Desires ×3 re-checked 2026-11-30 (TCG Unlimited). **v6.0:** the five new cards have no TCG `banlist_info` entry in the 2026-11-30 pull (= TCG Unlimited); Super Polymerization is Semi-Limited in the **OCG only**. Confirm on Konami before events. |
| Lineage | Continues the Runick Radiant Typhoon lineage (last delivered: v5.1, list of 2026-11-30). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **v6.0 adds a Super Polymerization package** (Super Polymerization ×3 + Garura, Mudragon, Starving Venom and Favorite HERO Flame Wingman ×1 each). Super Polymerization is a **Quick-Play** Spell but **not** a "Runick" card: Runick Fountain neither lets you activate it from hand on the opponent's turn nor recycles it. **Set it** to use it on their turn.
2. **Runick Allure was cut in v6.0.** Nothing banishes an extra card per Quick-Play any more, and **Munin the Runick Wings' search has no legal target** (Allure was the only "Runick" Continuous Spell). Munin is now run for its negate and LP gain only.
3. **Mystical Space Typhoon was cut in v6.0.** Radiant Typhoon Vision's "add MST" mode has nothing to add, so **Vision is a draw-2 card only**. Its self-Set clause only matters if the **opponent's** MST destroys it.
4. **Radiant Typhoon Vision is a QUICK-PLAY Spell** (v4.0 called it Continuous). Super Polymerization is a Quick-Play too, so it can be Vision's discard.
5. **Inspector Boarder must be Normal Summoned before Super Polymerization** if you plan to play both in one turn: Boarder "cannot be Normal or Special Summoned if you control a monster", and Super Polymerization puts a Fusion Monster on your field.
6. **Dimensional Fissure banishes Fusion Materials** instead of sending them to the GY (permanent removal of their monsters), and it also **switches off Garura's draw** (Garura must be "sent to the GY").
7. **Your own Inspector Boarder restricts your Runick Fusions** — their on-Summon effects are monster effects. With no Fusion/Synchro/Xyz/Link/Ritual/Pendulum card on the field, neither player gets any activation; a Fusion on the field opens 1 slot per player.
8. **Every Runick Quick-Play skips your next Battle Phase** regardless of mode — so Garura's double damage and Wingman's battle effects rarely matter here.
9. **TCG banlist:** Terraforming **Limited**, Harpie's Feather Duster **Limited**; Runick Fountain **Unlimited** in TCG (Limited only in OCG); Pot of Desires **Unlimited**; Super Polymerization **Unlimited** in TCG (Semi-Limited only in OCG).

---

## 2. Lineage & changes

v6.0 applies the owner's 2026-11-30 Super Polymerization list. Runick Allure and both Mystical Space Typhoon make room for Super Polymerization ×3. In the Extra Deck, one each of Geri, Munin, TY-PHON and S:P Little Knight make room for the four generic Fusions.

**Programmatic diff vs the v5.1 list (2026-11-30):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Super Polymerization | 0 | 3 | NEW |
| Main | Runick Allure | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Mystical Space Typhoon | 2 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Garura, Wings of Resonant Life | 0 | 1 | NEW |
| Extra | Mudragon of the Swamp | 0 | 1 | NEW |
| Extra | Starving Venom Fusion Dragon | 0 | 1 | NEW |
| Extra | Favorite HERO Flame Wingman | 0 | 1 | NEW |
| Extra | Geri the Runick Fangs | 3 | 2 | ↓ |
| Extra | Munin the Runick Wings | 2 | 1 | ↓ |
| Extra | Super Starslayer TY-PHON - Sky Crisis | 3 | 2 | ↓ |
| Extra | S:P Little Knight | 2 | 1 | ↓ |

---

## 3. Deck overview

**Archetype:** Runick Quick-Play mill/control with Inspector Boarder and Dimensional Fissure floodgates, a going-second breaker package (Super Polymerization ×3, Forbidden Droplet ×2, Harpie's Feather Duster), and TY-PHON ×2.

**Engines:**
- **Runick Quick-Plays (19):** Tip ×3 (search), Freezing Curses ×3 (negate), Flashing Fire ×3 (destroy Special Summoned), Destruction ×3 (destroy Spell/Trap), Slumber ×3 (protect), Dispelling ×2, Golden Droplet, Smiting Storm — each also offers "Special Summon a Runick Fusion to the Extra Monster Zone".
- **Runick support:** Runick Fountain ×2 (activate Runick QPs from hand on the opponent's turn; recycle-draw), Multi-Universe, Terraforming.
- **Radiant Typhoon:** Vision ×3 (draw 2; the MST mode is dead in this build).
- **Super Polymerization package:** Super Polymerization ×3 → Garura, Mudragon, Starving Venom, Favorite HERO Flame Wingman.
- **Floodgates & draw:** Inspector Boarder ×3, Dimensional Fissure ×2, Pot of Desires ×3.
- **Breakers:** Harpie's Feather Duster, Forbidden Droplet ×2, Super Polymerization ×3.
- **Extra Deck:** Hugin ×3, Geri ×2, Munin, Freki, Sleipnir, Garura, Mudragon, Starving Venom, Flame Wingman, TY-PHON ×2, S:P Little Knight.

---

## 4. Decklist & count verification

**Main Deck: 40** = 3 Monsters + 37 Spells + 0 Traps ✅  
**Extra Deck: 15** = 12 Fusion + 2 Xyz + 1 Link ✅  
_Counts computed from the v6.0 list (2026-11-30)._

### Main Deck (40)

**Monsters (3)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 3 | Inspector Boarder | Effect | LIGHT / Machine | 4 | 2000 / 2000 |

**Spells (37)**

| Qty | Card | Type |
|---|---|---|
| 3 | Runick Freezing Curses | **Quick-Play Spell** |
| 2 | Runick Dispelling | **Quick-Play Spell** |
| 1 | Runick Golden Droplet | **Quick-Play Spell** |
| 1 | Runick Smiting Storm | **Quick-Play Spell** |
| 3 | Runick Tip | **Quick-Play Spell** |
| 3 | Runick Slumber | **Quick-Play Spell** |
| 3 | Runick Flashing Fire | **Quick-Play Spell** |
| 3 | Runick Destruction | **Quick-Play Spell** |
| 2 | Runick Fountain | **Field Spell** |
| 3 | Radiant Typhoon Vision | **Quick-Play Spell** |
| 2 | Dimensional Fissure | **Continuous Spell** |
| 1 | Multi-Universe | **Field Spell** |
| 1 | Terraforming | **Normal Spell** |
| 3 | Pot of Desires | **Normal Spell** |
| 2 | Forbidden Droplet | **Quick-Play Spell** |
| 1 | Harpie's Feather Duster | **Normal Spell** |
| 3 | Super Polymerization | **Quick-Play Spell** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 1 | Sleipnir the Runick Mane | Fusion | LIGHT / Beast | Lv 9 | 1500 / 1500 | 2 "Runick" monsters |
| 1 | Freki the Runick Fangs | Fusion | DARK / Beast | Lv 5 | 2000 / 0 | 2 "Runick" monsters |
| 2 | Geri the Runick Fangs | Fusion | DARK / Beast | Lv 4 | 0 / 1000 | 2 "Runick" monsters |
| 1 | Munin the Runick Wings | Fusion | LIGHT / Fairy | Lv 3 | 0 / 2000 | 2 "Runick" monsters |
| 3 | Hugin the Runick Wings | Fusion | LIGHT / Fairy | Lv 2 | 0 / 0 | 2 "Runick" monsters |
| 1 | Garura, Wings of Resonant Life | Fusion | DARK / Winged Beast | Lv 6 | 1500 / 2400 | 2 monsters with the same Type and Attribute, but different names |
| 1 | Mudragon of the Swamp | Fusion | WATER / Wyrm | Lv 4 | 1900 / 1600 | 2 monsters with the same Attribute but different Types |
| 1 | Starving Venom Fusion Dragon | Fusion | DARK / Dragon | Lv 8 | 2800 / 2000 | 2 DARK monsters on the field, except Tokens |
| 1 | Favorite HERO Flame Wingman | Fusion | WIND / Warrior | Lv 6 | 2100 / 1200 | 2 monsters with the same Type but different Attributes |
| 2 | Super Starslayer TY-PHON - Sky Crisis | Xyz | DARK / Fiend | Rank 12 | 2900 / 2900 | 2 Level 12 monsters |
| 1 | S:P Little Knight | Link | DARK / Warrior | Link-2 | 1600 / — | 2 Effect Monsters |

---

## 5. Engine map

**Runick Quick-Plays** — Runick Tip ×3, Runick Freezing Curses ×3, Runick Flashing Fire ×3, Runick Destruction ×3, Runick Slumber ×3, Runick Dispelling ×2, Runick Golden Droplet ×1, Runick Smiting Storm ×1
: Disruption + top-Deck banish, or a Runick Fusion.

**Runick support** — Runick Fountain ×2, Multi-Universe ×1, Terraforming ×1
: Fountain engine and protection.

**Runick Fusions** — Hugin the Runick Wings ×3, Geri the Runick Fangs ×2, Munin the Runick Wings ×1, Freki the Runick Fangs ×1, Sleipnir the Runick Mane ×1
: Summoned by Runick Quick-Plays.

**Radiant Typhoon** — Radiant Typhoon Vision ×3
: Draw 2 (MST mode dead — no MST in this build).

**Super Polymerization package** — Super Polymerization ×3, Garura, Wings of Resonant Life ×1, Mudragon of the Swamp ×1, Starving Venom Fusion Dragon ×1, Favorite HERO Flame Wingman ×1
: Unrespondable Quick-Play removal that fuses away up to 2 monsters.

**Floodgates & card flow** — Inspector Boarder ×3, Dimensional Fissure ×2, Pot of Desires ×3, Forbidden Droplet ×2, Harpie's Feather Duster ×1
: Locks, draw and going-second breakers.

**Generic Extra Deck** — Super Starslayer TY-PHON - Sky Crisis ×2, S:P Little Knight ×1
: TY-PHON and S:P.

### Engine roles

**Runick Quick-Play Spells** — 19 Quick-Play Spells. Each has two modes: its own effect plus a banish from the top of their Deck, **or** Special Summon a Runick Fusion from your Extra Deck. You can activate each name once per turn, and every one skips your next Battle Phase.

- **Runick Tip** ×3 — Add a Runick card from your Deck (not Tip). Banishes 1.
- **Runick Flashing Fire** ×3 — Destroy 1 Special Summoned monster. Banishes 2.
- **Runick Freezing Curses** ×3 — Negate 1 Effect Monster's effects this turn. Banishes 3.
- **Runick Destruction** ×3 — Destroy 1 of their Spells/Traps. Banishes 4.
- **Runick Slumber** ×3 — Your chosen monster survives the next destruction this turn (it can't attack). Banishes 3.
- **Runick Dispelling** ×2 — When they add a card from Deck to hand: discard 1 random card from their hand. Banishes 2.
- **Runick Golden Droplet** — They draw 1 card, then you banish 4.
- **Runick Smiting Storm** — Banishes 1 card for each card they control.

**Fountain & the Runick Fusions** — The Fusions need no Fusion Spell: the second mode of any Runick Quick-Play Summons one to the Extra Monster Zone. They have 0 to 2000 ATK and exist to fetch and protect your Spells.

- **Runick Fountain** ×2 — Field Spell. Lets you activate Runick Quick-Plays from hand on their turn. Once per turn: put up to 3 from your GY on the bottom of the Deck and draw that many.
- **Hugin the Runick Wings** — Summoned: discard 1 to add Runick Fountain. If another card of yours would be destroyed by an effect, banish Hugin instead.
- **Munin the Runick Wings** — Banish it to negate an effect that targets your Runick cards or Set cards. Gains 1000 LP each End Phase. (Its search has no target since Allure was cut.)
- **Geri the Runick Fangs** — Summoned: return Runick Fountain from your GY to your hand. Can't be destroyed by card effects.
- **Sleipnir the Runick Mane** — Quick Effect: banish itself and 1 of their monsters until the End Phase.

**Super Polymerization package** — **Super Polymerization** ×3: discard 1 card, then Fusion Summon using monsters from **either** field; neither player can respond. Pick the Fusion when it resolves:

- **Garura** — 2 monsters with the same Type **and** Attribute, different names. Draw 1 when it's sent to the GY (not under Dimensional Fissure).
- **Mudragon** — 2 monsters with the same Attribute, different Types. The opponent can't target it or your monsters of its Attribute; it can change its Attribute once per turn.
- **Starving Venom** — 2 DARK monsters (no Tokens). Copies the effects of a Level 5+ monster they control; if destroyed, destroys all their Special Summoned monsters.
- **Favorite HERO Flame Wingman** — 2 monsters with the same Type, different Attributes.

**Floodgates & draw power** — **Inspector Boarder** ×3 limits monster effects. **Dimensional Fissure** ×2 banishes every monster that would go to the GY. **Radiant Typhoon Vision** ×3 draws 2, then discards a Quick-Play Spell. Pot of Desires ×3 digs for Fountain.

**Board breakers & Extra Deck** — **Super Polymerization** ×3 removes up to 2 monsters with no response. **Harpie's Feather Duster** clears their Spells and Traps. **Forbidden Droplet** ×2 negates monsters. **TY-PHON** ×2 is an Xyz Monster made from just 1 monster after they Summon twice from the Extra Deck. **S:P Little Knight** banishes a card.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text._

### 6.1 Runick Quick-Plays

#### Runick Tip — ×3

- Password **31562086** · **Quick-Play Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects, but skip your next Battle Phase after activation;
> ● Add 1 "Runick" card from your Deck to your hand, except "Runick Tip", then banish the top card of your opponent's Deck.
> ● Special Summon 1 "Runick" monster from your Extra Deck to the Extra Monster Zone.
> You can only activate 1 "Runick Tip" per turn.

#### Runick Freezing Curses — ×3

- Password **30430448** · **Quick-Play Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects, but skip your next Battle Phase after activation;
> ● Target 1 Effect Monster your opponent controls; negate its effects (until the end of this turn), then banish the top 3 cards of your opponent's Deck.
> ● Special Summon 1 "Runick" monster from your Extra Deck to the Extra Monster Zone.
> You can only activate 1 "Runick Freezing Curses" per turn.

#### Runick Flashing Fire — ×3

- Password **68957034** · **Quick-Play Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects, but skip your next Battle Phase after activation;
> ● Target 1 Special Summoned monster your opponent controls; destroy it, then banish the top 2 cards of your opponent's Deck.
> ● Special Summon 1 "Runick" monster from your Extra Deck to the Extra Monster Zone.
> You can only activate 1 "Runick Flashing Fire" per turn.

#### Runick Destruction — ×3

- Password **94445733** · **Quick-Play Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects, but skip your next Battle Phase after activation;
> ● Target 1 Spell/Trap your opponent controls; destroy it, then banish the top 4 cards of your opponent's Deck.
> ● Special Summon 1 "Runick" monster from your Extra Deck to the Extra Monster Zone.
> You can only activate 1 "Runick Destruction" per turn.

**Notes:**
- Since v6.0 (MST cut) this and Harpie's Feather Duster are the deck's only Spell/Trap removal.

#### Runick Slumber — ×3

- Password **67835547** · **Quick-Play Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects, but skip your next Battle Phase after activation;
> ● Target 1 face-up monster on the field; the next time that monster would be destroyed by battle or card effect this turn, it is not destroyed, also it cannot attack this turn, then (after applying this effect) banish the top 3 cards of your opponent's Deck.
> ● Special Summon 1 "Runick" monster from your Extra Deck to the Extra Monster Zone.
> You can only activate 1 "Runick Slumber" per turn.

#### Runick Dispelling — ×2

- Password **66712905** · **Quick-Play Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects, but skip your next Battle Phase after activation;
> ● If your opponent adds a card(s) from their Deck to their hand, except during the Draw Phase, discard 1 random card from their hand, then banish the top 2 cards of their Deck.
> ● Special Summon 1 "Runick" monster from your Extra Deck to the Extra Monster Zone.
> You can only activate 1 "Runick Dispelling" per turn.

**Notes:**
- Second copy added in v5.1. Still only 1 activation per turn by name; the second copy raises the odds of holding it, not the number of uses per turn.

#### Runick Golden Droplet — ×1

- Password **20618850** · **Quick-Play Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects, but skip your next Battle Phase after activation;
> ● Your opponent draws 1 card, then you banish the top 4 cards of their Deck.
> ● Special Summon 1 "Runick" monster from your Extra Deck to the Extra Monster Zone.
> You can only activate 1 "Runick Golden Droplet" per turn.

#### Runick Smiting Storm — ×1

- Password **93229151** · **Quick-Play Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Activate 1 of these effects, but skip your next Battle Phase after activation;
> ● Banish cards from the top of your opponent's Deck, up to the number of cards they control.
> ● Special Summon 1 "Runick" monster from your Extra Deck to the Extra Monster Zone.
> You can only activate 1 "Runick Smiting Storm" per turn.

### 6.2 Runick support

#### Runick Fountain — ×2

- Password **92107604** · **Field Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> You can activate "Runick" Quick-Play Spell Cards from your hand during your opponent's turn. Once per turn, if you activate a "Runick" Quick-Play Spell Card: You can target up to 3 "Runick" Quick-Play Spells in your GY; place them on the bottom of your Deck in any order, then draw the same number of cards.

**Notes:**
- Field Spell, TCG **Unlimited** (OCG Limited). Lets you activate Runick Quick-Plays from hand on the opponent's turn; once per turn on a Runick QP activation, bottom up to 3 Runick QPs from GY and draw that many.
- Covers **"Runick"** Quick-Plays only — not Super Polymerization, Forbidden Droplet or Radiant Typhoon Vision. A Runick QP discarded to pay for Super Polymerization **is** a legal recycle target.

#### Multi-Universe — ×1

- Password **885016** · **Field Spell** · TCG release 2024-04-25 · TCG F&L: **Unlimited**

> Activate only if you do not control a face-up card in your Field Zone. You can target 1 Field Spell that is banished or in either GY; destroy this card, and if you do, place that targeted card face-up in your Field Zone. You can only use this effect of "Multi-Universe" once per turn. If a card(s) in the Field Zone would be destroyed by card effect, you can banish this card from your GY instead.

**Notes:**
- Field Spell; can only be activated with an empty Field Zone. Destroys itself to place a Field Spell from either GY or banishment (Runick Fountain) in your Field Zone; GY: banish itself to protect a Field Zone card from destruction.

#### Terraforming — ×1

- Password **73628505** · **Normal Spell** · TCG release 2003-07-18 · TCG F&L: **Limited**

> Add 1 Field Spell from your Deck to your hand.

**Notes:**
- TCG **Limited**. Runick Fountain or Multi-Universe.

**Standing notes (all decks):**
- Adds any Field Spell from Deck. TCG: **Limited**.

### 6.3 Runick Fusions

#### Hugin the Runick Wings — ×3

- Password **55990317** · Fusion · LIGHT · Fairy · Level 2 · ATK 0 / DEF 0 · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> 2 "Runick" monsters
> If this card is Special Summoned from the Extra Deck: You can discard 1 card; add 1 "Runick" Field Spell from your Deck to your hand. If another card(s) you control would be destroyed by card effect, you can banish this card you control instead. If this card on the field is destroyed by battle or card effect: Return this card to the Extra Deck.

**Notes:**
- Searches a Runick Field Spell (Fountain) on Special Summon from the Extra Deck (discard 1); destruction substitute; returns to the Extra Deck when destroyed.
- Used as Fusion Material for Super Polymerization it goes to the GY (or is banished under Dimensional Fissure) — it is not "destroyed", so it does **not** return to the Extra Deck.

#### Munin the Runick Wings — ×1

- Password **92385016** · Fusion · LIGHT · Fairy · Level 3 · ATK 0 / DEF 2000 · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> 2 "Runick" monsters
> If this card is Special Summoned from the Extra Deck: You can discard 1 card; add 1 "Runick" Continuous Spell from your Deck to your hand. When your opponent activates a card or effect that targets a "Runick" card(s) you control or a Set card(s) you control (Quick Effect): You can banish this card you control; negate the activation, and if you do, destroy that card. Once per turn, during the End Phase: Gain 1000 LP.

**Notes:**
- **v6.0: the search is dead.** Runick Allure was the only "Runick" Continuous Spell and it was cut. Don't activate it (it would only waste a Boarder slot and a discard).
- Negates opponent activations that target your Runick cards **or your Set cards** — that includes Set Runick Quick-Plays, Set Vision and **Set Super Polymerization**.
- Down to 1 copy in v6.0.

#### Geri the Runick Fangs — ×2

- Password **28373620** · Fusion · DARK · Beast · Level 4 · ATK 0 / DEF 1000 · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> 2 "Runick" monsters
> Cannot be destroyed by card effects. If this card is Special Summoned from the Extra Deck: You can target 1 non-Quick-Play "Runick" Spell in your GY; add it to your hand. When this card is destroyed by battle: You can target 1 card on the field; destroy it.

**Notes:**
- Since v6.0 the only non-Quick-Play "Runick" Spell in the deck is **Runick Fountain** (Allure cut).
- DARK Beast: Fusion Material for Starving Venom (with any DARK), Garura (with Freki) and Flame Wingman (with Sleipnir) — see §7.
- Down to 2 copies in v6.0.

#### Freki the Runick Fangs — ×1

- Password **47219274** · Fusion · DARK · Beast · Level 5 · ATK 2000 / DEF 0 · TCG release 2022-10-20 · TCG F&L: **Unlimited**

> 2 "Runick" monsters
> When an attack is declared involving this card in the Extra Monster Zone: You can banish the top 2 cards of your opponent's Deck. Neither player takes any battle damage from attacks involving this card. If this card on the field is destroyed by battle or card effect: You can target 1 "Runick" Quick-Play Spell in your GY; add it to your hand. You can only use this effect of "Freki the Runick Fangs" once per turn.

#### Sleipnir the Runick Mane — ×1

- Password **74659582** · Fusion · LIGHT · Beast · Level 9 · ATK 1500 / DEF 1500 · TCG release 2023-07-27 · TCG F&L: **Unlimited**

> 2 "Runick" monsters
> During your Main Phase or your opponent's Battle Phase (Quick Effect): You can target 1 face-up monster your opponent controls; banish both that monster and this card until the End Phase. If a card(s) is added from the Main Deck to your opponent's hand (except during the Damage Step): You can Special Summon 1 "Runick Token" (Fairy/LIGHT/Level 4/ATK 1500/DEF 1500) in Attack Position. You can only use each effect of "Sleipnir the Runick Mane" once per turn.

**Notes:**
- LIGHT Beast: with Geri/Freki (DARK Beast) it makes Flame Wingman. The Runick Token (LIGHT Fairy) can be Garura material with Hugin/Munin, but **not** Starving Venom material (Tokens excluded).

### 6.4 Radiant Typhoon

#### Radiant Typhoon Vision — ×3

- Password **20508881** · **Quick-Play Spell** · TCG release 2025-09-25 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-09-25) — high fabrication risk, re-verify each session

> If this card is destroyed by the effect of "Mystical Space Typhoon": You can Set this card. Activate 1 of these effects (but you can only use each of these effects of "Radiant Typhoon Vision" once per turn);
> ● Draw 2 cards, then if you have a "Radiant Typhoon" card or a Quick-Play Spell in your hand, discard 1 of them, or your entire hand if you don't.
> ● Add 1 "Mystical Space Typhoon" from your Deck or GY to your hand.

**Notes:**
- **Quick-Play.** Draw 2 then discard 1 Radiant Typhoon card or Quick-Play (a Runick QP or Super Polymerization), else your whole hand.
- **v6.0: the MST mode has nothing to add** — Mystical Space Typhoon is not in this build. Vision is a draw-2 only. The self-Set clause only applies if the **opponent's** MST destroys it.
- Draw mode once per turn by effect name, so a second Vision in the same turn has no live mode.

### 6.5 Floodgates & card flow

#### Inspector Boarder — ×3

- Password **15397015** · Effect · LIGHT · Machine · Level 4 · ATK 2000 / DEF 2000 · TCG release 2018-02-01 · TCG F&L: **Unlimited**

> Cannot be Normal or Special Summoned if you control a monster. Neither player can activate monster effects unless the number of monster effects that player has previously activated that turn is less than the number of monster card types currently on the field (Ritual, Fusion, Synchro, Xyz, Pendulum, and Link). (If an effect's activation was negated, it still counts toward the total for that turn. Only count effects that were activated while this monster was face-up on the field.)

**Notes:**
- LIGHT Machine. Must be your first monster — **Normal Summon it before Super Polymerization** puts a Fusion on your field. Counts monster card types on **both** fields; limits **both** players, including your Runick Fusion triggers and Garura's/Mudragon's/Starving Venom's/Wingman's effects.
- Super Polymerization is a Spell, so Boarder doesn't limit it. Fusing away their Xyz/Synchro/Link monsters can take card types off the field and cut **both** players' allowance.
- As Fusion Material (LIGHT Machine) it can make Mudragon with any LIGHT non-Machine (Hugin, Munin, Sleipnir, a Runick Token, or theirs) — but that gives up the lock.

#### Dimensional Fissure — ×2

- Password **81674782** · **Continuous Spell** · TCG release 2006-05-17 · TCG F&L: **Unlimited**

> Any monster sent to the Graveyard is banished instead.

**Notes:**
- Monsters sent to the GY are banished instead (both players).
- With Super Polymerization: their monsters used as material are **banished**, not sent to the GY. Garura's "sent to the GY: draw 1" never triggers while Fissure is active.

#### Pot of Desires — ×3

- Password **35261759** · **Normal Spell** · TCG release 2016-08-04 · TCG F&L: **Unlimited**

> Banish 10 cards from the top of your Deck, face-down; draw 2 cards. You can only activate 1 "Pot of Desires" per turn.

**Notes:**
- Third copy added in v5.1. Still once per turn. Each copy removes 10 of your own cards face-down: a game with all three used costs 30 cards from a 40-card Deck, so lean on Fountain's bottom-of-Deck recycling and avoid Desires late when your own Deck is low.

**Standing notes (all decks):**
- Cost: banish the top 10 cards of your Deck **face-down**; draw 2. Face-down banished cards can't be retrieved by "banished" recovery effects that need a face-up card.

#### Forbidden Droplet — ×2

- Password **24299458** · **Quick-Play Spell** · TCG release 2020-08-06 · TCG F&L: **Unlimited**

> Send any number of other cards from your hand and/or field to the GY; choose that many Effect Monsters your opponent controls, and until the end of this turn, their ATK is halved, also their effects are negated. In response to this card's activation, your opponent cannot activate cards, or the effects of cards, with the same original type (Monster/Spell/Trap) as the cards sent to the GY to activate this card. You can only activate 1 "Forbidden Droplet" per turn.

**Notes:**
- New in v5.0 (2 copies). Pay its cost with spare cards from hand or field.
- Not a "Runick" card: Runick Fountain neither lets you activate it from hand on the opponent's turn nor recycles it.

**Standing notes (all decks):**
- Quick-Play. Send any number of other cards from hand/field as cost; that many opponent Effect Monsters have ATK halved and effects negated this turn. The opponent can't respond with cards of the same original type(s) as the cards you sent.

#### Harpie's Feather Duster — ×1

- Password **18144507** · **Normal Spell** · TCG release 2003-04-15 · TCG F&L: **Limited**

> Destroy all Spell and Trap Cards your opponent controls.

**Notes:**
- New in v5.0. TCG **Limited**. The deck's only mass removal (Spells/Traps only). Since v6.0 it shares Spell/Trap removal with Runick Destruction only (MST cut).

**Standing notes (all decks):**
- Destroys all Spells/Traps your opponent controls. TCG: **Limited**.

### 6.6 Super Polymerization package

#### Super Polymerization — ×3

- Password **48130397** · **Quick-Play Spell** · TCG release 2008-01-26 · TCG F&L: **Unlimited** (OCG: Semi-Limited — do not import)

> Discard 1 card; Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from either field as Fusion Material. Neither player can activate cards or effects in response to this card's activation.

**Notes:**
- New in v6.0. Quick-Play, but **not** a "Runick" card: Fountain doesn't let you activate it from hand on the opponent's turn and doesn't recycle it. Set it to use on their turn.
- Field only — no hand or Deck material. Choose the Fusion when it resolves, so check each monster's Type and Attribute first.
- Discard a spare **Runick Quick-Play** as the cost: Fountain can put it back in the Deck and draw for it later that turn.
- Not a monster effect, so Inspector Boarder doesn't restrict it.

#### Garura, Wings of Resonant Life — ×1

- Password **11765832** · Fusion · DARK · Winged Beast · Level 6 · ATK 1500 / DEF 2400 · TCG release 2022-08-04 · TCG F&L: **Unlimited**

> 2 monsters with the same Type and Attribute, but different names
> Any battle damage your opponent takes from battles involving this card is doubled. If this card is sent to the GY: You can draw 1 card. You can only use this effect of "Garura, Wings of Resonant Life" once per turn.

**Notes:**
- New in v6.0. Your own pairs: Geri + Freki (DARK Beast), Hugin + Munin (LIGHT Fairy), Hugin/Munin + Runick Token (LIGHT Fairy).
- The draw needs Garura to be **sent to the GY** — not under Dimensional Fissure (banished instead). It is a monster effect, so it uses a Boarder slot.
- The doubled battle damage rarely matters: Runick Quick-Plays skip your Battle Phase.

#### Mudragon of the Swamp — ×1

- Password **54757758** · Fusion · WATER · Wyrm · Level 4 · ATK 1900 / DEF 1600 · TCG release 2018-08-30 · TCG F&L: **Unlimited**

> 2 monsters with the same Attribute but different Types
> Your opponent cannot target this card, or monsters on the field with the same Attribute as this card, with card effects. Once per turn (Quick Effect): You can declare 1 Attribute; this card becomes that Attribute until the end of this turn.

**Notes:**
- New in v6.0. Your own pairs: Boarder (LIGHT Machine) + Hugin/Munin/Sleipnir/Runick Token; Geri/Freki (DARK Beast) + TY-PHON (DARK Fiend) or S:P (DARK Warrior).
- Declare **LIGHT** to stop the opponent targeting Inspector Boarder, Hugin, Munin and Sleipnir — **monsters on the field** of that Attribute, either side. The declare is a Quick Effect (monster effect), so it uses a Boarder slot.

#### Starving Venom Fusion Dragon — ×1

- Password **41209827** · Fusion · DARK · Dragon · Level 8 · ATK 2800 / DEF 2000 · TCG release 2016-11-03 · TCG F&L: **Unlimited**

> 2 DARK monsters on the field, except Tokens
> If this card is Fusion Summoned: You can make this card gain ATK equal to 1 opponent's Special Summoned monster, until the end of this turn. Once per turn: You can target 1 Level 5 or higher monster your opponent controls; until the End Phase, this card's name becomes that monster's original name, and replace this effect with that monster's original effects. If this Fusion Summoned card is destroyed: You can destroy all your opponent's Special Summoned monsters.

**Notes:**
- New in v6.0. Any 2 DARK non-Token monsters: two of theirs, or Geri/Freki/TY-PHON/S:P + one of theirs.
- 2800 ATK makes it your **highest-ATK monster** for TY-PHON's 1-material Xyz Summon whenever it's on the field.
- If its on-Summon ATK gain takes it to 3000+ while a TY-PHON is on the field, its effects can't be activated.
- "If destroyed" mass destruction triggers on any destruction — including by your opponent.

#### Favorite HERO Flame Wingman — ×1

- Password **13243124** · Fusion · WIND · Warrior · Level 6 · ATK 2100 / DEF 1200 · TCG release 2026-09-04 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-09-04) — high fabrication risk, re-verify each session

> 2 monsters with the same Type but different Attributes
> (This card is always treated as an "Elemental HERO" card.)
> When an attack is declared involving this card and a monster with 2200 or more ATK: You can make this card gain 1000 ATK, then you can Special Summon 1 Level 4 or lower monster from your hand in Defense Position. If a monster(s) was destroyed by battle this turn (Quick Effect): You can Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from your hand or field. You can only use each effect of "Favorite HERO Flame Wingman" once per turn.

**Notes:**
- New in v6.0. Your own pair: Sleipnir (LIGHT Beast) + Geri/Freki (DARK Beast). Most often made from 2 of their monsters with a shared Type.
- Both effects are battle-based; with Runick Quick-Plays skipping your Battle Phase they usually only matter on the opponent's attacks.

### 6.7 Generic Extra Deck

#### Super Starslayer TY-PHON - Sky Crisis — ×2

- Password **93039339** · Xyz · DARK · Fiend · Rank 12 · ATK 2900 / DEF 2900 · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> 2 Level 12 monsters
> During the turn, or turn after, your opponent Special Summoned 2 or more monsters from the Extra Deck, you can also Xyz Summon this card by using 1 monster you control with the highest ATK (your choice, if tied). (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. Once per turn: You can detach 1 material from this card; return 1 monster from the field to the hand.

**Notes:**
- Alternate Summon off your highest-ATK monster. Since v6.0 that may be a Super Polymerization Fusion: Starving Venom 2800 > Flame Wingman 2100 > Inspector Boarder / Freki 2000 > Mudragon 1900 > Garura 1500. Using Boarder gives up its lock.
- Down to 2 copies in v6.0.

**Standing notes (all decks):**
- DARK / **Fiend** / **Xyz** Rank 12 / 2900 / 2900; standard materials **2 Level 12 monsters** (not 3; not a Dragon; not 4000/4000).
- Alternate Xyz Summon: during the turn (or the turn after) the opponent Special Summoned 2+ monsters from the Extra Deck, using **your single highest-ATK monster**; then you can't Normal/Special Summon the rest of that turn.
- While this Xyz-Summoned card is face-up, **neither player** can activate effects of monsters with 3000+ ATK — that includes your own 3000+ ATK monsters. It does not stop Extra Deck summons; it only reacts to them. Detach 1: return 1 monster to the hand (once per turn).

#### S:P Little Knight — ×1

- Password **29301450** · Link · DARK · Warrior · Link-2 · ATK 1600 · Arrows: Left, Right · TCG release 2023-10-19 · TCG F&L: **Unlimited** (OCG: Limited — do not import)

> 2 Effect Monsters
> If this card is Link Summoned using a Fusion, Synchro, Xyz, or Link Monster as material: You can target 1 card on the field or in either GY; banish it, also your monsters cannot attack directly this turn. When your opponent activates a card or effect (Quick Effect): You can target 2 face-up monsters on the field, including a monster you control; banish both until the End Phase. You can only use each effect of "S:P Little Knight" once per turn.

**Notes:**
- Down to 1 copy in v6.0. All four generic Fusions are Effect Monsters, so a Super Polymerization Fusion + a Runick Fusion (or Boarder) can Link Summon it with the on-Summon banish live.

**Standing notes (all decks):**
- DARK / Warrior / Link-2 / ATK 1600 / Arrows **Left, Right**; materials **2 Effect Monsters** (not Tuner + non-Tuner).
- On-summon banish (1 card on the field **or in either GY**) only if Link Summoned using a Fusion/Synchro/Xyz/Link Monster; your monsters then can't attack directly that turn. Quick Effect when the opponent activates something: banish 2 face-up monsters (one must be yours) until the End Phase. Each once per turn. TCG Unlimited (OCG Limited — do not import).

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **Fountain recycle:** only a **Runick** Quick-Play triggers it (first one each turn), and it only returns Runick Quick-Plays. Super Polymerization, Vision and Forbidden Droplet are outside the engine.
- **Boarder vs. your own engine:** put a Runick Fusion in the Extra Monster Zone first (Runick QP mode 2) so a type slot exists for your Runick Fusion triggers — the opponent gets the same slot.
- **Boarder vs. Super Polymerization:** Normal Summon Boarder first (it can't be Summoned while you control a monster). Super Polymerization itself isn't restricted. The Fusion it makes adds "Fusion" to the card types on the field if none was there, giving **both** players a slot; the monsters it removes may take Xyz/Synchro/Link off the field and shrink both players' allowance.
- **Super Polymerization cost:** discard a spare Runick Quick-Play; the same turn's first Runick QP lets Fountain put it on the bottom and draw for it.
- **Super Polymerization + Dimensional Fissure:** Fusion Materials are banished instead of going to the GY. Their monsters are gone for good, but Garura's draw doesn't trigger.
- **Pot of Desires** banishes 10 of your own cards face-down — can remove Runick QPs before Fountain recycles them. With 3 copies, watch your own Deck count.
- **Vision:** draw mode only (MST cut). If the opponent's MST destroys it, it can Set itself.
- **Runick Fusions via Super Polymerization (ruling — verify):** they list "2 'Runick' monsters" and have no summon restriction, so Super Polymerization can legally make one from 2 Runick monsters on the field, and Hugin/Munin/Geri's "Special Summoned from the Extra Deck" effects would trigger. You rarely control 2 Runick monsters, and whether the Runick Token counts as a "Runick" monster should be confirmed before relying on it.

### Super Polymerization — Fusion material map (own monsters)

| Fusion | Requirement (verbatim) | Pairs from your own cards |
|---|---|---|
| Garura | 2 monsters with the same Type and Attribute, but different names | Geri + Freki · Hugin + Munin · Hugin/Munin + Runick Token |
| Mudragon | 2 monsters with the same Attribute but different Types | Boarder + Hugin/Munin/Sleipnir/Runick Token · Geri/Freki + TY-PHON/S:P |
| Starving Venom | 2 DARK monsters on the field, except Tokens | any 2 of Geri, Freki, TY-PHON, S:P (or 1 + their DARK) |
| Flame Wingman | 2 monsters with the same Type but different Attributes | Sleipnir + Geri/Freki |

Going second, the usual use is **2 of their monsters** (or 1 of theirs + 1 Runick Fusion). Check both fields before activating.

### Additional facts

- **One of each name per turn.** You can activate only 1 Runick Tip per turn, 1 Flashing Fire, and so on. That counts both players' turns separately, so each name works once on your turn and once on theirs.
- **Pot of Desires banishes 10 of your own cards face-down.**
- **Mill speed is lower in v6.0:** without Runick Allure, each Quick-Play no longer banishes 1 extra card.

---

## 8. Game plans & sample lines

### Game plan

**One-line pitch:** A control deck of 37 Spells and 3 monsters. Each **Runick** Quick-Play Spell answers one of the opponent's cards and banishes cards from the top of their Deck. **Runick Fountain** lets you cast them on the opponent's turn and draws you back up. **Super Polymerization** removes two monsters at once with no response. You win when they have no Deck left to draw from.

**Going first:** Normal Summon **Inspector Boarder**, activate **Runick Fountain**, Summon a Runick Fusion, keep your Runick Spells in hand and **Set Super Polymerization** if you have it. On their turn you answer each play from your hand, and Fountain draws you up to 3 new cards.

**Going second:** **Harpie's Feather Duster** clears their Spells and Traps. Then Boarder and Fountain go down, **Super Polymerization** fuses away their two best monsters, and Forbidden Droplet, Freezing Curses and Flashing Fire deal with the rest one at a time.

**How it wins:** They lose when they have to draw and their Deck is empty. Every Runick Spell banishes 1 to 4 cards from it. You rarely attack: every Runick Spell skips your next Battle Phase.

**Best opening cards:**

- **Runick Tip** ×3 — Adds any other Runick card: Fountain first, then whichever answer you need.
- **Runick Fountain** ×2 — The engine. Runick Quick-Plays can be activated from your hand on their turn, and up to 3 used ones go back to the Deck to draw that many.
- **Inspector Boarder** ×3 — 2000 ATK. Limits both players' monster effects to the number of Extra Deck monster types on the field, which is often zero.
- **Super Polymerization** ×3 — Your answer to boards: two of their monsters become one Fusion on your side.

**What stops the plan:**

- **Losing Runick Fountain.** Without it you play at Spell Speed on your own turn only. Hugin can be banished to save it from destruction, and Geri or Multi-Universe bring it back.
- **Your own Inspector Boarder.** It limits you too. Hugin's and Geri's effects and your Fusions' effects need a slot, and the Fusion you just Summoned provides exactly 1.
- **Boards that are already built.** Runick Spells answer one card each. Going second, open with Super Polymerization, Feather Duster or Droplet, or Xyz Summon TY-PHON.

_Updated 2026-11-30 (v6.0): Plans A–C rewritten for the Super Polymerization list (Runick Allure and MST removed). Lines re-checked against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested — practise them before relying on them._

### Plan A — Boarder, Fountain and a Runick Fusion (going first)

**What this combo is about:** Turn one is set-up. Inspector Boarder goes down first because it needs an empty field. Tip finds Fountain. A second Runick Spell is used in Summon mode for a protector, and Fountain turns the used Tip into a new card. You keep your answers — and a Set Super Polymerization — for their turn.

**Starting hand:** Inspector Boarder, Runick Tip, Runick Slumber, Runick Flashing Fire, Super Polymerization · **Normal Summon:** Inspector Boarder

1. **Normal Summon Inspector Boarder** while you control no monsters.
2. Activate Runick Tip, first effect: **add Runick Fountain** and banish the top card of their Deck.
3. **Activate Runick Fountain** in your Field Zone.
4. Activate Runick Slumber, second effect: **Special Summon Munin** to the Extra Monster Zone (don't use its search — there's no target).
5. You activated a Runick Quick-Play, so Fountain triggers: put Tip from your GY on the bottom of your Deck and **draw 1**.
6. **Set Super Polymerization.**

**End board:** Boarder + Munin + Fountain, a Set Super Polymerization, and Flashing Fire in hand. On their turn: Flashing Fire destroys a Special Summoned monster, Super Polymerization fuses 2 of their monsters with no response, and Fountain puts the used Runick Spells back to draw up to 3.

**Key rules:**

- Prefer **Hugin** instead of Munin if you need a second Fountain (discard 1 to add it) or want a destruction substitute.
- With Boarder and Munin (a Fusion) on the field, each player gets 1 monster effect per turn. Munin's negate uses yours.
- If they target Fountain or your Set Super Polymerization, banish Munin to negate that effect and destroy the card.

### Their turn — Which card answers what

**What this combo is about:** With Runick Fountain on the field you activate Runick Spells from your hand during the opponent's turn; Super Polymerization must already be **Set**. Use each one on the card it is best against, then let Fountain return up to 3 Runick Spells to your Deck and draw that many. Each name can be activated once per turn.

- **They Special Summon 2 key monsters (or end on a boss + another monster):** Set Super Polymerization. Fuse both into a Fusion on your side; they can't respond. Under Boarder, removing their Extra Deck types also cuts their activations.
- **They Special Summon a key monster:** Runick Flashing Fire. Destroy it. Banishes the top 2 cards of their Deck.
- **A monster on the field activates an effect:** Runick Freezing Curses. Chain it to negate that monster's effects for the turn. Banishes 3.
- **They Set or activate a Spell/Trap that stays on the field:** Runick Destruction. Destroy it. Banishes 4.
- **They try to destroy Boarder or attack over it:** Runick Slumber. Target your own monster: the next time it would be destroyed this turn, it isn't. Banishes 3.
- **They search a card:** Runick Dispelling (×2). Discards 1 random card from their hand. Banishes 2.
- **Nothing to answer:** Runick Golden Droplet, Runick Smiting Storm. Golden Droplet banishes 4 (they draw 1). Smiting Storm banishes 1 per card they control.

**Key rules:**

- Fountain's recycle is once per turn. It only targets Runick Quick-Plays already in your GY, so trigger it with your second or third Runick Spell.
- The second mode (Summon a Fusion) is still there on their turn: Hugin to protect Fountain, or Sleipnir to banish an attacker.

### Plan B — Breaking a board (going second)

**What this combo is about:** Going second you clear their backrow, put Boarder down while your field is still empty, then let Super Polymerization take two monsters at once. The discarded Runick Spell comes back through Fountain.

**Starting hand:** Harpie's Feather Duster, Inspector Boarder, Runick Fountain, Super Polymerization, Runick Freezing Curses, Runick Slumber · **Normal Summon:** Inspector Boarder

1. **Activate Harpie's Feather Duster**: destroy all Spells and Traps they control.
2. **Normal Summon Inspector Boarder** while you control no monsters (before Super Polymerization).
3. **Activate Runick Fountain.**
4. Activate **Super Polymerization**, discarding Runick Slumber: **fuse 2 of their monsters** into whichever Fusion their Types/Attributes allow (see §7). They can't respond.
5. Activate Runick Freezing Curses: **negate 1 remaining Effect Monster** and banish the top 3 cards of their Deck. Fountain triggers: return Slumber from your GY to the Deck and **draw 1**.
6. If a monster is still a problem, activate Forbidden Droplet or Runick Flashing Fire.

**End board:** Inspector Boarder + your new Fusion + Runick Fountain against a broken board. You skip your next Battle Phase.

**Key rules:**

- Super Polymerization uses monsters on the field only — check their Types and Attributes before you activate it.
- With Dimensional Fissure active, their materials are banished (good) but Garura won't draw.
- Feather Duster hits Spells and Traps only. Against a wide Extra Deck board use TY-PHON (Plan C).

### Plan C — TY-PHON from one monster

**What this combo is about:** Super Starslayer TY-PHON normally needs two Level 12 monsters. It has a shortcut: during the turn your opponent Special Summoned 2 or more monsters from the Extra Deck, or the turn after, you can Xyz Summon it using only your highest-ATK monster. It answers boards that single Runick Spells can't.

**Starting hand:** Inspector Boarder · **Normal Summon:** Inspector Boarder

1. They Special Summon 2 or more monsters from the Extra Deck. You control your monster with the highest ATK (Starving Venom 2800, Flame Wingman 2100, or Boarder/Freki 2000).
2. On your turn, **Xyz Summon TY-PHON** using only your highest-ATK monster. You can't Normal or Special Summon for the rest of the turn.
3. Detach the material: **return 1 monster on the field to the hand**. An Extra Deck monster goes back to the Extra Deck.

**End board:** TY-PHON (2900 ATK) with their best monster gone. While TY-PHON is on the field, neither player can activate the effects of monsters with 3000 or more ATK.

**Key rules:**

- The material must be your **highest-ATK** monster: if you control Starving Venom, it goes, not Boarder. Using Inspector Boarder gives up its lock.
- The deck runs 2 TY-PHON (v6.0) because the Summon uses up the monster each time.
- TY-PHON is an Xyz Monster, so with a Boarder still on the field it adds 1 monster-effect slot for each player.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Inspector Boarder | Cannot be Normal or Special Summoned if you control a monster. |
| Inspector Boarder | Neither player can activate monster effects unless the number of monster effects that player has previously activated that turn is less than the number of monster card types currently on the field (Ritual, Fusion, Synchro, Xyz, Pendulum, and Link). |
| Super Polymerization | Neither player can activate cards or effects in response to this card's activation. |
| Mudragon of the Swamp | Your opponent cannot target this card, or monsters on the field with the same Attribute as this card, with card effects. |
| Super Starslayer TY-PHON - Sky Crisis | (Transfer its materials to this card.) If you do, you cannot Normal or Special Summon monsters for the rest of this turn. |
| Super Starslayer TY-PHON - Sky Crisis | While this Xyz Summoned monster is on the field, neither player can activate the effects of monsters with 3000 or more ATK. |
| Forbidden Droplet | In response to this card's activation, your opponent cannot activate cards, or the effects of cards, with the same original type (Monster/Spell/Trap) as the cards sent to the GY to activate this card. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 55 cards in this build. **String matching only** — §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "Runick" | Runick Freezing Curses, Runick Dispelling, Runick Golden Droplet, Runick Smiting Storm, Runick Tip, Runick Slumber, Runick Flashing Fire, Runick Destruction, Runick Fountain, Sleipnir the Runick Mane, Freki the Runick Fangs, Geri the Runick Fangs, Munin the Runick Wings, Hugin the Runick Wings | name-string match — 29 copies across 14 cards. ⚠ Munin's "Runick" **Continuous Spell**: **none in this build** (Runick Allure cut in v6.0). Geri's non-Quick-Play "Runick" Spell: Runick Fountain only. |
| "Mystical Space Typhoon" | Radiant Typhoon Vision | ⚠ **NOT IN THIS BUILD** (cut in v6.0) — Vision's add-MST mode is dead |
| "Radiant Typhoon" | Radiant Typhoon Vision | name-string match — 3 copies across 1 card: Radiant Typhoon Vision |
| "Elemental HERO" | Favorite HERO Flame Wingman (self-reference) | no other card in this build references "Elemental HERO" — no effect |
| "Garura, Wings of Resonant Life" / "Favorite HERO Flame Wingman" / "Starving Venom…" | own once-per-turn clauses | self-references only |

### Fusion Monster summon-legality check (automated)

| Fusion Monster | Materials (verbatim) | Fusion-Summon legality |
|---|---|---|
| Sleipnir the Runick Mane | 2 "Runick" monsters | ✅ Fusion Summon legal (no summon restriction) |
| Freki the Runick Fangs | 2 "Runick" monsters | ✅ Fusion Summon legal (no summon restriction) |
| Geri the Runick Fangs | 2 "Runick" monsters | ✅ Fusion Summon legal (no summon restriction) |
| Munin the Runick Wings | 2 "Runick" monsters | ✅ Fusion Summon legal (no summon restriction) |
| Hugin the Runick Wings | 2 "Runick" monsters | ✅ Fusion Summon legal (no summon restriction) |
| Garura, Wings of Resonant Life | 2 monsters with the same Type and Attribute, but different names | ✅ Super Polymerization legal (no summon restriction) |
| Mudragon of the Swamp | 2 monsters with the same Attribute but different Types | ✅ Super Polymerization legal (no summon restriction) |
| Starving Venom Fusion Dragon | 2 DARK monsters on the field, except Tokens | ✅ Super Polymerization legal (field materials only — matches Super Poly; no Tokens) |
| Favorite HERO Flame Wingman | 2 monsters with the same Type but different Attributes | ✅ Super Polymerization legal (no summon restriction) |

---

## 11. Strengths

- Answers come from the hand on the opponent's turn, so there is little for them to remove first.
- Fountain draws up to 3 cards a turn, so you don't run out.
- Inspector Boarder and Dimensional Fissure shut down many decks by themselves.
- **Super Polymerization ×3:** unrespondable Quick-Play removal of up to 2 monsters, playable on either turn (Set it), and it can shrink the opponent's Boarder allowance by removing their Extra Deck card types.
- Going-second cards: Super Polymerization ×3, Feather Duster, Droplet ×2, TY-PHON ×2.
- Nothing in the Main Deck stops your own Special Summons.

## 12. Weaknesses

- Almost everything depends on Runick Fountain staying on the field.
- No Battle Phase most turns, so games are long and a stalled opponent can recover — and the battle effects of Garura and Flame Wingman rarely matter.
- Inspector Boarder restricts your own Runick Fusions and your new Fusions' effects.
- Still no mass monster removal; Super Polymerization takes 2 at most, and only when their Types/Attributes fit one of the four Fusions.
- **Slower mill** (Runick Allure cut) and **less Spell/Trap removal** (MST cut; Runick Destruction and Feather Duster only).
- **Munin's search and Vision's MST mode are dead cards text** in this build.
- Super Polymerization is outside the Fountain engine: it can't be cast from hand on their turn or recycled.
- Pot of Desires ×3 can cost up to 30 of your own cards in a long game.

## 13. Matchup notes

- GY decks: Dimensional Fissure.
- Extra-Deck combo: Boarder, Super Polymerization, Freezing Curses, Forbidden Droplet, TY-PHON ×2.
- Searchers: Runick Dispelling ×2.
- Spell & Trap Zone monsters, Field Spells and backrow: Runick Destruction ×3, Harpie's Feather Duster.

---

## 14. Common AI misconceptions — master list

1. Radiant Typhoon Vision is a Continuous Spell — FALSE: Quick-Play.
2. Mystical Space Typhoon is in this deck — FALSE since v6.0 (cut). Vision's MST mode is dead.
3. Enigmaster Packbit is DARK Level 6 2400/1600 — FALSE: WATER Level 8 2900/2500 (card cut in v5.0).
4. Runick Fountain / Terraforming / One Day of Peace are Semi-Limited — FALSE (TCG: Unlimited / Limited / Limited; One Day of Peace cut in v5.0).
5. Inspector Boarder only restricts the opponent — FALSE.
6. Fonix, Card Scanner, One Day of Peace or Enigmaster Packbit are in the list — FALSE: all cut in v5.0.
7. Runick Fountain covers Super Polymerization / Forbidden Droplet — FALSE: "Runick" Quick-Plays only.
8. Lightning Storm or Pot of Duality are in the list — FALSE: both cut in v5.1.
9. Pot of Desires is Limited/Semi-Limited in TCG — FALSE: Unlimited (3 copies legal).
10. Runick Allure is in the list / Quick-Plays banish an extra card — FALSE since v6.0 (Allure cut).
11. Munin can still search — FALSE: no "Runick" Continuous Spell is left in the Main Deck.
12. Super Polymerization is Semi-Limited in TCG — FALSE: Unlimited in TCG (Semi-Limited in OCG only).
13. Garura draws under Dimensional Fissure — FALSE: it's banished instead of sent to the GY.
14. Inspector Boarder can be Normal Summoned after Super Polymerization made a Fusion — FALSE: not while you control a monster.

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Runick Freezing Curses | 3 | Unlimited | 3 | ✅ | Unlimited |
| Runick Dispelling | 2 | Unlimited | 3 | ✅ | Unlimited |
| Runick Golden Droplet | 1 | Unlimited | 3 | ✅ | Unlimited |
| Runick Smiting Storm | 1 | Unlimited | 3 | ✅ | Unlimited |
| Runick Tip | 3 | Unlimited | 3 | ✅ | Unlimited |
| Runick Slumber | 3 | Unlimited | 3 | ✅ | Unlimited |
| Runick Flashing Fire | 3 | Unlimited | 3 | ✅ | Unlimited |
| Runick Destruction | 3 | Unlimited | 3 | ✅ | Unlimited |
| Runick Fountain | 2 | Unlimited | 3 | ✅ | Limited |
| Radiant Typhoon Vision | 3 | Unlimited | 3 | ✅ | Unlimited |
| Dimensional Fissure | 2 | Unlimited | 3 | ✅ | Unlimited |
| Inspector Boarder | 3 | Unlimited | 3 | ✅ | Unlimited |
| Multi-Universe | 1 | Unlimited | 3 | ✅ | Unlimited |
| Terraforming | 1 | **Limited** | 1 | ✅ | Limited |
| Pot of Desires | 3 | Unlimited | 3 | ✅ | Unlimited |
| Forbidden Droplet | 2 | Unlimited | 3 | ✅ | Unlimited |
| Harpie's Feather Duster | 1 | **Limited** | 1 | ✅ | Limited |
| Super Polymerization | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Sleipnir the Runick Mane | 1 | Unlimited | 3 | ✅ | Unlimited |
| Freki the Runick Fangs | 1 | Unlimited | 3 | ✅ | Unlimited |
| Geri the Runick Fangs | 2 | Unlimited | 3 | ✅ | Unlimited |
| Munin the Runick Wings | 1 | Unlimited | 3 | ✅ | Unlimited |
| Hugin the Runick Wings | 3 | Unlimited | 3 | ✅ | Unlimited |
| Garura, Wings of Resonant Life | 1 | Unlimited | 3 | ✅ | Unlimited |
| Mudragon of the Swamp | 1 | Unlimited | 3 | ✅ | Unlimited |
| Starving Venom Fusion Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Favorite HERO Flame Wingman | 1 | Unlimited | 3 | ✅ | Unlimited |
| Super Starslayer TY-PHON - Sky Crisis | 2 | Unlimited | 3 | ✅ | Unlimited |
| S:P Little Knight | 1 | Unlimited | 3 | ✅ | Limited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Inspector Boarder | 15397015 | Effect | LIGHT | Machine | 4 | 2000 | 2000 |
| Sleipnir the Runick Mane | 74659582 | Fusion | LIGHT | Beast | 9 | 1500 | 1500 |
| Freki the Runick Fangs | 47219274 | Fusion | DARK | Beast | 5 | 2000 | 0 |
| Geri the Runick Fangs | 28373620 | Fusion | DARK | Beast | 4 | 0 | 1000 |
| Munin the Runick Wings | 92385016 | Fusion | LIGHT | Fairy | 3 | 0 | 2000 |
| Hugin the Runick Wings | 55990317 | Fusion | LIGHT | Fairy | 2 | 0 | 0 |
| Garura, Wings of Resonant Life | 11765832 | Fusion | DARK | Winged Beast | 6 | 1500 | 2400 |
| Mudragon of the Swamp | 54757758 | Fusion | WATER | Wyrm | 4 | 1900 | 1600 |
| Starving Venom Fusion Dragon | 41209827 | Fusion | DARK | Dragon | 8 | 2800 | 2000 |
| Favorite HERO Flame Wingman | 13243124 | Fusion | WIND | Warrior | 6 | 2100 | 1200 |
| Super Starslayer TY-PHON - Sky Crisis | 93039339 | Xyz | DARK | Fiend | Rank 12 | 2900 | 2900 |
| S:P Little Knight | 29301450 | Link | DARK | Warrior | Link-2 | 1600 | — |

| Spell / Trap | Password | Type |
|---|---|---|
| Runick Freezing Curses | 30430448 | Quick-Play Spell |
| Runick Dispelling | 66712905 | Quick-Play Spell |
| Runick Golden Droplet | 20618850 | Quick-Play Spell |
| Runick Smiting Storm | 93229151 | Quick-Play Spell |
| Runick Tip | 31562086 | Quick-Play Spell |
| Runick Slumber | 67835547 | Quick-Play Spell |
| Runick Flashing Fire | 68957034 | Quick-Play Spell |
| Runick Destruction | 94445733 | Quick-Play Spell |
| Runick Fountain | 92107604 | Field Spell |
| Radiant Typhoon Vision | 20508881 | Quick-Play Spell |
| Dimensional Fissure | 81674782 | Continuous Spell |
| Multi-Universe | 885016 | Field Spell |
| Terraforming | 73628505 | Normal Spell |
| Pot of Desires | 35261759 | Normal Spell |
| Forbidden Droplet | 24299458 | Quick-Play Spell |
| Harpie's Feather Duster | 18144507 | Normal Spell |
| Super Polymerization | 48130397 | Quick-Play Spell |

---

## 17. NOT IN THIS BUILD registry

#### There Can Be Only One, Number 41: Bagooska the Terribly Tired Tapir — cut in v4.0
- Both **Forbidden** in TCG (10/19/2026). Text not re-pulled this session.


#### Card Scanner — cut in v5.0 (was ×3, Main)
- Password **77066768** · **Continuous Spell** · TCG release 2023-10-19 · TCG F&L: **Unlimited**

> Once per turn: You can declare 1 card type (Monster, Spell, or Trap); both players reveal the bottom card of their Decks, and if it was the declared card type, they add it to their hand. Otherwise, they place it on top of their Deck. If this face-up card in its owner's Spell & Trap Zone is destroyed by an opponent's card effect: You can make your opponent place 1 card from their hand on the bottom of the Deck.

#### Radiant Typhoon Fonix, the Great Flame — cut in v5.0 (was ×2, Main)
- Password **85315450** · Effect · WIND · Pyro · Level 9 · ATK 3000 / DEF 0 · TCG release 2025-09-25 · TCG F&L: **Unlimited**

> If a Quick-Play Spell Card is activated (except during the Damage Step): You can Special Summon this card from your hand. If a Quick-Play Spell Card is activated (except during the Damage Step): You can target up to 2 cards your opponent controls; shuffle them into the Deck. If "Mystical Space Typhoon" is activated while this card is in your GY: You can Special Summon this card. You can only use each effect of "Radiant Typhoon Fonix, the Great Flame" once per turn.

#### One Day of Peace — cut in v5.0 (was ×1, Main)
- Password **33782437** · **Normal Spell** · TCG release 2011-11-10 · TCG F&L: **Limited**

> Each player draws 1 card, and neither player takes damage until the end of the opponent's next turn.

#### Enigmaster Packbit — cut in v5.0 (was ×1, Extra)
- Password **72444406** · Synchro · WATER · Cyberse · Level 8 · ATK 2900 / DEF 2500 · TCG release 2024-02-08 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> If this card is Synchro Summoned, or sent to the GY: You can target 1 monster in your GY, or 1 face-up monster your opponent controls; discard 1 card, and if you do, place that monster in its owner's Spell & Trap Zone as a face-up Continuous Trap. During either player's turn, if this card is a Continuous Trap: You can Special Summon 1 face-up Monster Card from your Spell & Trap Zone. You can only use each effect of "Enigmaster Packbit" once per turn.

#### Pot of Duality — cut in v5.1 (was ×1, Main)
- Password **98645731** · **Normal Spell** · TCG release 2010-08-07 · TCG F&L: **Unlimited**

> Excavate the top 3 cards of your Deck, add 1 of them to your hand, also, after that, shuffle the rest back into your Deck. You can only activate 1 "Pot of Duality" per turn. You cannot Special Summon during the turn you activate this card.

#### Lightning Storm — cut in v5.1 (was ×1, Main)
- Password **14532163** · **Normal Spell** · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If you control no face-up cards: Activate 1 of these effects;
> ● Destroy all Attack Position monsters your opponent controls.
> ● Destroy all Spells and Traps your opponent controls.
> You can only activate 1 "Lightning Storm" per turn.

#### Runick Allure — cut in v6.0 (was ×1, Main)
- Password **29595202** · **Continuous Spell** · TCG release 2022-08-25 · TCG F&L: **Unlimited**

> Each time a Quick-Play Spell Card activates: Banish the top card of your opponent's Deck. You can only control 1 "Runick Allure".

- Cutting it leaves Munin the Runick Wings' search with no target.

#### Mystical Space Typhoon — cut in v6.0 (was ×2, Main)
- Password **5318639** · **Quick-Play Spell** · TCG release 2002-09-16 · TCG F&L: **Unlimited**

> Target 1 Spell/Trap on the field; destroy that target.

- Cutting it leaves Radiant Typhoon Vision's add-MST mode with no target.

---

## 18. AI error log (this deck lineage)

| Source | Error | Verified value |
|---|---|---|
| v4.0 | Radiant Typhoon Vision typed as Continuous Spell ("not a Quick-Play") | Quick-Play Spell |
| v4.0 | "MST is included in the deck specifically for [Fonix]" | No MST in the list |
| v4.0 | Enigmaster Packbit DARK / Level 6 / 2400 / 1600 | WATER / Level 8 / 2900 / 2500 |
| v4.0 | Runick Fountain, Terraforming, One Day of Peace "Semi-Limited" | TCG: Fountain Unlimited, Terraforming Limited, One Day of Peace Limited |
| v4.0 | Munin's Set-card clause said to cover only Set Field Spells | Covers any Set card (e.g. Set Quick-Plays) |
| v4.0 | Pot of Duality quoted as "Reveal the top 3... cannot Special Summon monsters" | "Excavate the top 3 cards... You cannot Special Summon during the turn you activate this card." |

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 6.0 | 2026-11-30 | Super Polymerization package added: Main +3 Super Polymerization, −1 Runick Allure, −2 Mystical Space Typhoon; Extra +Garura, +Mudragon, +Starving Venom, +Favorite HERO Flame Wingman, Geri 3→2, Munin 2→1, TY-PHON 3→2, S:P Little Knight 2→1. New §6.6 and §7 Fusion material map; Plans A–C rewritten; Munin search and Vision MST mode flagged as dead; Allure and MST moved to §17. |
| 5.1 | 2026-11-30 | Pot of Duality and Lightning Storm cut; Runick Dispelling 1→2, Pot of Desires 2→3. Extra Deck unchanged. Plan B rewritten around Harpie's Feather Duster; Pot of Duality and Lightning Storm moved to §17. |
| 5.0 | 2026-11-11 | Card Scanner ×3, Fonix ×2, One Day of Peace cut; Mystical Space Typhoon ×2, Forbidden Droplet ×2, Harpie's Feather Duster, Lightning Storm added. Extra: Enigmaster Packbit cut; Munin 1→2. Plans B and C rewritten without Fonix. |
| 4.1 | 2026-10-26 | List identical to v4.0. Full YGOPRODeck re-pull; corrected Vision type, Packbit stats, MST claim, Munin note and three banlist statuses; added the Boarder-vs-Fonix self-lock flag. |
| 4.0 | 2026-10-26 | There Can Be Only One and Bagooska cut (Forbidden); Boarder 2→3; S:P 1→2. |

---

**Version 6.0 · list of 2026-11-30 · Main 40 / Extra 15 verified · card data YGOPRODeck API 2026-10-26 (v5.0 additions 2026-11-11; v6.0 additions 2026-11-30) · use this document as ground truth for this build in all future AI analyses.**
