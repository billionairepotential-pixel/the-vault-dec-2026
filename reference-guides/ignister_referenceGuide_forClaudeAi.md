# @Ignister (A.I.) Cyberse — AI-Consumable Reference Guide (v3.0)

| Field | Value |
|---|---|
| Version | **3.0** |
| Decklist date | 2026-11-17 (owner-approved changes to the 2026-11-11 list — **authoritative over any other source**) |
| Format | TCG Advanced |
| Card data | YGOPRODeck card database API (`db.ygoprodeck.com/api/v7/cardinfo.php`), raw JSON pulled 2026-10-26 for every card in this list; line-by-line SHA-256 check against the source confirmed no transcription drift. YGOPRODeck carries Konami's official TCG English text. If anything here is ever in doubt, re-pull by **password** and confirm on db.yugioh-card.com (Konami, canonical). Cards added in v2.0 () were pulled from the same API on 2026-11-11 or carried verbatim from sibling guides of this suite (2026-10-26 pull). Cards added in v3.0 were pulled from the same API on 2026-11-17 (or carried verbatim from a sibling guide in this suite) and checked against Konami's Forbidden & Limited page (effective 10/19/2026) on 2026-11-17. |
| Banlist data | `banlist_info` field from the same API pull (2026-10-26); consistent with the TCG F&L list effective 2026-10-19 for every card cross-checked against this project's notes. Re-check the live Konami list before events. v2.0: every added card was checked against Konami's Forbidden & Limited page (status updated 10/19/2026) on 2026-11-11; where that page and `banlist_info` disagree, Konami wins. |
| Lineage | Continues the @Ignister lineage (last delivered: v2.0, list of 2026-11-11). |

> **CARDINAL RULE FOR AI SESSIONS:** never reconstruct card text, stats, Types, Attributes, Levels or Link Arrows from training memory. Everything in §6 is verbatim source data. If your memory disagrees with this file, this file wins; if the owner corrects this file, the owner wins.

---

## 1. READ FIRST — highest-risk facts for this deck

1. **A.I. Meet You** reveals a Cyberse with **2300 ATK** in hand or Extra Deck and adds an @Ignister of the **same Attribute**. If you don't Special Summon the revealed monster (or a same-named one) that turn you take 2300 at the End Phase, and after it resolves you can't activate non-Cyberse monster effects.
2. **Attribute map for A.I. Meet You (this list):** EARTH → Transcode Talker → Doshin; DARK → Dark Templar / Allied Code Talker / Accesscode Talker → Wizard / Backup / Doyon / Linkslayer; FIRE → Decode Talker Heatsoul → Achichi; LIGHT → Light Dragon @Ignister → Pikari; WIND → Wind Pegasus @Ignister → Bururu. **No WATER 2300 Cyberse is run, so Hiyari can't be found by it.**
3. **Dead text in this list:** Hiyari's "A.I.'s Ritual" add, Doshin's "A.I. Love Fusion" add, The Winged Dragon of Ra - Sphere Mode's Tribute into "The Winged Dragon of Ra" (Ra isn't run).
4. **The Winged Dragon of Ra - Sphere Mode** is a board breaker: Tribute 3 monsters from either side to Normal Summon it to that side (e.g. the opponent's), where it cannot attack and the controller's opponent cannot target it; control returns in the End Phase of the next turn. It cannot be Special Summoned.
5. **Ignister A.I.Land / A.I.dle Reborn / Wizard @Ignister** each lock you to Cyberse Special Summons.
6. **Dark Ruler No More (×2) stops all damage to the opponent for the rest of the turn after it resolves.** It is a board-breaking set-up card, never an OTK card. On a lethal turn use Ra - Sphere Mode and Accesscode Talker instead.
7. **Link Spider is not dead (owner ruling, 2026-11-11).** No Normal Monster is in the Main Deck, but the Primal Being Token the opponent's Nibiru leaves on your field is a Normal Monster. Link Spider turns that Token into Link Material so the Link climb can continue. Do not recommend cutting it.

---

## 2. Lineage & changes

v3.0 applies the owner-approved 2026-11-17 changes: Ghost Belle & Haunted Mansion and one Effect Veiler become two **Dark Ruler No More**. The Extra Deck is unchanged, and Link Spider stays (owner ruling, see §1). Going-second breakers rise from 3 to 5 (Nibiru ×2, Ra - Sphere Mode, Dark Ruler No More ×2): 57.7% to hold one in 6 cards. Interaction stays at 13 pieces (92.3%). Site projection: consistency 8.0, overall 6.75 → **6.96**.

**Programmatic diff vs the v2.0 list (2026-11-11):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Effect Veiler | 3 | 2 | ↓ |
| Main | Ghost Belle & Haunted Mansion | 1 | 0 | CUT → NOT IN THIS BUILD |
| Main | Dark Ruler No More | 0 | 2 | NEW |

**Earlier history (kept for reference):**

v2.0 applies the owner-approved 2026-11-11 changes: one Doyon and one Ghost Belle become the second Wizard @Ignister and the third Ignister A.I.Land. The Extra Deck is unchanged. **Owner ruling recorded:** Link Spider stays — it is the answer to the opponent's Nibiru, turning the Primal Being Token (a Normal Monster) you are left with into Link Material.

**Diff vs the v1.0 list (2026-10-26):**

| Zone | Card | Prior | Now | Change |
|---|---|---|---|---|
| Main | Doyon @Ignister | 2 | 1 | ↓ |
| Main | Ghost Belle & Haunted Mansion | 2 | 1 | ↓ |
| Main | Wizard @Ignister | 1 | 2 | ↑ |
| Main | Ignister A.I.Land | 2 | 3 | ↑ |

---

## 3. Deck overview

**Archetype:** @Ignister Cyberse Link combo. Small Level 1–5 @Ignisters search each other and A.I. Spells, then climb through Dark Infant / Wicckid / Transcode into Dark Templar, Allied Code Talker, Accesscode Talker, The Arrival and Firewall Darkfluid.

**Engines:**
- **Searchers:** Achichi (Level 4 or lower @Ignister), Pikari (A.I. Spell/Trap), Backup (DARK Cyberse, then discard), Bururu (mill an @Ignister), Doyon (recover @Ignister from GY; A.I. Spell/Trap when Link material), Cynet Mining ×3, A.I. Meet You ×3.
- **Extenders:** Hiyari, Doshin (Summon themselves with an @Ignister), Wizard ×2 (Summons itself + a DARK Cyberse from GY), Ignister A.I.Land ×3, A.I.dle Reborn, FA.I.ghting Spirit, Linkslayer (hand Link material; S/T removal).
- **Payoffs:** Allied Code Talker (revives 2300-ATK Cyberses, Quick negate-banish), Accesscode Talker, The Arrival Cyberse @Ignister, Firewall Dragon Darkfluid - Neo Tempest Terahertz, Dark Templar, Transcode, Heatsoul, Light Dragon @Ignister (Xyz), Wind Pegasus @Ignister / Cyberse Quantum Dragon (Synchro), Firewall eXceed Dragon (Xyz).
- **Interaction:** 2 Veiler, 3 Ash, 2 Nibiru, 2 Impermanence, Droll; **board breakers:** Ra - Sphere Mode, Dark Ruler No More ×2.

---

## 4. Decklist & count verification

**Main Deck: 40** = 25 Monsters + 13 Spells + 2 Traps ✅  
**Extra Deck: 15** = 11 Link + 2 Xyz + 2 Synchro ✅  
_Counts computed programmatically from the v3.0 list._

### Main Deck (40)

**Monsters (25)**

| Qty | Card | Card type | Attr / Type | Lv | ATK / DEF |
|---|---|---|---|---|---|
| 2 | Wizard @Ignister | Effect | DARK / Cyberse | 4 | 1800 / 800 |
| 2 | Effect Veiler | Tuner | LIGHT / Spellcaster | 1 | 0 / 0 |
| 3 | Ash Blossom & Joyous Spring | Tuner | FIRE / Zombie | 3 | 0 / 1800 |
| 1 | Droll & Lock Bird | Effect | WIND / Spellcaster | 1 | 0 / 0 |
| 3 | Achichi @Ignister | Effect | FIRE / Cyberse | 2 | 800 / 800 |
| 3 | Pikari @Ignister | Effect | LIGHT / Cyberse | 4 | 1200 / 600 |
| 3 | Backup @Ignister | Tuner | DARK / Cyberse | 3 | 1200 / 800 |
| 1 | Hiyari @Ignister | Effect | WATER / Cyberse | 1 | 300 / 400 |
| 1 | Bururu @Ignister | Tuner | WIND / Cyberse | 3 | 600 / 1000 |
| 1 | Doyon @Ignister | Effect | DARK / Cyberse | 4 | 400 / 1600 |
| 1 | Doshin @Ignister | Effect | EARTH / Cyberse | 1 | 100 / 800 |
| 1 | Linkslayer @Ignister | Effect | DARK / Cyberse | 5 | 2000 / 600 |
| 2 | Nibiru, the Primal Being | Effect | LIGHT / Rock | 11 | 3000 / 600 |
| 1 | The Winged Dragon of Ra - Sphere Mode | Effect | DIVINE / Divine-Beast | 10 | -1 / -1 |

**Spells (13)**

| Qty | Card | Type |
|---|---|---|
| 1 | FA.I.ghting Spirit | **Normal Spell** |
| 1 | A.I.dle Reborn | **Quick-Play Spell** |
| 3 | Ignister A.I.Land | **Field Spell** |
| 3 | Cynet Mining | **Normal Spell** |
| 3 | A.I. Meet You | **Normal Spell** |
| 2 | Dark Ruler No More | **Normal Spell** |

**Traps (2)**

| Qty | Card | Type |
|---|---|---|
| 2 | Infinite Impermanence | **Normal Trap** |

### Extra Deck (15)

| Qty | Card | Summon type | Attr / Type | Lv/Rank/Link | ATK / DEF | Materials |
|---|---|---|---|---|---|---|
| 2 | Dark Infant @Ignister | Link | DARK / Cyberse | Link-1 | 500 / — | 1 non-Link "@Ignister" monster |
| 1 | Cyberse Wicckid | Link | DARK / Cyberse | Link-2 | 800 / — | 2 Cyberse monsters |
| 1 | Transcode Talker | Link | EARTH / Cyberse | Link-3 | 2300 / — | 2+ Effect Monsters |
| 1 | The Arrival Cyberse @Ignister | Link | DARK / Cyberse | Link-6 | 0 / — | 3+ monsters with different Attributes |
| 1 | Dark Templar @Ignister | Link | DARK / Cyberse | Link-3 | 2300 / — | 3 monsters with different names |
| 1 | Decode Talker Heatsoul | Link | FIRE / Cyberse | Link-3 | 2300 / — | 2+ Cyberse monsters with different Attributes |
| 1 | Light Dragon @Ignister | Xyz | LIGHT / Cyberse | Rank 4 | 2300 / 1500 | 2 Level 4 monsters |
| 1 | Wind Pegasus @Ignister | Synchro | WIND / Cyberse | Lv 7 | 2300 / 1500 | 1 Tuner + 1+ non-Tuner monsters |
| 1 | Allied Code Talker @Ignister | Link | DARK / Cyberse | Link-5 | 2300 / — | 3+ Effect Monsters |
| 1 | Accesscode Talker | Link | DARK / Cyberse | Link-4 | 2300 / — | 2+ Effect Monsters |
| 1 | Firewall Dragon Darkfluid - Neo Tempest Terahertz | Link | DARK / Cyberse | Link-5 | 3000 / — | 3+ Cyberse monsters |
| 1 | Link Spider | Link | EARTH / Cyberse | Link-1 | 1000 / — | 1 Normal Monster |
| 1 | Firewall eXceed Dragon | Xyz | DARK / Cyberse | Rank 4 | 2500 / 2000 | 2+ Level 4 monsters |
| 1 | Cyberse Quantum Dragon | Synchro | DARK / Cyberse | Lv 7 | 2500 / 2000 | 1 Tuner + 1+ non-Tuner monsters |

---

## 5. Engine map

**@Ignister Main Deck monsters** — Achichi @Ignister ×3, Pikari @Ignister ×3, Backup @Ignister ×3, Bururu @Ignister ×1, Doyon @Ignister ×1, Hiyari @Ignister ×1, Doshin @Ignister ×1, Wizard @Ignister ×2, Linkslayer @Ignister ×1
: Searchers, extenders and Tuners.

**A.I. / Cyberse Spells** — A.I. Meet You ×3, Cynet Mining ×3, Ignister A.I.Land ×3, A.I.dle Reborn ×1, FA.I.ghting Spirit ×1
: Searches, revivals and the Field Spell.

**Link Extra Deck** — Dark Infant @Ignister ×2, Cyberse Wicckid ×1, Transcode Talker ×1, Decode Talker Heatsoul ×1, Dark Templar @Ignister ×1, Allied Code Talker @Ignister ×1, Accesscode Talker ×1, The Arrival Cyberse @Ignister ×1, Firewall Dragon Darkfluid - Neo Tempest Terahertz ×1, Link Spider ×1
: Link climb and bosses.

**Synchro / Xyz Extra Deck** — Wind Pegasus @Ignister ×1, Cyberse Quantum Dragon ×1, Light Dragon @Ignister ×1, Firewall eXceed Dragon ×1
: Non-Link Cyberse options.

**Board breakers** — The Winged Dragon of Ra - Sphere Mode ×1, Dark Ruler No More ×2
: Ra Tribute-Summons onto the opponent's field; Dark Ruler No More negates their whole board for the turn (no damage that turn).

**Generic Main Deck staples** — Effect Veiler ×2, Ash Blossom & Joyous Spring ×3, Droll & Lock Bird ×1, Nibiru, the Primal Being ×2, Infinite Impermanence ×2

### Engine roles (from the visual guide)

**Searchers** — Each of these replaces itself with another card. Lined up in order, one Normal Summon becomes five monsters.

- **Achichi @Ignister** ×3 — Level 2 FIRE. Summoned: add a Level 4 or lower @Ignister.
- **Pikari @Ignister** ×3 — Level 4 LIGHT. Summoned: add an A.I. Spell/Trap (A.I. Meet You, A.I.dle Reborn or FA.I.ghting Spirit).
- **Backup @Ignister** ×3 — Level 3 DARK Tuner. Summons itself if you control an Extra Deck Cyberse. Adds a DARK Cyberse, then you discard 1.
- **Doyon @Ignister** — Level 4 DARK. Summoned: return an @Ignister from GY to hand. Used as Link Material: return an A.I. Spell/Trap.
- **Bururu @Ignister** — Level 3 WIND Tuner. Summoned: send an @Ignister from Deck to GY.
- **A.I. Meet You** ×3 — Spell. Adds an @Ignister matching the Attribute of a 2300 ATK Cyberse you reveal.
- **Ignister A.I.Land** ×3 — Field Spell. Special Summons a Level 4 or lower @Ignister from hand. From the GY it can Set itself again.
- **Cynet Mining** ×3 — Spell. Send 1 card from hand: add a Level 4 or lower Cyberse.

**Extenders** — Extra bodies that Summon themselves once the engine is running.

- **Wizard @Ignister** ×2 — Level 4. With an Extra Deck Cyberse out: Summon it from hand together with a DARK Cyberse from your GY.
- **Hiyari @Ignister** — Level 1. Summons itself if you control an @Ignister. Tribute a Cyberse to add a Level 5+ @Ignister (Linkslayer).
- **Doshin @Ignister** — Level 1. Summons itself if you control an @Ignister.
- **Linkslayer @Ignister** — Level 5. Can be used as Link Material **from your hand** for an @Ignister Link. Then discard 1 to destroy a Spell/Trap.
- **A.I.dle Reborn** — Quick-Play. Special Summons an @Ignister from your GY.
- **FA.I.ghting Spirit** — Spell. Special Summons an @Ignister from your GY, and protects 2300+ ATK @Ignisters from destruction.

**Extra Deck** — Dark Infant starts every line. The Link-3s are steps on the way, and the Link-4 to Link-6 monsters are where you stop.

- **Dark Infant @Ignister** — Link-1 from any @Ignister. Link Summoned: add Ignister A.I.Land.
- **Transcode Talker** — Link-3. Revives a Link-3 or lower Cyberse Link from your GY. Linked monsters gain 500 ATK and can't be targeted.
- **Allied Code Talker @Ignister** — Link-5. Link Summoned: revive every 2300 ATK Cyberse it can point to. Quick Effect: Tribute a Link it points to, negate and banish.
- **Accesscode Talker** — Link-4. Gains 1000 ATK per Link Rating of a material, and banishes Links to destroy cards. They can't respond.
- **Dark Templar @Ignister** — Link-3 from 3 different names. Revives Level 4 or lower @Ignisters to the zones it points to.
- **Wind Pegasus @Ignister** — Level 7 Synchro. Destroys their Spells/Traps, one per @Ignister you control.
- **The Arrival Cyberse @Ignister** — Link-6 from 3+ Attributes. Unaffected by other cards' effects. 1000 ATK per material.
- **Firewall Dragon Darkfluid - Neo Tempest Terahertz** — Link-5. Gains 2500 ATK and an Attribute, attacks once per Attribute, and negates their monster effects in the Battle Phase.

**Interaction & breakers** — Effect Veiler ×2, Ash Blossom ×3, Nibiru ×2, Infinite Impermanence ×2 and Droll. **Dark Ruler No More** ×2 negates their whole board going second. **The Winged Dragon of Ra - Sphere Mode** is Normal Summoned by Tributing 3 of **their** monsters. Light Dragon, Cyberse Quantum Dragon, Heatsoul and Firewall eXceed Dragon are the other Extra Deck options.

---

## 6. Card entries — verbatim official text & stats

_Grouped by engine. Text is copied exactly from the source; "Notes" are analysis derived from that text._

### 6.1 @Ignister Main Deck monsters

#### Achichi @Ignister — ×3

- Password **15808381** · Effect · FIRE · Cyberse · Level 2 · ATK 800 / DEF 800 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If this card is Normal or Special Summoned: You can add 1 Level 4 or lower "@Ignister" monster from your Deck to your hand, except "Achichi @Ignister". At the start of the Damage Step, when your Cyberse monster battles: You can banish this card from your GY; destroy that monster you control. You can only use each effect of "Achichi @Ignister" once per turn.

**Notes:**
- FIRE Level 2. On Normal/Special Summon: add a Level 4 or lower @Ignister except itself.

#### Pikari @Ignister — ×3

- Password **16020923** · Effect · LIGHT · Cyberse · Level 4 · ATK 1200 / DEF 600 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If this card is Normal or Special Summoned: You can add 1 "A.I." Spell/Trap from your Deck to your hand. You can target 1 "@Ignister" monster you control; its Level becomes 4 until the end of this turn. You can only use each effect of "Pikari @Ignister" once per turn.

**Notes:**
- LIGHT Level 4. On Summon: add an "A.I." Spell/Trap (A.I. Meet You, A.I.dle Reborn, FA.I.ghting Spirit, Ignister A.I.Land — all contain "A.I." in their names). Make an @Ignister Level 4 (Light Dragon @Ignister Xyz).

#### Backup @Ignister — ×3

- Password **30118811** · Tuner · DARK · Cyberse · Level 3 · ATK 1200 / DEF 800 · TCG release 2025-05-01 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-05-01) — high fabrication risk, re-verify each session

> If you control a Cyberse monster that was Special Summoned from the Extra Deck: You can Special Summon this card from your hand. If this card is Normal or Special Summoned: You can add 1 DARK Cyberse monster from your Deck to your hand, except "Backup @Ignister", then discard 1 card. You can only use each effect of "Backup @Ignister" once per turn.

**Notes:**
- DARK Tuner Level 3 (TCG 2025-05-01). Summons itself if you control a Cyberse Special Summoned from the Extra Deck. On Summon: add a DARK Cyberse except itself (Wizard, Doyon, Linkslayer), then discard 1.

#### Bururu @Ignister — ×1

- Password **42429678** · Tuner · WIND · Cyberse · Level 3 · ATK 600 / DEF 1000 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If this card is Normal or Special Summoned: You can send 1 "@Ignister" monster from your Deck to the GY. If this card is sent to the GY as material for the Synchro Summon of a Cyberse monster: You can target 1 monster in your GY that was used for that Synchro Summon, except "Bururu @Ignister"; Special Summon that monster. You can only use each effect of "Bururu @Ignister" once per turn.

**Notes:**
- WIND Tuner Level 3. On Summon mill an @Ignister; as Synchro material for a Cyberse, revive another material.

#### Doyon @Ignister — ×1

- Password **88413677** · Effect · DARK · Cyberse · Level 4 · ATK 400 / DEF 1600 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If this card is Normal or Special Summoned: You can target 1 "@Ignister" monster in your GY; add it to your hand. If this card is sent to the GY as material for the Link Summon of a Cyberse monster: You can target 1 "A.I." Spell/Trap in your GY; add it to your hand. You can only use each effect of "Doyon @Ignister" once per turn.

**Notes:**
- On Summon: add an @Ignister from GY. As Link material for a Cyberse: add an A.I. Spell/Trap from GY.

#### Hiyari @Ignister — ×1

- Password **41306080** · Effect · WATER · Cyberse · Level 1 · ATK 300 / DEF 400 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If you control an "@Ignister" monster: You can Special Summon this card from your hand. You can Tribute 1 other Cyberse monster; add 1 Level 5 or higher "@Ignister" monster from your Deck to your hand, and if you do, this card becomes Level 4 until the end of this turn. Then, if you Tributed a Link Monster to activate this effect, you can add 1 "A.I.'s Ritual" from your Deck to your hand. You can only use each effect of "Hiyari @Ignister" once per turn.

**Notes:**
- Tribute another Cyberse → add a Level 5+ @Ignister (Linkslayer) and become Level 4. Its "A.I.'s Ritual" add is dead here.

#### Doshin @Ignister — ×1

- Password **78751195** · Effect · EARTH · Cyberse · Level 1 · ATK 100 / DEF 800 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If you control an "@Ignister" monster: You can Special Summon this card from your hand. You can target 1 Cyberse Link Monster in your GY; return it to the Extra Deck, and if you do, add 1 "A.I. Love Fusion" from your Deck to your hand. You can only use each effect of "Doshin @Ignister" once per turn.

**Notes:**
- Summons itself with an @Ignister. Its return-a-Link-to-add-"A.I. Love Fusion" effect has no target in this list (dead).

#### Wizard @Ignister — ×2

- Password **3723262** · Effect · DARK · Cyberse · Level 4 · ATK 1800 / DEF 800 · TCG release 2025-05-01 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-05-01) — high fabrication risk, re-verify each session

> If you control a Cyberse monster that was Special Summoned from the Extra Deck: You can target 1 DARK Cyberse monster in your GY; Special Summon both this card in your hand and that monster, in Defense Position, also you cannot Special Summon for the rest of this turn, except Cyberse monsters. You can banish this card from your field or GY, then target 1 monster your opponent controls; change its battle position. You can only use each effect of "Wizard @Ignister" once per turn.

**Notes:**
- TCG 2025-05-01. With an Extra-Deck-Summoned Cyberse: Summon itself + a DARK Cyberse from GY in Defense (Cyberse-only lock). Banish from field/GY to change an opponent monster's position.

#### Linkslayer @Ignister — ×1

- Password **61168637** · Effect · DARK · Cyberse · Level 5 · ATK 2000 / DEF 600 · TCG release 2025-07-03 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-07-03) — high fabrication risk, re-verify each session

> If a Cyberse monster you control would be used as Link Material for an "@Ignister" monster, this card in your hand can also be used as material. If this card is sent to the GY as Link Material: You can discard 1 card, then target 1 Spell/Trap on the field, or you can target 2 if this card on the field was used as material; destroy that card(s). You can only use each effect of "Linkslayer @Ignister" once per turn.

**Notes:**
- TCG 2025-07-03. Usable as Link material **from the hand** alongside a Cyberse for an @Ignister Link. Sent as Link material → discard 1 → destroy 1 S/T (2 if it was on the field).

### 6.2 A.I. / Cyberse Spells

#### A.I. Meet You — ×3

- Password **6552971** · **Normal Spell** · TCG release 2021-06-03 · TCG F&L: **Unlimited**

> Reveal 1 Cyberse monster with 2300 ATK in your hand or Extra Deck, and add 1 "@Ignister" monster with the same Attribute from your Deck to your hand. During the End Phase of this turn, take 2300 damage if you did not Special Summon the revealed monster, or a monster with the same name, after you resolved this effect. You cannot activate monster effects for the rest of this turn after this card resolves, except Cyberse monsters. You can only activate 1 "A.I. Meet You" per turn.

**Notes:**
- See §1. Its post-resolution lock forbids activating **non-Cyberse** monster effects — Ash Blossom, Veiler, Droll, Nibiru and Ra are blocked that turn (Dark Ruler No More is a Spell, so it is not).

#### Cynet Mining — ×3

- Password **57160136** · **Normal Spell** · TCG release 2019-05-02 · TCG F&L: **Unlimited**

> Send 1 card from your hand to the GY; add 1 Level 4 or lower Cyberse monster from your Deck to your hand. You can only activate 1 "Cynet Mining" per turn.

**Standing notes (all decks):**
- Cost: send 1 card from hand to GY; add a Level 4 or lower Cyberse monster from Deck.

#### Ignister A.I.Land — ×3

- Password **59054773** · **Field Spell** · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> If you control no monsters in your Main Monster Zone: You can Special Summon 1 Level 4 or lower "@Ignister" monster from your hand, but for the rest of this turn, you cannot Special Summon monsters with the same original Attribute by the effect of "Ignister A.I.Land", also you cannot Special Summon monsters, except Cyberse monsters (even if this card leaves the field). If this card is in your GY: You can banish 1 "@Ignister" monster from your GY; Set this card. You can only use this effect of "Ignister A.I.Land" once per turn.

**Notes:**
- Field Spell. With no monsters in your Main Monster Zone: Summon a Level 4 or lower @Ignister from hand (each Attribute once per turn via this card); Cyberse-only lock. GY: banish an @Ignister → Set itself.

#### A.I.dle Reborn — ×1

- Password **22933016** · **Quick-Play Spell** · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> Target 1 "@Ignister" monster in your GY; Special Summon it, also you cannot Special Summon monsters for the rest of this turn after this card resolves, except Cyberse monsters. When an attack is declared involving 2 monsters: You can banish this card from your GY and 1 card from your hand, then target 1 of your "A.I." Spells/Traps that is banished or in your GY, except "A.I.dle Reborn"; add that card to your hand. You can only use each effect of "A.I.dle Reborn" once per turn.

**Notes:**
- Quick-Play: revive an @Ignister (Cyberse-only lock).

#### FA.I.ghting Spirit — ×1

- Password **28270534** · **Normal Spell** · TCG release 2021-12-02 · TCG F&L: **Unlimited**

> Target 1 "@Ignister" monster in your GY; Special Summon it. If an "@Ignister" monster(s) you control with 2300 or more ATK would be destroyed by card effect, you can banish this card from your GY instead. If this card is banished: You can activate this effect; your "@Ignister" monsters with 2300 or more ATK cannot be destroyed by battle this turn. You can only activate "FA.I.ghting Spirit" once per turn.

**Notes:**
- Normal Spell (TCG 2021-12-02): revive an @Ignister; GY protection for 2300+ ATK @Ignisters.

### 6.3 Link Extra Deck

#### Dark Infant @Ignister — ×2

- Password **74567889** · Link · DARK · Cyberse · Link-1 · ATK 500 · Arrows: Left · TCG release 2021-06-03 · TCG F&L: **Unlimited**

> 1 non-Link "@Ignister" monster
> If this card is Link Summoned: You can add 1 "Ignister A.I.Land" from your Deck to your hand. When a Cyberse monster with 2300 original ATK activates its effect (Quick Effect): You can move this card to your Main Monster Zone this card points to, then, you can change it to any Attribute until the end of this turn. You can only use each effect of "Dark Infant @Ignister" once per turn.

**Notes:**
- Link-1: 1 non-Link @Ignister. On Link Summon: add Ignister A.I.Land.

#### Cyberse Wicckid — ×1

- Password **52698008** · Link · DARK · Cyberse · Link-2 · ATK 800 · Arrows: Bottom, Bottom-Right · TCG release 2019-01-31 · TCG F&L: **Unlimited**

> 2 Cyberse monsters
> This Link Summoned card cannot be destroyed by battle or card effects. Cyberse monsters this card points to cannot be destroyed by card effects. If a monster(s) is Special Summoned to a zone(s) this card points to while you control this monster (except during the Damage Step): You can banish 1 Cyberse monster from your GY; add 1 Cyberse Tuner from your Deck to your hand. You can only use this effect of "Cyberse Wicckid" once per turn.

#### Transcode Talker — ×1

- Password **46947713** · Link · EARTH · Cyberse · Link-3 · ATK 2300 · Arrows: Top, Right, Bottom · TCG release 2018-07-12 · TCG F&L: **Unlimited**

> 2+ Effect Monsters
> While this card is co-linked, it and its co-linked monsters gain 500 ATK, also your opponent cannot target any of them with card effects. You can target 1 Link-3 or lower Cyberse Link Monster in your GY, except "Transcode Talker"; Special Summon it to your zone this card points to. You cannot Special Summon monsters the turn you activate this effect, except Cyberse monsters. You can only use this effect of "Transcode Talker" once per turn.

#### Decode Talker Heatsoul — ×1

- Password **61245672** · Link · FIRE · Cyberse · Link-3 · ATK 2300 · Arrows: Top, Bottom-Left, Bottom-Right · TCG release 2022-05-05 · TCG F&L: **Unlimited**

> 2+ Cyberse monsters with different Attributes
> Gains 500 ATK for each monster it points to. (Quick Effect): You can pay 1000 LP; draw 1 card, then if your LP are 2000 or less, you can banish this card from the field, and if you do, Special Summon 1 Link-3 or lower Cyberse monster from your Extra Deck, except "Decode Talker Heatsoul". You can only use this effect of "Decode Talker Heatsoul" once per turn.

#### Dark Templar @Ignister — ×1

- Password **97383507** · Link · DARK · Cyberse · Link-3 · ATK 2300 · Arrows: Bottom-Left, Bottom, Bottom-Right · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> 3 monsters with different names
> If a monster(s) is Special Summoned to a zone(s) this card points to, even during the Damage Step: You can Special Summon as many Level 4 or lower "@Ignister" monsters from your GY as possible to your zone(s) this card points to, but their effects are negated. When this card destroys an opponent's monster by battle: You can Special Summon 1 Cyberse monster from your GY. You can only use each effect of "Dark Templar @Ignister" once per turn.

#### Allied Code Talker @Ignister — ×1

- Password **39138610** · Link · DARK · Cyberse · Link-5 · ATK 2300 · Arrows: Left, Right, Bottom-Left, Bottom, Bottom-Right · TCG release 2025-05-01 · TCG F&L: **Unlimited**
- ⚠ recent print (TCG 2025-05-01) — high fabrication risk, re-verify each session

> 3+ Effect Monsters
> If this card is Link Summoned: You can Special Summon as many Cyberse monsters with 2300 ATK from your GY as possible to your zones this card points to, and if you do, this card gains 500 ATK for each, also you cannot Special Summon for the rest of this turn. When your opponent activates a card or effect (Quick Effect): You can Tribute 1 of your Link Monsters this card points to; negate the activation, and if you do, banish that card. You can only use this effect of "Allied Code Talker @Ignister" once per turn.

**Notes:**
- Link-5, 3+ Effect Monsters (TCG 2025-05-01). On Link Summon revive as many 2300-ATK Cyberses as possible to its linked zones (+500 each), then no more Special Summons that turn. Quick Effect: Tribute a linked Link → negate and banish.

#### Accesscode Talker — ×1

- Password **86066372** · Link · DARK · Cyberse · Link-4 · ATK 2300 · Arrows: Top, Left, Right, Bottom · TCG release 2020-04-30 · TCG F&L: **Unlimited**

> 2+ Effect Monsters
> Your opponent cannot activate cards or effects in response to this card's effect activations. If this card is Link Summoned: You can target 1 Link Monster that was used as material for its Link Summon; this card gains ATK equal to that monster's Link Rating x 1000. You can banish 1 Link Monster from your field or GY; destroy 1 card your opponent controls, also for the rest of this turn, you cannot banish monsters with that same Attribute to activate this effect of "Accesscode Talker".

**Standing notes (all decks):**
- DARK / Cyberse / Link-4 / ATK 2300; materials **2+ Effect Monsters**. Opponent can't respond to its effect activations. On Link Summon gains Link Rating × 1000 of 1 Link material. Banish 1 Link Monster from field or GY to destroy 1 opponent's card (can't reuse the same Attribute that turn). **No Equip-stacking effect exists on this card** (common fabrication).

#### The Arrival Cyberse @Ignister — ×1

- Password **11738489** · Link · DARK · Cyberse · Link-6 · ATK 0 · Arrows: Top, Left, Right, Bottom-Left, Bottom, Bottom-Right · TCG release 2020-04-30 · TCG F&L: **Unlimited**

> 3+ monsters with different Attributes
> You can only control 1 "The Arrival Cyberse @Ignister". The original ATK of this card becomes 1000 x the number of Link Materials used for its Link Summon. Unaffected by other cards' effects. Once per turn: You can target 1 other monster on the field; destroy it, and if you do, Special Summon 1 "@Ignister Token" (Cyberse/DARK/Level 1/ATK 0/DEF 0) to your zone this card points to.

**Notes:**
- Link-6, 3+ monsters with **different Attributes**. Original ATK = 1000 × materials. Unaffected by other cards' effects.

#### Firewall Dragon Darkfluid - Neo Tempest Terahertz — ×1

- Password **64211118** · Link · DARK · Cyberse · Link-5 · ATK 3000 · Arrows: Top, Left, Right, Bottom-Left, Bottom-Right · TCG release 2023-03-09 · TCG F&L: **Unlimited**

> 3+ Cyberse monsters
> Negate any monster effects activated by your opponent during the Battle Phase. (Quick Effect): You can send 1 Cyberse monster from your Deck or Extra Deck to the GY, and if you do, this card gains the Attribute of that monster sent to the GY, also it gains 2500 ATK. You can only use this effect of "Firewall Dragon Darkfluid - Neo Tempest Terahertz" once per turn. This card can attack monsters a number of times each Battle Phase, up to the number of different Attributes it has.

#### Link Spider — ×1

- Password **98978921** · Link · EARTH · Cyberse · Link-1 · ATK 1000 · Arrows: Bottom · TCG release 2017-07-20 · TCG F&L: **Unlimited**

> 1 Normal Monster
> Once per turn: You can Special Summon 1 Level 4 or lower Normal Monster from your hand to your zone this card points to.

**Notes:**
- 1 Normal Monster — this list has no Normal Monsters; only a non-Effect Token (e.g. The Arrival's @Ignister Token) could qualify **(ruling — verify)**.

**Standing notes (all decks):**
- EARTH / Cyberse / Link-1 / ATK 1000 / Arrow Bottom; material: **1 Normal Monster**.

### 6.4 Synchro / Xyz Extra Deck

#### Wind Pegasus @Ignister — ×1

- Password **98506199** · Synchro · WIND · Cyberse · Level 7 · ATK 2300 / DEF 1500 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> During your Main Phase: You can destroy Spells/Traps your opponent controls, up to the number of "@Ignister" monsters you control. If another card(s) you control is destroyed by battle or an opponent's card effect, while this card is on the field or in the GY: You can banish this card, then target 1 card your opponent controls; shuffle it into the Deck. You can only use each effect of "Wind Pegasus @Ignister" once per turn.

**Notes:**
- Level 7 Synchro: Backup/Bururu (3) + Pikari/Doyon/Wizard (4).

#### Cyberse Quantum Dragon — ×1

- Password **63533837** · Synchro · DARK · Cyberse · Level 7 · ATK 2500 / DEF 2000 · TCG release 2019-01-31 · TCG F&L: **Unlimited**

> 1 Tuner + 1+ non-Tuner monsters
> While you control a Link Monster, monsters your opponent controls cannot target monsters you control for attacks, except this one, also your opponent cannot target monsters you control with card effects, except this one. Once per turn, at the start of the Damage Step, if this card battles an opponent's monster: You can return that opponent's monster to the hand, also, this card can make a second attack in a row.

#### Light Dragon @Ignister — ×1

- Password **61399402** · Xyz · LIGHT · Cyberse · Rank 4 · ATK 2300 / DEF 1500 · TCG release 2020-01-30 · TCG F&L: **Unlimited**

> 2 Level 4 monsters
> If a monster(s) you control would be destroyed by card effect, you can detach 1 material from this card instead. You can only use each of the following effects of "Light Dragon @Ignister" once per turn.
> ● You can detach 1 material from this card; destroy face-up monsters your opponent controls, up to the number of "@Ignister" monsters you control.
> ● When another Cyberse monster you control inflicts battle damage to your opponent: You can Special Summon 1 Link Monster from your GY.

**Notes:**
- Rank 4 Xyz (2 Level 4): Pikari, Doyon, Wizard, Hiyari after its Level change.

#### Firewall eXceed Dragon — ×1

- Password **21065189** · Xyz · DARK · Cyberse · Rank 4 · ATK 2500 / DEF 2000 · TCG release 2019-05-02 · TCG F&L: **Unlimited**

> 2+ Level 4 monsters
> This Xyz Summoned card gains 500 ATK x the total Link Rating of Link Monsters linked to this card. You can detach 2 materials from this card, then target 1 Link-4 Cyberse Link Monster in your GY; Special Summon it to your field so it points to this card, also you cannot Special Summon other monsters or attack directly for the rest of this turn.

### 6.5 Board breaker

#### The Winged Dragon of Ra - Sphere Mode — ×1

- Password **10000080** · Effect · DIVINE · Divine-Beast · Level 10 · ATK ? / DEF ? · TCG release 2015-06-19 · TCG F&L: **Unlimited**

> Cannot be Special Summoned. Requires 3 Tributes from either side of the field to Normal Summon to that side of the field (cannot be Normal Set), then shift control to this card's owner during the End Phase of the next turn. Cannot attack. Your opponent cannot target this card for attacks or by card effects. You can Tribute this card; Special Summon 1 "The Winged Dragon of Ra" from your hand or Deck, ignoring its Summoning conditions, and if you do, its ATK/DEF become 4000.

**Notes:**
- See §1. Cannot be Special Summoned; Normal Summon only by 3 Tributes from **one** side of the field.

#### Dark Ruler No More — ×2
- Password **54693926** · **Normal Spell** · TCG release 2019-08-29 · TCG F&L: **Unlimited**

> Negate the effects of all face-up monsters your opponent currently controls, until the end of this turn, also, for the rest of this turn after this card resolves, your opponent takes no damage. Neither player can activate monster effects in response to this card's activation.

**Notes:**
- Going-second breaker: every face-up monster they control is negated until the End Phase, and neither player can respond with a monster effect, so their on-field negates can't stop your Link climb.
- **They take no damage for the rest of the turn after it resolves.** Use it to break the board and build Allied Code Talker / The Arrival behind it; on a turn that needs an OTK, use Ra - Sphere Mode and Accesscode Talker instead.
- Not a Cyberse effect, so A.I. Meet You's lock (monster effects only) doesn't stop it.

**Standing notes (all decks):**
- Normal Spell. Negates the effects of all face-up monsters the opponent **currently** controls until end of turn; monsters Summoned afterwards are not affected. Neither player can activate monster effects in response to its activation. After it resolves, the opponent takes no damage for the rest of the turn.

### 6.6 Generic Main Deck staples

#### Effect Veiler — ×2

- Password **97268402** · Tuner · LIGHT · Spellcaster · Level 1 · ATK 0 / DEF 0 · TCG release 2010-08-07 · TCG F&L: **Unlimited**

> During your opponent's Main Phase (Quick Effect): You can send this card from your hand to the GY, then target 1 Effect Monster your opponent controls; negate the effects of that face-up monster your opponent controls, until the end of this turn.

**Standing notes (all decks):**
- Opponent's Main Phase only. Negates the targeted face-up monster's effects until end of turn; the text negates the monster's effects, not a card activation.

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

#### Nibiru, the Primal Being — ×2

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

---

## 7. Key interactions & rulings

_Derived from the verbatim text in §6. Items marked **(ruling — verify)** depend on judge rulings rather than text alone._

- **A.I. Meet You** must reveal a 2300-ATK Cyberse you can actually Special Summon that turn, or you take 2300 — and it shuts off your non-Cyberse hand traps for the rest of that turn.
- **Cyberse locks** (A.I.Land, A.I.dle Reborn, Wizard, A.I. Meet You) are compatible with the entire Extra Deck (all Cyberse).
- **Backup @Ignister's discard** can pitch Linkslayer / hand traps; Cynet Mining's cost likewise.
- **Arrival Cyberse** needs 3+ different Attributes — @Ignisters cover DARK, LIGHT, FIRE, WIND, WATER, EARTH.
- **Ra Sphere Mode** takes 3 of the opponent's monsters off their board at once (Tribute) and returns to you later; it is not an @Ignister/Cyberse, so A.I.Land/Wizard/Reborn locks don't stop its Normal Summon.

### Additional facts (synced from the visual guide, 2026-11-17)

- **Allied Code Talker only revives monsters with exactly 2300 ATK**, and only to zones it points to. In the Extra Monster Zone that is the three zones below it.
- **Dark Ruler No More stops all damage to your opponent** for the rest of the turn once it resolves. Use it to build Allied Code Talker or The Arrival through their board, not on a lethal turn: for lethal, use Ra - Sphere Mode and Accesscode Talker.

---

## 8. Game plans & sample lines

### Game plan (from the visual guide)

**One-line pitch:** A Cyberse Link deck where every small monster fetches the next one. **Achichi** finds Pikari, Pikari finds a Spell, the Spell finds Backup, Backup finds Wizard. Five monsters later you Link them into 2300 ATK bosses, and **Allied Code Talker** or **Accesscode Talker** finishes the turn.

**Going first:** End on **Allied Code Talker @Ignister** with Transcode Talker and Wind Pegasus beside it. Allied negates and banishes one card they activate, and it can't be targeted while linked with Transcode.

**Going second:** Effect Veiler, Infinite Impermanence and Nibiru slow them down. **Dark Ruler No More** negates their whole board so the Link climb goes uncontested, but they take no damage that turn — build Allied Code Talker / The Arrival and win next turn. **Ra - Sphere Mode** removes three of their monsters as a Normal Summon, then **Accesscode Talker** destroys two more cards with no response.

**How it wins:** Accesscode Talker at 5300 ATK, or Firewall Dragon Darkfluid attacking several times. Almost every boss has exactly 2300 ATK, which Allied Code Talker revives all at once.

**Best opening cards:**

- **Achichi @Ignister** ×3 — The best Normal Summon: adds any Level 4 or lower @Ignister, usually Pikari.
- **Cynet Mining** ×3 — Send 1 card from your hand to add Achichi or any Level 4 or lower Cyberse.
- **A.I. Meet You** ×3 — Reveal a 2300 ATK Cyberse in your Extra Deck to add an @Ignister of the same Attribute. Heatsoul (FIRE) finds Achichi.
- **Ignister A.I.Land** ×3 — Field Spell. With empty Main Monster Zones it Special Summons a Level 4 or lower @Ignister from your hand, saving your Normal Summon.
- **Wizard @Ignister** ×2 — Summons itself and a DARK Cyberse from your GY once a Link Monster is out.

**What stops the plan:**

- **A negated first search.** If Achichi is negated you have an 800 ATK monster. Ignister A.I.Land or Cynet Mining in hand gives a second start.
- **A.I. Meet You's price.** You must Special Summon the monster you revealed this turn, or take 2300 damage in the End Phase. After it resolves, only Cyberse monster effects can be activated, so your hand traps are off for the turn.
- **Cyberse-only locks.** A.I.Land, Wizard, Transcode and A.I.dle Reborn stop non-Cyberse Special Summons. The whole Extra Deck is Cyberse, so this only matters for what you Normal Summon.

_Updated 2026-11-17: synced with the site's visual guide for the 2026-11-17 list. Lines re-checked against the verbatim card text in §6 and the decklist in §4. Each step names the card it uses. Lines are not playtested — practise them before relying on them._

### Line A — Achichi into Allied Code Talker (going first)

**What this combo is about:** Each monster fetches the next. Achichi becomes Dark Infant to find the Field Spell, which Summons Pikari. Pikari finds A.I. Meet You, which finds Backup, which finds Doyon and discards it. Wizard brings Doyon back. Those five become Wind Pegasus and Transcode Talker, and both go into Allied Code Talker, which revives them.

**Starting hand:** Achichi @Ignister, Wizard @Ignister · **Normal Summon:** Achichi @Ignister

1. **Normal Summon Achichi.** It adds Pikari from your Deck.
2. **Link Summon Dark Infant** to the Extra Monster Zone using Achichi. It adds Ignister A.I.Land.
3. Activate A.I.Land: **Special Summon Pikari** from your hand. Pikari adds A.I. Meet You.
4. Activate A.I. Meet You: reveal Allied Code Talker (DARK) in your Extra Deck and **add Backup**.
5. **Special Summon Backup** from your hand. It adds Doyon, then you discard Doyon.
6. Wizard's effect: **Special Summon Wizard** from your hand **and Doyon** from your GY. Doyon returns Achichi to your hand.
7. **Synchro Summon Wind Pegasus** (Level 7) using Backup (3, Tuner) + Wizard (4).
8. **Link Summon Transcode Talker** using Dark Infant + Pikari + Doyon. Doyon returns A.I. Meet You to your hand.
9. Transcode's effect: **Special Summon Dark Infant** from your GY to a zone Transcode points to.
10. **Link Summon Allied Code Talker** (Link-5) using Transcode + Dark Infant + Wind Pegasus.
11. Allied's effect: **Special Summon Transcode and Wind Pegasus** from your GY to zones it points to. Allied gains 1000 ATK.

**End board:** Allied Code Talker + Transcode Talker + Wind Pegasus, with Achichi and A.I. Meet You back in hand for next turn. When they activate a card or effect, Allied Tributes Transcode to negate it and banish that card. Put Transcode directly below Allied: they are then linked to each other, gain 500 ATK and can't be targeted.

**Key rules:**

- Achichi + Doyon works the same way: discard Doyon for Backup's effect and add Wizard instead.
- After Allied's effect you can't Special Summon again this turn, so make it last.
- You revealed Allied for A.I. Meet You and then Summoned it, so you take no damage.

### Line B — Accesscode Talker finish (going second)

**What this combo is about:** The same opening, aimed at damage. Reveal Accesscode Talker for A.I. Meet You this time. Transcode Talker revives Dark Infant, and both become Accesscode at 5300 ATK. It then banishes Links from your GY to destroy a card each, and they can't respond. Wind Pegasus destroys a Spell/Trap as well.

**Starting hand:** Achichi @Ignister, Wizard @Ignister · **Normal Summon:** Achichi @Ignister

1. Play Line A steps 1–6, revealing **Accesscode Talker** for A.I. Meet You. You control Dark Infant, Pikari, Backup, Wizard and Doyon.
2. **Synchro Summon Wind Pegasus** using Backup + Wizard. Its effect destroys 1 Spell/Trap they control.
3. **Link Summon Transcode Talker** using Dark Infant + Pikari + Doyon, then revive Dark Infant with its effect.
4. **Link Summon Accesscode Talker** using Transcode (Link-3) + Dark Infant. Target Transcode: Accesscode gains 3000 ATK (5300).
5. Accesscode's effect: banish Transcode (EARTH) from your GY and **destroy 1 card**. Then banish Dark Infant (DARK) and **destroy another**.
6. **Attack with Accesscode (5300) and Wind Pegasus (2300).**

**End board:** Three of their cards destroyed and 7600 damage on the table. Wizard in your GY can be banished to change one of their monsters' battle positions, which helps the attacks through.

**Key rules:**

- Accesscode can't banish two Links of the same Attribute in one turn. Transcode is EARTH and Dark Infant is DARK.
- Wind Pegasus destroys Spells/Traps up to the number of @Ignister monsters you control. It counts itself.
- Use Ra - Sphere Mode first if they have three monsters (Line C), since it needs your Normal Summon.

### Line C — Ra - Sphere Mode (going second)

**What this combo is about:** Sphere Mode is Tribute Summoned using three monsters from **their** field, and it lands on their side, where it can't attack. Three monsters are gone without being targeted or destroyed. Your Normal Summon is spent, so A.I.Land Summons Achichi instead, and Linkslayer joins a Link Summon from your hand to destroy a Spell/Trap.

**Starting hand:** The Winged Dragon of Ra - Sphere Mode, Ignister A.I.Land, Achichi @Ignister, Effect Veiler, Ash Blossom & Joyous Spring · **Normal Summon:** The Winged Dragon of Ra - Sphere Mode

1. Tribute 3 monsters your opponent controls to **Normal Summon Ra - Sphere Mode** to their field.
2. Activate A.I.Land: **Special Summon Achichi** from your hand. It adds Backup.
3. **Link Summon Dark Infant** using Achichi. It adds a second Ignister A.I.Land.
4. **Special Summon Backup.** It adds Linkslayer, then you discard Effect Veiler.
5. **Link Summon Dark Templar** using Dark Infant + Backup + Linkslayer from your hand.
6. Linkslayer was used as Link Material: discard Ash Blossom to **destroy 1 Spell/Trap** they control.

**End board:** Three of their monsters Tributed away, a Spell/Trap destroyed, and Dark Templar (2300 ATK) on your field. Sphere Mode sits on their side unable to attack, and you take control of it at the end of their next turn.

**Key rules:**

- Sphere Mode can't be Special Summoned or Set, and it needs exactly 3 Tributes.
- Linkslayer can only be used from the hand for the Link Summon of an **@Ignister** monster, such as Dark Templar.
- A.I.Land only Summons while your Main Monster Zones are empty, so use it before anything else.

---

## 9. Restriction & lock index (auto-extracted, verbatim)

Every clause in this list that limits Summons, activations or draws. Sequence plays around these.

| Card | Clause (verbatim) |
|---|---|
| Wizard @Ignister | Special Summon both this card in your hand and that monster, in Defense Position, also you cannot Special Summon for the rest of this turn, except Cyberse monsters. |
| A.I.dle Reborn | Special Summon it, also you cannot Special Summon monsters for the rest of this turn after this card resolves, except Cyberse monsters. |
| Ignister A.I.Land | If you control no monsters in your Main Monster Zone: You can Special Summon 1 Level 4 or lower "@Ignister" monster from your hand, but for the rest of this turn, you cannot Special Summon monsters with the same original Attribute by the effect of "Ignister A.I.Land", also you cannot Special Summon monsters, except Cyberse monsters (even if this card leaves the field). |
| A.I. Meet You | You cannot activate monster effects for the rest of this turn after this card resolves, except Cyberse monsters. |
| Transcode Talker | You cannot Special Summon monsters the turn you activate this effect, except Cyberse monsters. |
| Allied Code Talker @Ignister | 3+ Effect Monsters If this card is Link Summoned: You can Special Summon as many Cyberse monsters with 2300 ATK from your GY as possible to your zones this card points to, and if you do, this card gains 500 ATK for each, also you cannot Special Summon for the rest of this turn. |
| Accesscode Talker | 2+ Effect Monsters
 Your opponent cannot activate cards or effects in response to this card's effect activations. |
| Firewall eXceed Dragon | Special Summon it to your field so it points to this card, also you cannot Special Summon other monsters or attack directly for the rest of this turn. |

---

## 10. Name-reference audit (automated)

Every quoted card/archetype name in this list's card text, checked by string match against the 55 cards in this build. **String matching only** — §7 notes take precedence (e.g. a substring match can be a different card type than the text requires).

| Quoted name | Referenced by | Status in this 55-card list |
|---|---|---|
| "@Ignister" | Achichi @Ignister, Pikari @Ignister, Hiyari @Ignister, Bururu @Ignister, Doyon @Ignister, Doshin @Ignister, Linkslayer @Ignister, FA.I.ghting Spirit, A.I.dle Reborn, Ignister A.I.Land, A.I. Meet You, Dark Infant @Ignister, Dark Templar @Ignister, Light Dragon @Ignister, Wind Pegasus @Ignister | name-string match — 23 copies across 15 cards: Wizard @Ignister, Achichi @Ignister, Pikari @Ignister, Backup @Ignister, Hiyari @Ignister, Bururu @Ignister, Doyon @Ignister, Doshin @Ignister … (+7 more) |
| "A.I." | Pikari @Ignister, Doyon @Ignister, A.I.dle Reborn | name-string match — 8 copies across 4 cards: FA.I.ghting Spirit, A.I.dle Reborn, Ignister A.I.Land, A.I. Meet You |
| "A.I.'s Ritual" | Hiyari @Ignister | **NOT IN THIS BUILD — possible dead text (verify)** |
| "A.I. Love Fusion" | Doshin @Ignister | **NOT IN THIS BUILD — possible dead text (verify)** |
| "Primal Being Token" | Nibiru, the Primal Being | **NOT IN THIS BUILD — possible dead text (verify)** |
| "The Winged Dragon of Ra" | The Winged Dragon of Ra - Sphere Mode | name-string match — 1 copies across 1 cards: The Winged Dragon of Ra - Sphere Mode |
| "Ignister A.I.Land" | Dark Infant @Ignister | live — exact card: Ignister A.I.Land ×3 |
| "@Ignister Token" | The Arrival Cyberse @Ignister | **NOT IN THIS BUILD — possible dead text (verify)** |

---

## 11. Strengths

- Achichi, Cynet Mining, A.I. Meet You and A.I.Land all start the same chain.
- Most cards replace themselves, so the hand stays full.
- Accesscode Talker's destroys can't be responded to.
- Ra - Sphere Mode removes three monsters without targeting or destroying.
- Dark Ruler No More ×2 shuts off a full board of monster negates for a turn.

## 12. Weaknesses

- A.I. Meet You deals 2300 damage to you if the line is interrupted.
- GY hate stops Wizard, Doyon and the revival Spells.
- Going first the deck has one negate; it relies on hand traps for the rest.
- The lines are long and each step is a place for Ash Blossom or Veiler.

## 13. Matchup notes

- Combo: Veiler ×2, Ash ×3, Nibiru ×2, Impermanence ×2.
- Large protected boards: Ra Sphere Mode, Dark Ruler No More ×2, Accesscode.

---

## 14. Common AI misconceptions — master list

1. A.I. Meet You can search Hiyari — FALSE here (no WATER 2300 Cyberse).
2. Ra Sphere Mode can be Special Summoned — FALSE.
3. Accesscode Talker gains ATK per Equip — FALSE.
4. Link Spider can use any monster — FALSE: Normal Monster only.
5. Link Spider has no material in this deck — FALSE: a Primal Being Token from the opponent's Nibiru is a Normal Monster (owner ruling; see §1).
6. Dark Ruler No More lets you OTK — FALSE: the opponent takes no damage for the rest of that turn after it resolves.

---

## 15. Banlist compliance (TCG)

| Card | Copies | TCG status | Max | Legal | OCG status (reference only) |
|---|---|---|---|---|---|
| Wizard @Ignister | 2 | Unlimited | 3 | ✅ | Unlimited |
| Effect Veiler | 2 | Unlimited | 3 | ✅ | Unlimited |
| Ash Blossom & Joyous Spring | 3 | Unlimited | 3 | ✅ | Semi-Limited |
| Droll & Lock Bird | 1 | **Limited** | 1 | ✅ | Limited |
| Achichi @Ignister | 3 | Unlimited | 3 | ✅ | Unlimited |
| Pikari @Ignister | 3 | Unlimited | 3 | ✅ | Unlimited |
| Backup @Ignister | 3 | Unlimited | 3 | ✅ | Unlimited |
| Hiyari @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Bururu @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Doyon @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Doshin @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Linkslayer @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Nibiru, the Primal Being | 2 | Unlimited | 3 | ✅ | Unlimited |
| The Winged Dragon of Ra - Sphere Mode | 1 | Unlimited | 3 | ✅ | Unlimited |
| FA.I.ghting Spirit | 1 | Unlimited | 3 | ✅ | Unlimited |
| A.I.dle Reborn | 1 | Unlimited | 3 | ✅ | Unlimited |
| Ignister A.I.Land | 3 | Unlimited | 3 | ✅ | Unlimited |
| Cynet Mining | 3 | Unlimited | 3 | ✅ | Unlimited |
| A.I. Meet You | 3 | Unlimited | 3 | ✅ | Unlimited |
| Infinite Impermanence | 2 | Unlimited | 3 | ✅ | Unlimited |
| Dark Ruler No More | 2 | Unlimited | 3 | ✅ | Unlimited |
| Dark Infant @Ignister | 2 | Unlimited | 3 | ✅ | Unlimited |
| Cyberse Wicckid | 1 | Unlimited | 3 | ✅ | Unlimited |
| Transcode Talker | 1 | Unlimited | 3 | ✅ | Unlimited |
| The Arrival Cyberse @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Dark Templar @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Decode Talker Heatsoul | 1 | Unlimited | 3 | ✅ | Unlimited |
| Light Dragon @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Wind Pegasus @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Allied Code Talker @Ignister | 1 | Unlimited | 3 | ✅ | Unlimited |
| Accesscode Talker | 1 | Unlimited | 3 | ✅ | Unlimited |
| Firewall Dragon Darkfluid - Neo Tempest Terahertz | 1 | Unlimited | 3 | ✅ | Unlimited |
| Link Spider | 1 | Unlimited | 3 | ✅ | Unlimited |
| Firewall eXceed Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |
| Cyberse Quantum Dragon | 1 | Unlimited | 3 | ✅ | Unlimited |

**Result: ✅ every card within its TCG limit; no Forbidden cards.** OCG statuses are shown for reference only; they do not apply to TCG play.

---

## 16. Card stat quick reference

| Card | Password | Card type | Attribute | Type | Lv/Rank/Link | ATK | DEF |
|---|---|---|---|---|---|---|---|
| Wizard @Ignister | 3723262 | Effect | DARK | Cyberse | 4 | 1800 | 800 |
| Effect Veiler | 97268402 | Tuner | LIGHT | Spellcaster | 1 | 0 | 0 |
| Ash Blossom & Joyous Spring | 14558127 | Tuner | FIRE | Zombie | 3 | 0 | 1800 |
| Droll & Lock Bird | 94145021 | Effect | WIND | Spellcaster | 1 | 0 | 0 |
| Achichi @Ignister | 15808381 | Effect | FIRE | Cyberse | 2 | 800 | 800 |
| Pikari @Ignister | 16020923 | Effect | LIGHT | Cyberse | 4 | 1200 | 600 |
| Backup @Ignister | 30118811 | Tuner | DARK | Cyberse | 3 | 1200 | 800 |
| Hiyari @Ignister | 41306080 | Effect | WATER | Cyberse | 1 | 300 | 400 |
| Bururu @Ignister | 42429678 | Tuner | WIND | Cyberse | 3 | 600 | 1000 |
| Doyon @Ignister | 88413677 | Effect | DARK | Cyberse | 4 | 400 | 1600 |
| Doshin @Ignister | 78751195 | Effect | EARTH | Cyberse | 1 | 100 | 800 |
| Linkslayer @Ignister | 61168637 | Effect | DARK | Cyberse | 5 | 2000 | 600 |
| Nibiru, the Primal Being | 27204311 | Effect | LIGHT | Rock | 11 | 3000 | 600 |
| The Winged Dragon of Ra - Sphere Mode | 10000080 | Effect | DIVINE | Divine-Beast | 10 | -1 | -1 |
| Dark Infant @Ignister | 74567889 | Link | DARK | Cyberse | Link-1 | 500 | — |
| Cyberse Wicckid | 52698008 | Link | DARK | Cyberse | Link-2 | 800 | — |
| Transcode Talker | 46947713 | Link | EARTH | Cyberse | Link-3 | 2300 | — |
| The Arrival Cyberse @Ignister | 11738489 | Link | DARK | Cyberse | Link-6 | 0 | — |
| Dark Templar @Ignister | 97383507 | Link | DARK | Cyberse | Link-3 | 2300 | — |
| Decode Talker Heatsoul | 61245672 | Link | FIRE | Cyberse | Link-3 | 2300 | — |
| Light Dragon @Ignister | 61399402 | Xyz | LIGHT | Cyberse | Rank 4 | 2300 | 1500 |
| Wind Pegasus @Ignister | 98506199 | Synchro | WIND | Cyberse | 7 | 2300 | 1500 |
| Allied Code Talker @Ignister | 39138610 | Link | DARK | Cyberse | Link-5 | 2300 | — |
| Accesscode Talker | 86066372 | Link | DARK | Cyberse | Link-4 | 2300 | — |
| Firewall Dragon Darkfluid - Neo Tempest Terahertz | 64211118 | Link | DARK | Cyberse | Link-5 | 3000 | — |
| Link Spider | 98978921 | Link | EARTH | Cyberse | Link-1 | 1000 | — |
| Firewall eXceed Dragon | 21065189 | Xyz | DARK | Cyberse | Rank 4 | 2500 | 2000 |
| Cyberse Quantum Dragon | 63533837 | Synchro | DARK | Cyberse | 7 | 2500 | 2000 |

| Spell / Trap | Password | Type |
|---|---|---|
| FA.I.ghting Spirit | 28270534 | Normal Spell |
| A.I.dle Reborn | 22933016 | Quick-Play Spell |
| Ignister A.I.Land | 59054773 | Field Spell |
| Cynet Mining | 57160136 | Normal Spell |
| A.I. Meet You | 6552971 | Normal Spell |
| Infinite Impermanence | 10045474 | Normal Trap |
| Dark Ruler No More | 54693926 | Normal Spell |

---

## 17. NOT IN THIS BUILD registry

Cards that were in earlier versions of this deck. **None of them is in the current list**; never assume a copy is run. Their card text is not kept here: if one returns, pull it fresh from the API.

| Card | Was | Cut in | Note |
|---|---|---|---|
| Ghost Belle & Haunted Mansion | ×2 (v1.0), ×1 (v2.0), Main | v3.0 | Weakest fit against the current top decks; replaced by Dark Ruler No More. |

---

## 18. AI error log (this deck lineage)

_No fabrications caught in this build. All card data came from the bulk API pull — nothing was typed from memory._

---

## 19. Changelog

| Version | Date | Notes |
|---|---|---|
| 3.0 | 2026-11-17 | Ghost Belle 1→0; Effect Veiler 3→2; Dark Ruler No More 0→2. Extra Deck unchanged. |
| 2.0 | 2026-11-11 | Doyon 2→1; Ghost Belle 2→1; Wizard 1→2; Ignister A.I.Land 2→3. Extra Deck unchanged. Link Spider's role recorded (owner): Link Material outlet for a Primal Being Token. |
| 1.0 | 2026-10-26 | Initial guide, built from the bulk YGOPRODeck pull. |


_Content refresh 2026-11-12 (no list change, version unchanged): §5 engine roles, §7 additional facts, §8 game plan and sample lines, §11 strengths and §12 weaknesses synced with the site's rewritten visual guide._

_Content refresh 2026-11-17 (no list change, version unchanged): §8 game plan and sample lines, §7 additional facts, §11 strengths and §12 weaknesses synced with the site's visual guide for the 2026-11-17 list; stale references to cut cards removed._

---

**Version 3.0 · list of 2026-11-17 · Main 40 / Extra 15 verified · card data YGOPRODeck API 2026-10-26 (v3.0 additions 2026-11-17) · use this document as ground truth for this build in all future AI analyses.**
