# Lunalight hand-trap hybrid — AI-Consumable Reference Guide (v9.0)

| Field | Value |
|---|---|
| Version | **9.0** |
| Decklist date | 2026-12-13 (owner-approved changes to the 2026-11-17 list — **authoritative over any other source**) |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), which carries Konami's official TCG English text. Bulk pull 2026-10-26; cards added since were pulled 2026-11-11 or 2026-11-15. Line-by-line check against the source confirmed no transcription drift. If anything is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). Cards added in v8.0 were pulled from the same API on 2026-11-17 (or carried verbatim from a sibling guide in this suite) and checked against Konami's Forbidden & Limited page (effective 10/19/2026) on 2026-11-17. v9.0: Lava Golem and Nibiru, the Primal Being were checked word for word against Konami's card database (db.yugioh-card.com) on 2026-12-13; stats from the YGOPRODeck API the same day. |
| Banlist data | Checked against Konami's TCG Forbidden & Limited list effective 2026-10-19 (re-checked 2026-11-15). Where the API's `banlist_info` and Konami's page disagree, Konami wins. v9.0: Lava Golem and Nibiru re-checked on Konami's page (status updated 10/19/2026) on 2026-12-13 — neither is listed (Unlimited). Re-check the live list before events. |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **Foolish Burial Goods → Lunalight Serenade Dance is a one-card start.** Goods sends Serenade from the Deck; banishing Serenade from the GY sends 1 card from your hand to the GY (an effect) and Special Summons any Lunalight from the Deck — with **no Extra Deck lock**, unlike Silver Hound. Serenade's GY effect is once per turn.
2. **Liger Dancer is made with a stand-in for Leo Dancer.** Liger needs "Lunalight Leo Dancer" + 3 Lunalight monsters. Cat Dancer and Panther Dancer are not in this build, so **Leo Dancer itself cannot be Fusion Summoned** (it needs "Lunalight Panther Dancer"). The three Leo Dancers are name donors for Kaleido Chick, Extra Deck material for Heavy Polymerization / Lunalight Fusion, and fodder for Liger Dancer's cost.
3. **Kaleido Chick** can send a Lunalight from Deck **or Extra Deck** to the GY and be treated as that name for a Fusion this turn — e.g. send Leo Dancer, then use Kaleido as "Lunalight Leo Dancer" for Liger Dancer. The send is a cost, not an effect.
4. **Heavy Polymerization** can banish monsters from the **Extra Deck** as material (up to the number of monsters the opponent controls; you lose LP = their ATK) — e.g. banish Leo Dancer (3500 LP) as Liger Dancer's named material. **Lunalight Fusion** can use 1 Lunalight from Deck **or Extra Deck** if the opponent controls an Extra-Deck-Summoned monster.
5. **Silver Hound's Deck Summon locks your Extra Deck to "Lunalight" monsters while that monster stays face-up** — blocks Guardian Chimera, Tiger King, Chaos Angel, Underworld Goddess, S:P Little Knight and I:P Masquerena.
6. **"Luna Light Perfume"** is spelled with a space; YGOPRODeck tags it Lunalight archetype. Whether it counts as a "Lunalight" card (Yellow Marten's Spell/Trap search, Perfume Dancer return) is **a ruling question — verify**.
7. **Silver Hound starters:** Lunalight Masquerade and Foolish Burial each send Silver Hound from the Deck to the GY **by effect**, and Hound then Special Summons Gold Leo from the Deck. Kaleido Chick's send is a **cost**, so it does not trigger Silver Hound, Marten or Scarlet Tiger.
8. **Lava Golem ×3 (new in v9.0)** goes to **your opponent's** field by Tributing 2 monsters they control. Its 1000 damage hits **its controller** during that player's Standby Phase — on their field, **they** take it. The turn you Summon it you **cannot Normal Summon or Set**, so no Normal Summoned Gold Leo that turn: pair it with Foolish Burial Goods → Serenade Dance, Masquerade or Foolish Burial (Line B). Liger Dancer's Quick Effect destroys it with the rest of their Special Summoned monsters.

---

## 2. Lineage & changes

v9.0 applies the owner's 2026-12-13 changes, in line with the custom suggestions from the deck audit: Mulcharmy Purulia ×2, Forbidden Droplet and one Infinite Impermanence become **Lava Golem ×3** and a second **Nibiru**. The Extra Deck is unchanged.

- **Interaction: 11** (Impermanence ×2, Ash ×3, Lava Golem ×3, Nibiru ×2, Gameciel) — 87.6% in 6 cards, 53.6% for two or more (unchanged).
- **Board breakers: 6** (Lava Golem ×3, Nibiru ×2, Gameciel) — 65.0% in 6 cards, up from 39.4% with v8.0's 3.
- **Trade-off:** Lava Golem takes your Normal Summon the turn you use it, and Purulia's draws are gone. Lava Golem and Gameciel can both be used in one turn — only Gameciel has the Kaiju restriction.

**Programmatic diff vs the v8.0 list (2026-11-17):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Mulcharmy Purulia | 2 | 0 | CUT → NOT IN THIS BUILD |
| Main | Forbidden Droplet | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Infinite Impermanence | 3 | 2 | ↓ |
| Main | Lava Golem | 0 | 3 | NEW |
| Main | Nibiru, the Primal Being | 1 | 2 | ↑ |

**Earlier history (kept for reference):**

v8.0 applies the owner-approved 2026-11-17 changes. The Tri-Brigade package (Fraktall ×3), Emerald Bird, Lunalight Wolf, Lunalight Tiger, one Scarlet Tiger and Effect Veiler become **Foolish Burial Goods ×2 + Lunalight Serenade Dance** (a one-card start with no Extra Deck lock), **Pot of Prosperity** (moved from Ryu-Ge), and a going-second package: **Mulcharmy Purulia ×2, Gameciel, Forbidden Droplet**. Fire Formation - Tenki, Ash Blossom and Heavy Polymerization stay at 3. The Extra Deck is unchanged.

- **One-card starters: 14** (Gold Leo ×3, Tenki ×3, Masquerade ×3, Kaleido Chick ×2, Foolish Burial Goods ×2, Foolish Burial) — 90.0% in 5 cards.
- **Interaction: 11** (Impermanence ×3, Ash ×3, Purulia ×2, Nibiru, Gameciel, Droplet) — 87.6% in 6 cards, 53.6% for two or more. **Breakers: 3** (Nibiru, Gameciel, Droplet) — 39.4%.
- **Site projection:** consistency 7.5 → **7.6**, overall 6.35 → **6.80**.

**Diff vs the v7.0 list (2026-11-15):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Lunalight Emerald Bird | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Lunalight Wolf | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Lunalight Tiger | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Tri-Brigade Fraktall | 3 | 0 | CUT → NOT IN THIS BUILD |
| Main | Lunalight Scarlet Tiger | 3 | 2 | ↓ |
| Main | Effect Veiler | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Mulcharmy Purulia | 0 | 2 | NEW |
| Main | Gameciel, the Sea Turtle Kaiju | 0 | 1 | NEW |
| Main | Lunalight Serenade Dance | 0 | 1 | NEW |
| Main | Foolish Burial Goods | 0 | 2 | NEW |
| Main | Forbidden Droplet | 0 | 1 | NEW |
| Main | Pot of Prosperity | 0 | 1 | NEW |

**Earlier history (kept for reference):**

v7.0 applies the owner-approved 2026-11-15 changes and moves the deck to full engine ratios: third copies of Fire Formation - Tenki, Tri-Brigade Fraktall, Lunalight Masquerade, Lunalight Scarlet Tiger and Heavy Polymerization, plus a third Ash Blossom, replace Foolish Burial Goods ×2, Lunalight Serenade Dance, one Black Sheep, Droll & Lock Bird and one Effect Veiler. In the Extra Deck Cat Dancer and Panther Dancer become the third Liger Dancer and third Leo Dancer. One-card starters are 15 (Gold Leo ×3, Tenki ×3, Fraktall ×3, Masquerade ×3, Kaleido Chick ×2, Foolish Burial): 91.9% to open one in 5 cards. Interaction is 8 pieces (76.4% in 6 cards).

**Diff vs the v6.0 list (2026-11-11):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Foolish Burial Goods | 2 | 0 | CUT → NOT IN THIS BUILD |
| Main | Lunalight Serenade Dance | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Lunalight Black Sheep | 3 | 2 | ↓ |
| Main | Droll & Lock Bird | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Effect Veiler | 2 | 1 | ↓ |
| Main | Fire Formation - Tenki | 2 | 3 | ↑ |
| Main | Tri-Brigade Fraktall | 2 | 3 | ↑ |
| Main | Lunalight Masquerade | 2 | 3 | ↑ |
| Main | Lunalight Scarlet Tiger | 2 | 3 | ↑ |
| Main | Heavy Polymerization | 2 | 3 | ↑ |
| Main | Ash Blossom & Joyous Spring | 2 | 3 | ↑ |
| Extra | Lunalight Cat Dancer | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Lunalight Panther Dancer | 1 | 0 | CUT → NOT IN THIS BUILD |
| Extra | Lunalight Liger Dancer | 2 | 3 | ↑ |
| Extra | Lunalight Leo Dancer | 2 | 3 | ↑ |

---

## 3. Deck overview

**Archetype:** Lunalight DARK Beast-Warrior Fusion engine at full ratios, ending on Liger Dancers, with Fire Formation - Tenki / Tiger King, a Foolish Burial Goods → Serenade Dance start, and 11 interaction cards (2 Impermanence, 3 Ash, 3 Lava Golem, 2 Nibiru, Gameciel).

**Engines:**
- **Lunalight Main Deck:** Gold Leo ×3 (search + discard; recovers sent Lunalights), Kaleido Chick ×2, Yellow Marten, Silver Hound ×2, Black Sheep ×2 (Polymerization search), Scarlet Tiger ×2.
- **Spells/Traps:** Lunalight Fusion, Polymerization, Heavy Polymerization ×3, Lunalight Masquerade ×3, Luna Light Perfume, Fire Formation - Tenki ×3, Foolish Burial, Foolish Burial Goods ×2, Lunalight Serenade Dance, Pot of Prosperity.
- **Going second:** Lava Golem ×3, Gameciel, Nibiru ×2, plus Heavy Polymerization ×3.
- **Extra Deck:** Liger Dancer ×3, Leo Dancer ×3 (name donor / material only), Perfume Dancer ×2, Sabre Dancer, Guardian Chimera, Chaos Angel, Tiger King, Underworld Goddess, S:P Little Knight, I:P Masquerena.

---

## 4. Decklist & count verification

**Main Deck: 40** = 21 Monsters + 16 Spells + 3 Traps ✅  
**Extra Deck: 15** = 10 Fusion + 3 Link + 1 Synchro + 1 Xyz ✅  
_Counts computed programmatically from the v9.0 list._

### Main Deck (40)

**Monsters (21)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 3 | Lunalight Gold Leo | Effect | DARK / Beast-Warrior | 4 | 600 / 1600 |
| 2 | Lunalight Kaleido Chick | Effect | DARK / Beast-Warrior | 4 | 1400 / 800 |
| 1 | Lunalight Yellow Marten | Effect | DARK / Beast-Warrior | 4 | 800 / 2000 |
| 2 | Lunalight Silver Hound | Effect | DARK / Beast-Warrior | 3 | 1400 / 400 |
| 2 | Lunalight Black Sheep | Effect | DARK / Beast-Warrior | 2 | 100 / 600 |
| 3 | Ash Blossom & Joyous Spring | Tuner | FIRE / Zombie | 3 | 0 / 1800 |
| 2 | Lunalight Scarlet Tiger | Effect | DARK / Beast-Warrior | 5 | 1900 / 1500 |
| 2 | Nibiru, the Primal Being | Effect | LIGHT / Rock | 11 | 3000 / 600 |
| 3 | Lava Golem | Effect | FIRE / Fiend | 8 | 3000 / 2500 |
| 1 | Gameciel, the Sea Turtle Kaiju | Effect | WATER / Aqua | 8 | 2200 / 3000 |

**Spells (16)**

| Qty | Card | Type |
|---|---|---|
| 1 | Luna Light Perfume | **Normal Spell** |
| 3 | Lunalight Masquerade | **Continuous Spell** |
| 1 | Lunalight Fusion | **Normal Spell** |
| 3 | Fire Formation - Tenki | **Continuous Spell** |
| 1 | Foolish Burial | **Normal Spell** |
| 1 | Polymerization | **Normal Spell** |
| 3 | Heavy Polymerization | **Normal Spell** |
| 2 | Foolish Burial Goods | **Normal Spell** |
| 1 | Pot of Prosperity | **Normal Spell** |

**Traps (3)**

| Qty | Card | Type |
|---|---|---|
| 2 | Infinite Impermanence | **Normal Trap** |
| 1 | Lunalight Serenade Dance | **Continuous Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 2 | Lunalight Perfume Dancer | Fusion | DARK / Beast-Warrior | Lv 6 | 2000 / 1500 | 2 "Lunalight" monsters |
| 3 | Lunalight Leo Dancer | Fusion | DARK / Beast-Warrior | Lv 10 | 3500 / 3000 | "Lunalight Panther Dancer" + 2 "Lunalight" monsters |
| 1 | Lunalight Sabre Dancer | Fusion | DARK / Beast-Warrior | Lv 9 | 3000 / 2600 | 3 "Lunalight" monsters |
| 3 | Lunalight Liger Dancer | Fusion | DARK / Beast-Warrior | Lv 12 | 3800 / 3500 | "Lunalight Leo Dancer" + 3 "Lunalight" monsters |
| 1 | Guardian Chimera | Fusion | DARK / Beast | Lv 9 | 3300 / 3300 | 3 monsters with different names |
| 1 | Chaos Angel | Synchro | DARK / Fiend | Lv 10 | 3500 / 2800 | 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters |
| 1 | Brotherhood of the Fire Fist - Tiger King | Xyz | FIRE / Beast-Warrior | Rank 4 | 2200 / 1800 | 2 Level 4 Beast-Warrior monsters |
| 1 | Underworld Goddess of the Closed World | Link | LIGHT / Fiend | Link-5 | 3000 / — | 4+ Effect Monsters |
| 1 | S:P Little Knight | Link | DARK / Warrior | Link-2 | 1600 / — | 2 Effect Monsters |
| 1 | I:P Masquerena | Link | DARK / Cyberse | Link-2 | 800 / — | 2 non-Link Monsters |

---

## 5. Engine map

**Lunalight monsters** — Lunalight Gold Leo ×3, Lunalight Kaleido Chick ×2, Lunalight Yellow Marten ×1, Lunalight Silver Hound ×2, Lunalight Black Sheep ×2, Lunalight Scarlet Tiger ×2
: Searchers and "sent to GY by effect" triggers.

**Fusion spells & support** — Lunalight Fusion ×1, Polymerization ×1, Heavy Polymerization ×3, Lunalight Masquerade ×3, Luna Light Perfume ×1, Foolish Burial ×1, Foolish Burial Goods ×2, Lunalight Serenade Dance ×1, Pot of Prosperity ×1
: Fusion access, recursion and starters.

**Dancer chain** — Lunalight Perfume Dancer ×2, Lunalight Leo Dancer ×3, Lunalight Liger Dancer ×3, Lunalight Sabre Dancer ×1
: Lunalight Fusions.

**Fire Fist package** — Fire Formation - Tenki ×3, Brotherhood of the Fire Fist - Tiger King ×1
: Beast-Warrior support.

**Generic Extra Deck** — Guardian Chimera ×1, Chaos Angel ×1, Underworld Goddess of the Closed World ×1, S:P Little Knight ×1, I:P Masquerena ×1
: Toolbox.

**Going-second package** — Lava Golem ×3, Gameciel, the Sea Turtle Kaiju ×1
: Tribute removal for protected boards.

**Generic Main Deck staples** — Infinite Impermanence ×2, Ash Blossom & Joyous Spring ×3, Nibiru, the Primal Being ×2

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text._

### 6.1 Lunalight monsters

#### Lunalight Gold Leo — ×3

- Password **8379983** · Effect · DARK · Beast-Warrior · Level 4 · ATK 600 / DEF 1600 · TCG release 2025-07-03 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-07-03) — high fabrication risk, re-verify each session

> If this card is Normal or Special Summoned: You can add 1 "Lunalight" monster from your Deck to your hand, except "Lunalight Gold Leo", then discard 1 card. If a "Lunalight" monster(s) is sent to your GY, while this card is in your Monster Zone, even during the Damage Step: You can target 1 of them; add it to your hand. You can only use each effect of "Lunalight Gold Leo" once per turn.

**Notes:**
- On Summon: add a Lunalight monster, then discard 1. The discard happens on resolution, so a discarded Marten / Silver Hound / Scarlet Tiger / Kaleido is "sent to the GY by a card effect" and triggers. While on the field: recover a Lunalight sent to your GY (even during the Damage Step).

#### Lunalight Kaleido Chick — ×2

- Password **35618217** · Effect · DARK · Beast-Warrior · Level 4 · ATK 1400 / DEF 800 · TCG release 2017-10-19 · TCG F&L: **Unlimited**

> Once per turn: You can send 1 "Lunalight" monster from your Deck or Extra Deck to the GY; the name of this face-up card on the field can be treated as the sent monster's, if used as Fusion Material this turn. If this card is sent to the GY by a card effect: You can target 1 "Polymerization" in your GY; add it to your hand. You can only use this effect of "Lunalight Kaleido Chick" once per turn. If this card is banished: You can activate this effect; this turn, your opponent's cards and effects cannot be activated during the Battle Phase.

**Notes:**
- Name copy for Fusion material (see §1). Sent to GY by effect: recover Polymerization. Banished: opponent can't activate during the Battle Phase.

#### Lunalight Yellow Marten — ×1

- Password **50546208** · Effect · DARK · Beast-Warrior · Level 4 · ATK 800 / DEF 2000 · TCG release 2019-01-10 · TCG F&L: **Unlimited**

> If this card is in your hand or GY: You can target 1 "Lunalight" card you control, except "Lunalight Yellow Marten"; return it to the hand, and if you do, Special Summon this card in Defense Position, but banish this card when it leaves the field. If this card is sent to the GY by a card effect: You can add 1 "Lunalight" Spell/Trap from your Deck to your hand. You can only use each effect of "Lunalight Yellow Marten" once per turn.

**Notes:**
- Hand/GY: bounce another Lunalight card you control → Summon itself (banished when it leaves). Sent to GY by effect: add a Lunalight Spell/Trap (Lunalight Fusion, Masquerade; Luna Light Perfume — ruling, verify).

#### Lunalight Silver Hound — ×2

- Password **35763582** · Effect · DARK · Beast-Warrior · Level 3 · ATK 1400 / DEF 400 · TCG release 2025-07-03 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-07-03) — high fabrication risk, re-verify each session

> If this card is sent to the GY by card effect: You can Special Summon 1 "Lunalight" monster from your Deck, except "Lunalight Silver Hound", but you cannot Special Summon from the Extra Deck, except "Lunalight" monsters, while you control that face-up monster. When a Spell/Trap Card or effect is activated on the field (Quick Effect): You can banish this card and 1 "Lunalight" Fusion Monster from your GY; negate the activation. You can only use each effect of "Lunalight Silver Hound" once per turn.

**Notes:**
- Sent to GY by a card effect (Masquerade, Foolish Burial, Serenade Dance's hand send, Gold Leo's discard, or as material for a Fusion Summon by a card effect): Summon a Lunalight from Deck — Lunalight-only Extra Deck lock while that monster is face-up. Quick: banish itself + a Lunalight Fusion from GY → negate a Spell/Trap activation on the field.

#### Lunalight Black Sheep — ×2

- Password **11317977** · Effect · DARK · Beast-Warrior · Level 2 · ATK 100 / DEF 600 · TCG release 2016-05-05 · TCG F&L: **Unlimited**

> You can discard this card, then activate 1 of these effects;
> ● Add 1 "Lunalight" monster from your Graveyard to your hand, except "Lunalight Black Sheep".
> ● Add 1 "Polymerization" from your Deck to your hand.
> If this card is sent to the Graveyard as a Fusion Material for a Fusion Summon: You can add to your hand, 1 face-up "Lunalight" Pendulum Monster from your Extra Deck or 1 "Lunalight" monster from your Graveyard, except "Lunalight Black Sheep".

**Notes:**
- Discard: recover a Lunalight from GY or add Polymerization from Deck. As Fusion material: add a face-up Lunalight Pendulum from the Extra Deck or a Lunalight from GY.

#### Lunalight Scarlet Tiger — ×2

- Password **11876803** · Effect · DARK · Beast-Warrior · Level 5 · ATK 1900 / DEF 1500 · TCG release 2026-08-06 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-08-06) — high fabrication risk, re-verify each session

> If you activate a "Lunalight" monster's effect (except during the Damage Step): You can Special Summon this card from your hand, then if you activated this effect during the turn your opponent activated a card or effect, you can add 1 "Polymerization" from your Deck or GY to your hand. If this card is sent to the GY by card effect: You can Special Summon 1 "Lunalight" monster from your face-up Extra Deck or GY, except a Level 5 monster, but it cannot activate its effects. You can only use each effect of "Lunalight Scarlet Tiger" once per turn.

**Notes:**
- Level 5. Summons itself from hand when you activate a Lunalight monster effect (+ Polymerization if the opponent activated something that turn). Sent to GY by effect: revive a non-Level-5 Lunalight from face-up Extra Deck or GY (its effects can't be activated).

### 6.2 Fusion spells & support

#### Lunalight Fusion — ×1

- Password **87931906** · **Normal Spell** · TCG release 2019-01-10 · TCG F&L: **Unlimited**

> Fusion Summon 1 "Lunalight" Fusion Monster from your Extra Deck, using monsters from your hand or field as Fusion Material. If your opponent controls a monster that was Special Summoned from the Extra Deck, you can also use 1 "Lunalight" monster in your Deck or Extra Deck as Fusion Material. You can only activate 1 "Lunalight Fusion" per turn.

**Notes:**
- Hand/field materials; +1 Lunalight from Deck or Extra Deck if the opponent controls an Extra-Deck-Summoned monster.

#### Polymerization — ×1

- Password **24094653** · **Normal Spell** · TCG release 2002-03-08 · TCG F&L: **Unlimited**

> Fusion Summon 1 Fusion Monster from your Extra Deck, using monsters from your hand or field as Fusion Material.

**Standing notes (all decks):**
- Plain Normal Spell: Fusion Summon using monsters from your hand or field.

#### Heavy Polymerization — ×3

- Password **58570206** · **Normal Spell** · TCG release 2024-09-19 · TCG F&L: **Unlimited**

> Fusion Summon 1 Fusion Monster from your Extra Deck, using 3 or more monsters from your hand or field as material. You can also banish monsters from your Extra Deck as material, up to the number of monsters your opponent controls, but you lose LP equal to the total ATK of monsters banished this way, when the monster is Fusion Summoned.

**Notes:**
- Normal Spell; 3+ materials from hand/field; may also banish up to N monsters from the Extra Deck (N = monsters the opponent controls), losing LP equal to their total ATK. Generic — not Lunalight-only.

#### Lunalight Masquerade — ×3

- Password **2344618** · **Continuous Spell** · TCG release 2026-08-06 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2026-08-06) — high fabrication risk, re-verify each session

> During your Main Phase, if this card was activated this turn: You can send 1 "Lunalight" monster from your Deck to the GY. If you Fusion Summon a "Lunalight" monster: You can add 1 "Polymerization" from your GY or banishment to your hand, then you can discard 1 card, and if you do, once, if you Fusion Summon a "Lunalight" monster this turn, you can also banish monsters from your GY as material. You can only use each effect of "Lunalight Masquerade" once per turn.

**Notes:**
- Continuous Spell. The turn it is activated: send a Lunalight from Deck to GY (triggers Silver Hound / Marten / Kaleido / Scarlet Tiger). On a Lunalight Fusion Summon: recover Polymerization and optionally enable GY-banish materials once.

#### Luna Light Perfume — ×1

- Password **48444114** · **Normal Spell** · TCG release 2016-08-04 · TCG F&L: **Unlimited**

> Target 1 "Lunalight" monster in your GY; Special Summon it. You can banish this card from your GY, then discard 1 card; add 1 "Lunalight" monster from your Deck to your hand.

**Notes:**
- Revives a Lunalight from GY. GY: banish + discard → add a Lunalight monster.

#### Foolish Burial — ×1

- Password **81439173** · **Normal Spell** · TCG release 2007-10-24 · TCG F&L: **Limited**

> Send 1 monster from your Deck to the GY.

**Standing notes (all decks):**
- Sends any monster from Deck to GY — this counts as being sent "by a card effect". TCG: **Limited**.

#### Foolish Burial Goods — ×2
- Password **35726888** · **Normal Spell** · TCG release 2017-02-09 · TCG F&L: **Unlimited**

> Send 1 Spell/Trap from your Deck to the GY. You can only activate 1 "Foolish Burial Goods" per turn.

**Notes:**
- Sends **Lunalight Serenade Dance** from the Deck to the GY — a one-card start with Serenade (§8 Line B). It can also send Luna Light Perfume or Lunalight Masquerade if a hand needs them in the GY.

**Standing notes (all decks):**
- Normal Spell. Send 1 Spell/Trap from your Deck to the GY. 1 activation per turn. (OCG Semi-Limited — TCG Unlimited; do not import.)

#### Lunalight Serenade Dance — ×1
- Password **13935001** · **Continuous Trap** · TCG release 2019-01-10 · TCG F&L: **Unlimited**

> When a Fusion Monster(s) is Fusion Summoned to your field (except during the Damage Step): You can target 1 of those monsters; apply these effects in sequence.
> ● Special Summon 1 "Lunalight Token" (Beast-Warrior/DARK/Level 4/ATK 2000/DEF 2000) to your opponent's field.
> ● That target gains 500 ATK for each monster your opponent controls (even if this card leaves the field).
> During your Main Phase: You can banish this card from your GY; send 1 card from your hand to the GY, and if you do, Special Summon 1 "Lunalight" monster from your Deck. You can only use this effect of "Lunalight Serenade Dance" once per turn.

**Notes:**
- Main use is its GY effect: banish it during your Main Phase, **send 1 card from your hand to the GY** (an effect, so a Lunalight sent this way triggers Silver Hound, Marten or Scarlet Tiger), then **Special Summon any Lunalight from your Deck** — usually Gold Leo.
- Unlike Silver Hound, Serenade's Deck Summon carries **no Extra Deck lock**.
- Its face-up effect (Lunalight Token to their field, +500 ATK per opponent monster on a Fusion) is a bonus when drawn and Set.

#### Pot of Prosperity — ×1

- Password **84211599** · **Normal Spell** · TCG release 2021-02-04 · TCG F&L: **Limited**

> Banish 3 or 6 cards of your choice from your Extra Deck, face-down; for the rest of this turn after this card resolves, any damage your opponent takes is halved, also excavate cards from the top of your Deck equal to the number of cards banished, add 1 excavated card to your hand, place the rest on the bottom of your Deck in any order. You can only activate 1 "Pot of Prosperity" per turn. You cannot draw cards by card effects the turn you activate this card.

**Notes:**
- Digs 3 or 6 deep for a starter. **Choose** the Extra Deck cards it banishes: keep at least one Leo Dancer for Kaleido Chick / Heavy Polymerization and all three Liger Dancers; Sabre Dancer, Tiger King and the Links are the safest to banish.
- No card draws for the rest of that turn (the deck has none to lose).

**Standing notes (all decks):**
- Banish 3 or 6 from the Extra Deck face-down; excavate that many, add 1. **You cannot draw by card effects the rest of that turn**; opponent's damage halved. Does not forbid Special Summons. TCG: **Limited**.

### 6.3 Dancer chain

#### Lunalight Perfume Dancer — ×2

- Password **81196066** · Fusion · DARK · Beast-Warrior · Level 6 · ATK 2000 / DEF 1500 · TCG release 2025-07-03 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-07-03) — high fabrication risk, re-verify each session

> 2 "Lunalight" monsters
> If this card is Fusion Summoned: You can add 1 "Luna Light Perfume" from your Deck to your hand. You can target 1 other "Lunalight" card you control; return it to the hand/Extra Deck, then you can Special Summon 1 "Lunalight" monster from your hand. You can banish this card from your GY; this turn, all monsters your opponent controls lose ATK equal to their original DEF. You can only use each effect of "Lunalight Perfume Dancer" once per turn.

#### Lunalight Leo Dancer — ×3

- Password **24550676** · Fusion · DARK · Beast-Warrior · Level 10 · ATK 3500 / DEF 3000 · TCG release 2016-05-05 · TCG F&L: **Unlimited**

> "Lunalight Panther Dancer" + 2 "Lunalight" monsters
> Must be Fusion Summoned with the above Fusion Materials. Your opponent cannot target this card with card effects, also it cannot be destroyed by your opponent's card effects. This card can make a second attack during each Battle Phase. Once per turn, at the end of the Damage Step, if this card attacked a monster: You can destroy all Special Summoned monsters your opponent controls.

**Notes:**
- **Cannot be Fusion Summoned in this build** (it needs "Lunalight Panther Dancer", not in this build). Three copies are run as Kaleido Chick's name donor for Liger Dancer, as Extra Deck material for Heavy Polymerization / Lunalight Fusion, and as the Lunalight monster Liger Dancer sends from the Extra Deck for its effect.

#### Lunalight Liger Dancer — ×3

- Password **54701958** · Fusion · DARK · Beast-Warrior · Level 12 · ATK 3800 / DEF 3500 · TCG release 2025-07-03 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-07-03) — high fabrication risk, re-verify each session

> "Lunalight Leo Dancer" + 3 "Lunalight" monsters
> Must be Fusion Summoned with the above Fusion Materials. Unaffected by card effects, except "Lunalight" cards. Can make a second attack during each Battle Phase. Once per turn (Quick Effect): You can send 1 "Lunalight" monster from your Extra Deck to the GY; destroy all your opponent's Special Summoned monsters.

**Notes:**
- "Lunalight Leo Dancer" + 3 Lunalight. Unaffected by non-Lunalight card effects; Quick Effect: send a Lunalight from the Extra Deck → destroy all opponent's Special Summoned monsters.

#### Lunalight Sabre Dancer — ×1

- Password **88753594** · Fusion · DARK · Beast-Warrior · Level 9 · ATK 3000 / DEF 2600 · TCG release 2019-01-10 · TCG F&L: **Unlimited**

> 3 "Lunalight" monsters
> Must be Fusion Summoned. Gains 200 ATK for each Beast-Warrior monster that is banished or in the GYs. Your opponent cannot target this card with card effects. During your Main Phase, except the turn this card was sent to the GY: You can banish this card from your GY, then target 1 Fusion Monster you control; it gains 3000 ATK until the end of this turn. You can only use this effect of "Lunalight Sabre Dancer" once per turn.

### 6.4 Fire Fist package

#### Fire Formation - Tenki — ×3

- Password **57103969** · **Continuous Spell** · TCG release 2013-01-25 · TCG F&L: **Unlimited**

> When this card is activated: You can add 1 Level 4 or lower Beast-Warrior monster from your Deck to your hand. All Beast-Warrior monsters you control gain 100 ATK. You can only activate 1 "Fire Formation - Tenki" per turn.

**Notes:**
- On activation add a Level 4 or lower Beast-Warrior: every Lunalight Main Deck monster except Scarlet Tiger (Level 5+). Beast-Warriors +100 ATK.

#### Brotherhood of the Fire Fist - Tiger King — ×1

- Password **96381979** · Xyz · FIRE · Beast-Warrior · Rank 4 · ATK 2200 / DEF 1800 · TCG release 2013-01-25 · TCG F&L: **Unlimited**

> 2 Level 4 Beast-Warrior monsters
> When this card is Xyz Summoned: You can Set 1 "Fire Formation" Spell/Trap directly from your Deck. Once per turn: You can detach 1 material from this card; negate the effects of all face-up Effect Monsters currently on the field, except Beast-Warriors, until the end of your opponent's turn. When this card is sent from the field to the GY: You can send 3 "Fire Formation" Spells/Traps you control to the GY; Special Summon 2 Level 4 or lower Beast-Warrior monsters with the same ATK from your Deck, in face-up Defense Position.

**Notes:**
- Rank 4: 2 Level 4 Beast-Warriors (two different Lunalights). On Xyz Summon: Set a "Fire Formation" Spell/Trap (Tenki). Detach: negate every non-Beast-Warrior Effect Monster on the field until the end of the opponent's turn.

### 6.5 Generic Extra Deck

#### Guardian Chimera — ×1

- Password **11321089** · Fusion · DARK · Beast · Level 9 · ATK 3300 / DEF 3300 · TCG release 2022-02-10 · TCG F&L: **Unlimited**

> 3 monsters with different names
> Must first be Fusion Summoned using only Fusion Materials from your hand and field, with at least 1 monster from each. If this card is Fusion Summoned by a Spell Card or effect: You can draw cards equal to the number of cards used as material from the hand, and if you do, destroy cards your opponent controls equal to the number of cards used as material from the field. You can only use this effect of "Guardian Chimera" once per turn. While "Polymerization" is in your GY, your opponent cannot target this card with card effects.

**Notes:**
- 3 monsters with different names, at least 1 from hand and 1 from field; Fusion Summoned by a Spell → draw per hand material and destroy per field material.

#### Chaos Angel — ×1

- Password **22850702** · Synchro · DARK · Fiend · Level 10 · ATK 3500 / DEF 2800 · TCG release 2023-05-04 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters
> For this card's Synchro Summon, you can treat 1 LIGHT or DARK monster you control as a Tuner. If this card is Special Summoned: You can target 1 card on the field; banish it. This card gains these effects based on the original Attributes of materials used for its Synchro Summon.
> ● LIGHT: Synchro Monsters you control are unaffected by monster effects activated by your opponent.
> ● DARK: Monsters you control cannot be destroyed by battle.

**Standing notes (all decks):**
- DARK / **Fiend** / Synchro Level 10 / 3500 / 2800. 1 Tuner + 1+ non-Tuner LIGHT or DARK monsters; you may treat 1 LIGHT or DARK monster you control as a Tuner for its Synchro Summon. On Special Summon banish 1 card on the field. Gains protections from the original Attributes of its materials (LIGHT: your Synchros unaffected by opponent's activated monster effects; DARK: your monsters can't be destroyed by battle).

#### Underworld Goddess of the Closed World — ×1

- Password **98127546** · Link · LIGHT · Fiend · Link-5 · ATK 3000 · Arrows: Top, Top-Right, Right, Bottom, Bottom-Right · TCG release 2021-02-04 · TCG F&L: **Unlimited**

> 4+ Effect Monsters
> You can also use 1 monster your opponent controls as material to Link Summon this card. If this card is Link Summoned: You can negate the effects of all face-up monsters your opponent currently controls. This Link Summoned card is unaffected by your opponent's activated effects, unless they target this card. Once per turn, when your opponent activates a card or effect that Special Summons a monster(s) from the GY (Quick Effect): You can negate the activation.

**Standing notes (all decks):**
- LIGHT / Fiend / Link-5 / ATK 3000; 4+ Effect Monsters and may use 1 of the opponent's monsters. On Link Summon negates **all** face-up monsters the opponent currently controls; unaffected by the opponent's activated effects unless they target it; negates GY-based Special Summon activations once per turn (no Tribute cost).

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

### 6.6 Going-second package

#### Lava Golem — ×3

- Password **102380** · Effect · FIRE · Fiend · Level 8 · ATK 3000 / DEF 2500 · TCG release 2003-07-18 · TCG F&L: **Unlimited**

> Cannot be Normal Summoned/Set. Must first be Special Summoned (from your hand) to your opponent's field by Tributing 2 monsters they control. You cannot Normal Summon/Set the turn you Special Summon this card. Once per turn, during your Standby Phase: Take 1000 damage.

**Notes:**
- New in v9.0. Going second: Tribute 2 of their monsters (no targeting, no destruction) and give them a 3000 ATK Lava Golem.
- The damage belongs to whoever **controls** it: on their field it is **their** Standby Phase and **they** take 1000.
- **No Normal Summon or Set for you that turn**, so Gold Leo can't be Normal Summoned. Start with Foolish Burial Goods → Serenade Dance (Special Summons Gold Leo from the Deck), Masquerade or Foolish Burial instead.
- Liger Dancer's Quick Effect destroys all their Special Summoned monsters — Lava Golem included. Liger (3800) also beats it in battle.
- You still own it: if it is destroyed or sent to the GY it goes to **your** GY.

#### Gameciel, the Sea Turtle Kaiju — ×1
- Password **55063751** · Effect · WATER · Aqua · Level 8 · ATK 2200 / DEF 3000 · TCG release 2015-11-05 · TCG F&L: **Unlimited**

> You can Special Summon this card (from your hand) to your opponent's field in Attack Position, by Tributing 1 monster they control. If your opponent controls a "Kaiju" monster, you can Special Summon this card (from your hand) in Attack Position. You can only control 1 "Kaiju" monster. When your opponent activates a card or effect, except "Gameciel, the Sea Turtle Kaiju" (Quick Effect): You can remove 2 Kaiju Counters from anywhere on the field; negate the activation, and if you do, banish that card.

**Notes:**
- Tribute 1 of their monsters to Summon it to **their** field — removes a monster that can't be targeted or destroyed.
- Liger Dancer's Quick Effect destroys all their Special Summoned monsters, Gameciel included, so it doesn't stay as a blocker.

**Standing notes (all decks):**
- WATER / Aqua / Level 8 / 2200 / 3000. Summon to the opponent's field by Tributing 1 monster they control, or to your field if they control a Kaiju. You can only control 1 Kaiju. Its negate needs 2 Kaiju Counters (none are placed by this deck).

### 6.7 Generic Main Deck staples

#### Infinite Impermanence — ×2

- Password **10045474** · **Normal Trap** · TCG release 2018-05-03 · TCG F&L: **Unlimited**

> Target 1 face-up monster your opponent controls; negate its effects (until the end of this turn), then, if this card was Set before activation and is on the field at resolution, for the rest of this turn all other Spell/Trap effects in this column are negated. If you control no cards, you can activate this card from your hand.

**Standing notes (all decks):**
- Negates a face-up opponent monster's effects until end of turn. Hand activation only if you control **no cards**.
- Column lock applies only if it was **Set before activation AND is still on the field when it resolves** — hand activation never gives the lock, and the lock also negates **your own** Spell/Trap effects in that column. No ATK/DEF clause, no banish clause (both are common fabrications).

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

> During the Main Phase, if your opponent Normal or Special Summoned 5 or more monsters this turn (Quick Effect): You can Tribute as many face-up monsters on the field as possible, and if you do, Special Summon this card from your hand, then Special Summon 1 "Primal Being Token" (Rock/LIGHT/Level 11/ATK ?/DEF ?) to your opponent's field. (this Token's ATK/DEF become the combined original ATK/DEF of the Tributed monsters). You can only use this effect of "Nibiru, the Primal Being" once per turn.

**Standing notes (all decks):**
- Needs the opponent to have Normal/Special Summoned 5+ monsters this turn, during the Main Phase. Tributes **as many face-up monsters on the field as possible — yours included**, then gives the opponent a Primal Being Token. LIGHT / Rock / Level 11 / 3000 / 600.

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **"Sent to the GY by a card effect" triggers** (Marten, Silver Hound, Kaleido, Scarlet Tiger) fire off Serenade Dance's hand send, Masquerade, Foolish Burial, Gold Leo's resolution discard and Fusion Summons performed by a card effect (Lunalight Fusion, Polymerization, Heavy Polymerization).
- **Silver Hound → Deck Summon** carries the Lunalight-only Extra Deck lock; **Serenade Dance → Deck Summon** does not.
- **Costs don't trigger:** Kaleido Chick's send is a cost, so it doesn't fire the "by a card effect" triggers.
- **Lava Golem costs your Normal Summon** that turn; Gameciel and Lava Golem can both be Summoned in the same turn (only Gameciel is a Kaiju).
- **Kaleido / Heavy Poly / Lunalight Fusion** each bypass a step of the Dancer chain (§1).
- **Chaos Angel:** 1 Tuner + 1+ LIGHT/DARK non-Tuners, and you may treat 1 LIGHT/DARK monster as the Tuner — Perfume Dancer (6) + Gold Leo (4) = 10.

### Additional facts (synced from the visual guide, 2026-11-17)

- **Lunalight Serenade Dance works from the GY.** Foolish Burial Goods sends it; banish it in your Main Phase to send a card from your hand and Summon a Lunalight from your Deck. Unlike Silver Hound, it puts no lock on your Extra Deck.

---

## 8. Game plans & sample lines

### Game plan (from the visual guide)

**One-line pitch:** A Fusion deck of Beast-Warriors that want to be **sent to the GY by card effects**: each one does something when that happens, and Fusion Summoning is the easiest way to do it. The boss, **Liger Dancer**, normally sits at the top of a long Fusion chain. **Kaleido Chick** skips the chain by pretending to be the Leo Dancer you send from the Extra Deck.

**Going first:** Gold Leo finds Silver Hound, Silver Hound brings Kaleido Chick from the Deck, and Polymerization makes **Liger Dancer** on turn one. Masquerade or Foolish Burial start the same chain by sending Silver Hound from the Deck; Foolish Burial Goods → Serenade Dance Summons Gold Leo directly.

**Going second:** Lava Golem Tributes 2 of their monsters and Gameciel 1 more, so protected monsters leave without being targeted or destroyed. Then the same Fusion, used to attack. Liger Dancer attacks twice and, as a Quick Effect, destroys every Special Summoned monster they control. Heavy Polymerization ×3 can banish Leo Dancer from your Extra Deck as material when they have monsters out.

**How it wins:** Liger Dancer: 3800 ATK, two attacks, unaffected by every card that isn't a Lunalight. Up to three of them.

**Best opening cards:**

- **Lunalight Gold Leo** ×3 — Normal Summon it to add any Lunalight and discard a card. Discard Silver Hound and the combo starts.
- **Foolish Burial Goods** ×2 — Sends Lunalight Serenade Dance to the GY. Banish Serenade to send a card from your hand and Summon Gold Leo from the Deck, with no Extra Deck lock.
- **Lunalight Masquerade** ×3 — Sends a Lunalight from Deck to GY when activated (Silver Hound), and returns Polymerization after you Fusion Summon.
- **Fire Formation - Tenki** ×3 — Adds Gold Leo, or any Level 4 or lower Beast-Warrior.
- **Lunalight Kaleido Chick** ×2 — Sends Leo Dancer from the Extra Deck and counts as it, so Polymerization makes Liger Dancer.

**What stops the plan:**

- **"Sent to the GY by a card effect."** Being discarded by Gold Leo's effect or used as Fusion Material counts. Being discarded as a **cost** (Black Sheep's own effect) does not.
- **Silver Hound's lock.** While the monster it Summoned stays face-up, only Lunalight monsters can come from your Extra Deck. Guardian Chimera, Chaos Angel, Tiger King and the Links wait until it is gone.
- **Ash Blossom on Gold Leo.** It stops the search and the discard. Keep Masquerade, Tenki, Foolish Burial Goods or Foolish Burial as a second way to start; Pot of Prosperity digs for one.

_Updated 2026-11-17: synced with the site's visual guide for the 2026-11-17 list. Lines re-checked against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested — practise them before relying on them._

### Line A — Gold Leo into Liger Dancer

**What this combo is about:** Liger Dancer normally needs four Fusions in a row. Kaleido Chick replaces three of them: she sends Leo Dancer from the Extra Deck to the GY and counts as Leo Dancer herself. Gold Leo finds Silver Hound and discards it, Silver Hound brings Kaleido from the Deck, and Polymerization fuses four Lunalights at once.

**Starting hand:** Lunalight Gold Leo, Polymerization, Lunalight Black Sheep · **Normal Summon:** Lunalight Gold Leo

1. **Normal Summon Gold Leo.** It adds Silver Hound, then you discard Silver Hound.
2. Silver Hound was sent to the GY by an effect: **Special Summon Kaleido Chick** from your Deck. Gold Leo returns Silver Hound to your hand.
3. Kaleido Chick's effect: **send Leo Dancer** from your Extra Deck to the GY. Kaleido now counts as Leo Dancer for a Fusion.
4. **Activate Polymerization**: Fusion Summon **Liger Dancer** using Kaleido (as Leo Dancer) + Gold Leo + Silver Hound + Black Sheep.
5. Kaleido Chick returns Polymerization to your hand. Black Sheep, used as material, **adds Gold Leo** from your GY.

**End board:** Liger Dancer (3800 ATK), unaffected by every card that isn't a Lunalight, with Polymerization and Gold Leo back in hand. On either turn it sends a Lunalight from your Extra Deck to destroy all their Special Summoned monsters. Silver Hound in the GY can banish itself and Leo Dancer to negate a Spell or Trap.

**Key rules:**

- Each Lunalight effect is once per turn by name. The Silver Hound that returned to your hand can't Summon from the Deck again this turn.
- While Kaleido Chick is face-up, only Lunalight monsters can come from the Extra Deck. Liger Dancer is one.
- Liger Dancer's Quick Effect sends a Lunalight from your Extra Deck: the other Leo Dancers are there for it.

### Line B — Foolish Burial Goods into Perfume Dancer

**What this combo is about:** For hands without Gold Leo. Foolish Burial Goods sends Lunalight Serenade Dance to the GY; banishing Serenade sends a card from your hand and Summons Gold Leo from the Deck, with no Extra Deck lock. Gold Leo finds Yellow Marten and discards it, Marten finds Lunalight Fusion, and Gold Leo takes Marten back. Gold Leo + Marten make Perfume Dancer, and your Normal Summon is still unused.

**Starting hand:** Foolish Burial Goods · **Normal Summon:** not needed

1. Activate Foolish Burial Goods: **send Lunalight Serenade Dance** from your Deck to the GY.
2. Banish Serenade Dance from your GY: **send 1 card from your hand** to the GY, then **Special Summon Gold Leo** from your Deck. (If the card you send is Silver Hound, it triggers too — but its Summon brings the Lunalight-only Extra Deck lock.)
3. Gold Leo was Summoned: **add Yellow Marten**, then discard Marten.
4. Marten was sent by an effect: **add Lunalight Fusion**. Gold Leo returns Marten from your GY to your hand.
5. **Activate Lunalight Fusion**: Fusion Summon **Perfume Dancer** using Gold Leo (field) + Marten (hand).
6. Perfume Dancer was Fusion Summoned: **add Luna Light Perfume**.

**End board:** Perfume Dancer on the field, Luna Light Perfume in hand, and your Normal Summon free for a Gold Leo or Kaleido Chick. No Extra Deck lock, so Chaos Angel, Guardian Chimera and the Links stay available.

**Key rules:**

- Lunalight Masquerade or Foolish Burial (send Silver Hound) starts the same line, but Silver Hound's Summon locks your Extra Deck to Lunalight monsters while Gold Leo is face-up.
- Serenade Dance's GY effect is once per turn and only in your Main Phase.
- Pot of Prosperity can dig for Foolish Burial Goods when the hand has no other starter.
- Going second with Lava Golem: this is the line to use, because it needs no Normal Summon.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Lunalight Silver Hound | If this card is sent to the GY by card effect: You can Special Summon 1 "Lunalight" monster from your Deck, except "Lunalight Silver Hound", but you cannot Special Summon from the Extra Deck, except "Lunalight" monsters, while you control that face-up monster. |
| Lunalight Scarlet Tiger | If this card is sent to the GY by card effect: You can Special Summon 1 "Lunalight" monster from your face-up Extra Deck or GY, except a Level 5 monster, but it cannot activate its effects. |
| Lava Golem | You cannot Normal Summon/Set the turn you Special Summon this card. |
| Pot of Prosperity | You cannot draw cards by card effects the turn you activate this card. |
| S:P Little Knight | 2 Effect Monsters
 If this card is Link Summoned using a Fusion, Synchro, Xyz, or Link Monster as material: You can target 1 card on the field or in either GY; banish it, also your monsters cannot attack directly this turn. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 55 cards in this build. **String matching only** — §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "Lunalight" | Lunalight Gold Leo, Lunalight Kaleido Chick, Lunalight Yellow Marten, Lunalight Silver Hound, Lunalight Black Sheep, Lunalight Scarlet Tiger, Luna Light Perfume, Lunalight Masquerade, Lunalight Fusion, Lunalight Serenade Dance, Lunalight Perfume Dancer, Lunalight Leo Dancer, Lunalight Sabre Dancer, Lunalight Liger Dancer | name-string match — 26 copies across 13 cards: Lunalight Gold Leo, Lunalight Kaleido Chick, Lunalight Yellow Marten, Lunalight Silver Hound, Lunalight Black Sheep, Lunalight Scarlet Tiger, Lunalight Masquerade, Lunalight Fusion … (+5 more) |
| "Polymerization" | Lunalight Kaleido Chick, Lunalight Black Sheep, Lunalight Scarlet Tiger, Lunalight Masquerade, Guardian Chimera | live — exact card: Polymerization ×1 |
| "Primal Being Token" | Nibiru, the Primal Being | **NOT IN THIS BUILD — possible dead text (verify)** |
| "Kaiju" | Gameciel, the Sea Turtle Kaiju | name-string match — 1 copies across 1 cards: Gameciel, the Sea Turtle Kaiju |
| "Lunalight Token" | Lunalight Serenade Dance | **NOT IN THIS BUILD — possible dead text (verify)** |
| "Luna Light Perfume" | Lunalight Perfume Dancer | live — exact card: Luna Light Perfume ×1 |
| "Lunalight Panther Dancer" | Lunalight Leo Dancer | **NOT IN THIS BUILD — possible dead text (verify)** |
| "Lunalight Leo Dancer" | Lunalight Liger Dancer | live — exact card: Lunalight Leo Dancer ×3 |
| "Fire Formation" | Brotherhood of the Fire Fist - Tiger King | name-string match — 3 copies across 1 cards: Fire Formation - Tenki |

---

## 11. Strengths

- Liger Dancer clears Special Summoned boards.
- Many "sent to GY" triggers give resilience.
- 14 one-card starters plus Pot of Prosperity, and three Heavy Polymerization going second.
- A going-second package (Lava Golem ×3, Gameciel, Nibiru ×2): six board breakers, 65.0% to see one in 6 cards.
- Up to three Liger Dancers; each destroys all the opponent's Special Summoned monsters as a Quick Effect.

## 12. Weaknesses

- Silver Hound lock blocks the generic Extra Deck.
- Leo Dancer cannot be Summoned; Liger Dancer depends on Kaleido Chick (or Heavy Polymerization / Lunalight Fusion using Leo Dancer from the Extra Deck).
- Interaction is 11 pieces (87.6% in 6 cards). Lava Golem ×3 is dead going first and costs your Normal Summon going second.
- No current top-tier engine fits a Lunalight Fusion deck.

## 13. Matchup notes

- Extra-Deck combo: Liger Dancer wipes, Lunalight Fusion's Deck/Extra Deck material clause.
- Spell/Trap control: Silver Hound negate, Kaleido banish clause in Battle Phase.

---

## 14. Common AI misconceptions — master list

1. Tri-Brigade Fraktall is in this build — FALSE: cut in v8.0 (see §17).
2. Heavy Polymerization is a Lunalight card — FALSE (generic).
3. Lunalight Tiger / Wolf are in this build — FALSE: cut in v8.0.
4. Leo Dancer can be Fusion Summoned here — FALSE: it needs "Lunalight Panther Dancer", which is not in this build.
5. Kaleido Chick's send triggers Silver Hound — FALSE: it is a cost, not an effect.
6. Any card in the §17 registry (Fraktall, Emerald Bird, Wolf, Tiger, Effect Veiler, Cat Dancer, Panther Dancer, Mulcharmy Fuwalos, Mulcharmy Purulia, Forbidden Droplet) is in this build — FALSE. (Foolish Burial Goods and Serenade Dance returned in v8.0.)
7. Serenade Dance's Deck Summon locks the Extra Deck like Silver Hound — FALSE: it has no lock.
8. Lava Golem burns you 1000 every turn — FALSE: its controller takes the damage during their own Standby Phase; on the opponent's field that is the opponent.

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Lunalight Gold Leo | 3 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Kaleido Chick | 2 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Yellow Marten | 1 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Silver Hound | 2 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Black Sheep | 2 | Unlimited | 3 | ✅ | Unlimited |
| Ash Blossom & Joyous Spring | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Lunalight Scarlet Tiger | 2 | Unlimited | 3 | ✅ | Unlimited |
| Nibiru, the Primal Being | 2 | Unlimited | 3 | ✅ | Unlimited |
| Lava Golem | 3 | Unlimited | 3 | ✅ | Unlimited |
| Luna Light Perfume | 1 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Masquerade | 3 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Fusion | 1 | Unlimited | 3 | ✅ | Unlimited |
| Fire Formation - Tenki | 3 | Unlimited | 3 | ✅ | Unlimited |
| Foolish Burial | 1 | **Limited** | 1 | ✅ | Limited |
| Polymerization | 1 | Unlimited | 3 | ✅ | Unlimited |
| Heavy Polymerization | 3 | Unlimited | 3 | ✅ | Unlimited |
| Infinite Impermanence | 2 | Unlimited | 3 | ✅ | Unlimited |
| Gameciel, the Sea Turtle Kaiju | 1 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Serenade Dance | 1 | Unlimited | 3 | ✅ | Unlimited |
| Foolish Burial Goods | 2 | Unlimited | 3 | ✅ | Semi-Limited |
| Pot of Prosperity | 1 | **Limited** | 1 | ✅ | Limited |
| Lunalight Perfume Dancer | 2 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Leo Dancer | 3 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Sabre Dancer | 1 | Unlimited | 3 | ✅ | Unlimited |
| Lunalight Liger Dancer | 3 | Unlimited | 3 | ✅ | Unlimited |
| Guardian Chimera | 1 | Unlimited | 3 | ✅ | Unlimited |
| Chaos Angel | 1 | Unlimited | 3 | ✅ | Unlimited |
| Brotherhood of the Fire Fist - Tiger King | 1 | Unlimited | 3 | ✅ | Unlimited |
| Underworld Goddess of the Closed World | 1 | Unlimited | 3 | ✅ | Unlimited |
| S:P Little Knight | 1 | Unlimited | 3 | ✅ | Limited |
| I:P Masquerena | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Lunalight Gold Leo | 8379983 | Effect | DARK | Beast-Warrior | 4 | 600 | 1600 |
| Lunalight Kaleido Chick | 35618217 | Effect | DARK | Beast-Warrior | 4 | 1400 | 800 |
| Lunalight Yellow Marten | 50546208 | Effect | DARK | Beast-Warrior | 4 | 800 | 2000 |
| Lunalight Silver Hound | 35763582 | Effect | DARK | Beast-Warrior | 3 | 1400 | 400 |
| Lunalight Black Sheep | 11317977 | Effect | DARK | Beast-Warrior | 2 | 100 | 600 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner | FIRE | Zombie | 3 | 0 | 1800 |
| Lunalight Scarlet Tiger | 11876803 | Effect | DARK | Beast-Warrior | 5 | 1900 | 1500 |
| Nibiru, the Primal Being | 27204311 | Effect | LIGHT | Rock | 11 | 3000 | 600 |
| Lava Golem | 102380 | Effect | FIRE | Fiend | 8 | 3000 | 2500 |
| Gameciel, the Sea Turtle Kaiju | 55063751 | Effect | WATER | Aqua | 8 | 2200 | 3000 |
| Lunalight Perfume Dancer | 81196066 | Fusion | DARK | Beast-Warrior | 6 | 2000 | 1500 |
| Lunalight Leo Dancer | 24550676 | Fusion | DARK | Beast-Warrior | 10 | 3500 | 3000 |
| Lunalight Sabre Dancer | 88753594 | Fusion | DARK | Beast-Warrior | 9 | 3000 | 2600 |
| Lunalight Liger Dancer | 54701958 | Fusion | DARK | Beast-Warrior | 12 | 3800 | 3500 |
| Guardian Chimera | 11321089 | Fusion | DARK | Beast | 9 | 3300 | 3300 |
| Chaos Angel | 22850702 | Synchro | DARK | Fiend | 10 | 3500 | 2800 |
| Brotherhood of the Fire Fist - Tiger King | 96381979 | Xyz | FIRE | Beast-Warrior | Rank 4 | 2200 | 1800 |
| Underworld Goddess of the Closed World | 98127546 | Link | LIGHT | Fiend | Link-5 | 3000 | — |
| S:P Little Knight | 29301450 | Link | DARK | Warrior | Link-2 | 1600 | — |
| I:P Masquerena | 65741786 | Link | DARK | Cyberse | Link-2 | 800 | — |

| Spell / Trap | Password | Type |
|---|---|---|
| Luna Light Perfume | 48444114 | Normal Spell |
| Lunalight Masquerade | 2344618 | Continuous Spell |
| Lunalight Fusion | 87931906 | Normal Spell |
| Fire Formation - Tenki | 57103969 | Continuous Spell |
| Foolish Burial | 81439173 | Normal Spell |
| Polymerization | 24094653 | Normal Spell |
| Heavy Polymerization | 58570206 | Normal Spell |
| Infinite Impermanence | 10045474 | Normal Trap |
| Lunalight Serenade Dance | 13935001 | Continuous Trap |
| Foolish Burial Goods | 35726888 | Normal Spell |
| Pot of Prosperity | 84211599 | Normal Spell |

---

## 17. NOT IN THIS BUILD registry

Cards that were in earlier versions of this deck. **None of them is in the current list**; never assume a copy is run. Their card text is not kept here: if one returns, pull it fresh from the API.

| Card | Was | Cut in | Note |
|---|---|---|---|
| Ghost Belle & Haunted Mansion | ×1, Main | v6.0 | Hand-trap slot. |
| Mulcharmy Fuwalos | ×2, Main | v6.0 | Hand-trap slot. |
| Droll & Lock Bird | ×1, Main | v7.0 | TCG Limited. |
| Lunalight Cat Dancer | ×1, Extra | v7.0 | Became the third Liger Dancer. |
| Lunalight Panther Dancer | ×1, Extra | v7.0 | Became the third Leo Dancer. Without it Leo Dancer cannot be Fusion Summoned; Leo Dancer stays as Kaleido Chick's name donor and as Extra Deck material. |
| Tri-Brigade Fraktall | ×3, Main | v8.0 | Its Link effect was dead here; Foolish Burial Goods → Serenade Dance replaces it as a starter without the Silver Hound Extra Deck lock. |
| Lunalight Emerald Bird | ×1, Main | v8.0 | Cut for going-second cards. |
| Lunalight Wolf, Lunalight Tiger | ×1 each, Main | v8.0 | The two Pendulums with the least to do. |
| Effect Veiler | ×1, Main | v8.0 | Cut for a third Fire Formation - Tenki (owner choice). |
| Mulcharmy Fuwalos | — | v8.0 | Not owned at 3; Mulcharmy Purulia ×2 filled the role until v9.0. |
| Mulcharmy Purulia | ×2, Main | v9.0 | Replaced by Lava Golem (owner choice, 2026-12-13). Password 84192580. |
| Forbidden Droplet | ×1, Main | v9.0 | Replaced by Lava Golem / a second Nibiru. Password 24299458. |

---

## 18. AI error log (this deck lineage)

_No fabrications caught in this build. All card data came from the bulk API pull — nothing was typed from memory._

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 9.0 | 2026-12-13 | Mulcharmy Purulia 2→0; Forbidden Droplet 1→0; Infinite Impermanence 3→2; Lava Golem 0→3; Nibiru 1→2. Extra Deck unchanged. Lines unchanged (Line B noted as the Lava Golem line). |
| 8.0 | 2026-11-17 | Tri-Brigade Fraktall 3→0; Emerald Bird 1→0; Lunalight Wolf 1→0; Lunalight Tiger 1→0; Scarlet Tiger 3→2; Effect Veiler 1→0; Foolish Burial Goods 0→2; Lunalight Serenade Dance 0→1; Pot of Prosperity 0→1; Mulcharmy Purulia 0→2; Gameciel 0→1; Forbidden Droplet 0→1. Extra Deck unchanged. Line B rebuilt around Foolish Burial Goods → Serenade Dance. |
| 7.0 | 2026-11-15 | Fire Formation - Tenki 2→3; Tri-Brigade Fraktall 2→3; Lunalight Masquerade 2→3; Lunalight Scarlet Tiger 2→3; Heavy Polymerization 2→3; Ash Blossom 2→3; Foolish Burial Goods ×2, Lunalight Serenade Dance, Droll & Lock Bird cut; Black Sheep 3→2; Effect Veiler 2→1. Extra: Cat Dancer, Panther Dancer cut; Liger Dancer 2→3; Leo Dancer 2→3. |
| — | 2026-11-17 | Clean-up: removed cut-card leftovers and old version notes; §8 rebuilt to match the site's visual guide; §17 condensed. Decklist unchanged. |

_Earlier versions:_ v6.0 (2026-11-11), v5.0 (2026-10-26) and v4.0 (2026-10-20) tuned hand-trap and Fusion-spell counts; v5.0 was the first full regeneration from the bulk card pull.

_Content refresh 2026-11-17 (no list change, version unchanged): §8 game plan and sample lines, §7 additional facts, §11 strengths and §12 weaknesses synced with the site's visual guide for the 2026-11-17 list; stale references to cut cards removed. Header decklist date corrected to 2026-11-17; title no longer says Tri-Brigade (cut in v8.0); §7 no longer mentions Lunalight Wolf._

---

