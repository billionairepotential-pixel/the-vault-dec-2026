# The Vault

A Yu-Gi-Oh! deck collection: 21 decks in six chapters. **December 2026 edition.**
Live site: https://billionairepotential-pixel.github.io/the-vault-dec-2026/

Earlier editions stay online, unchanged:

- November 2026: https://billionairepotential-pixel.github.io/the-vault-nov-2026/
- October 2026: https://billionairepotential-pixel.github.io/the-vault/

## Updating a deck

1. Export the deck from your simulator as a `.ydk` file.
2. On GitHub, open the `ydk` folder, choose **Add file → Upload files**, and upload it with the deck's existing file name (for example `ignister.ydk`), replacing the old one.
3. Commit. That's it.

About two minutes later the site has been rebuilt. The deck's decklist, card counts, Extra Deck breakdown and hand odds are updated, and its "List updated" date is set to that day. The build also adds card text for any card that is new to the deck, and fresh offline copies appear on the [offline release](https://github.com/billionairepotential-pixel/the-vault-dec-2026/releases/tag/offline).

Open the **Actions** tab and click the latest run to see its summary. It lists what changed and anything that needs a human look, for example:

- card text imported from YGOPRODeck that should be checked against Konami's database
- new cards that aren't sorted into the hand-odds roles yet
- decks whose ratings in the collection report are older than their list
- banned or over-limit cards

If a run fails (a red ✗), the live site is left as it was. The summary says what to fix.

## How decks are scored (since 8 December 2026)

Every build re-scores every deck the same way, so a list change is scored like the rest of the collection with no extra steps.

1. **Hand test.** The build works out, exactly over every possible hand, how often the deck:
   - builds its full board going first against an opponent holding a normal number of hand traps (12 in 40 cards), and plays through at least one;
   - opens a strong going-second hand: a play, a board breaker and two or more interaction cards;
   - opens a play plus interaction: one or two cards that work going first, and two or more going second.

   It uses each deck's role lists in `content/analysis.json` (starters, engine pieces, interaction and **breakers**, now named card by card). Cards that do nothing going first are listed in `DEAD_GOING_FIRST` in `build/build.py`.
2. **Going first, going second and interaction** blend your written rating 50/50 with the hand test, on fixed scales (full board through hand traps: 50% = 5.5, 100% = 9.5; strong going-second hand: 20% = 5.5, 75% = 9.5; interaction: half going first, half going second, see `build/build.py`). Write your own judgment in `g1` and `g2`. Write `int` for **board and engine interaction only**: what the deck's standard going-first end board can do on the opponent's turn (on-field negates, Quick Effects, Set cards, locks; 9.0 = three or more interruptions or a full lock, 8.0 = two strong ones, 6.5 = one or only soft disruption). Hand traps belong to the hand test, not this rating. The page shows the written rating, the hand-test rating and the blend.
3. **Same spread for every category.** Each rating is measured against fixed December 2026 reference values (`model.reference`), so a wide-ranging category like meta can't outweigh its weight, and one deck's score never shifts when another deck changes.
4. **Weights:** going first 17%, going second 17%, consistency 14%, ceiling 12%, floor 12%, interaction 12%, resilience 10%, meta fit 6%. **Turn versatility** (the weaker of going first and going second) makes up 10% of the score, so a deck can't hide one bad side of the coin flip.
5. The result is shown on the same scale as before, and the letter tier (A 7.70+, B+ 7.50+, B 6.60+, C below) follows from it.

**When you update a deck:** sort any new card into the role lists (the build lists cards that aren't sorted), add it to `breakers` if it breaks boards, and review the deck's written ratings. If your written going-first or going-second rating is 1.5 or more away from the hand test, the build flags it. Change the rating, or keep it and give the reason under `"anchorNotes": {"g2": "..."}` (or `g1`) for that deck; the reason is shown on the page and the flag stops.

To change the weights, versatility share or reference values, edit `model` at the top of `content/analysis.json`. Leave `model.reference` alone unless you mean to re-base every score.

## Changing text on the site

| To change | Edit |
|---|---|
| Chapter titles, definitions and intros; deck names, labels, taglines, best opening hands | `content/decks.json` |
| Collection report: ratings, verdicts, hand-odds roles (starters, pieces, interaction, breakers), scoring model | `content/analysis.json` |
| Deck notes (engine, combo lines, strengths, weaknesses) | `content/notes.json` |
| Factoids page: playstyle definitions and which playstyle each deck is filed under | `content/playstyles.json` |
| Factoids page: anime eras, which decks belong to each, and archetype debut dates | `content/eras.json` |
| Factoids page: the hand-trap staples that get counted | `HAND_TRAPS` near the top of `build/build.py` |
| Card text in the decklist viewer | `data/cards.json` |
| "What changed" section on the home page (assessment, per-deck summaries) | `content/changes.json` |
| Layout, styles and behaviour | `build/template.html` |

Don't edit `index.html` or `content/decklists.json` directly. The build rewrites both from the files above.

Photos go in `art/` (deck photos) and `cards/` (card photos) at full quality. The build makes smaller copies in `web/` for the live site, so it loads quickly; don't edit `web/` by hand.

## Brother's Decks (guest chapter)

The `guests` block at the end of `content/decks.json` is a separate page for my brother's decks (Aromage Rikka, D/D/D, Odd-Eyes Z-ARC). Their lists come from `ydk/aromage-rikka.ydk`, `ydk/ddd.ydk` and `ydk/odd-eyes-z-arc.ydk` and their photos from `art/`, and they update the same way as any other deck: upload a new `.ydk` with the same file name. Guest decks have decklists, card text and `.ydk` downloads, plus their own analysis and factoids at the bottom of their page: they are scored with the same model and hand test (ratings, verdicts and role lists under `"guests"` in `content/analysis.json`), shown with where they would place among the collection, and counted the same way as the Factoids page (playstyles under `"guests"` in `content/playstyles.json`, anime eras and debut dates under `"guests"` in `content/eras.json`). They stay out of the collection's ranking and Factoids page, and the home page still counts twenty-one decks. Each also has a visual guide: its slides are under the deck's slug in `data/guides.json` (written from the brother's reference guides), and its card pictures are a sprite sheet in `cards/<slug>.webp` made from YGOPRODeck's card images (280×408 per card, 8 per row). To add a guest deck, add it to `guests.decks` with its own slug and put its `.ydk` and photo in `ydk/` and `art/`.

## Reference guides

Every deck card links to its reference guide in two formats, kept in `reference-guides/`:

- `<slug>_referenceGuide.pdf` — **for personal viewing** (opens in the browser).
- `<slug>_referenceGuide_forClaudeAi.md` — **for future AI uploads**: give this file to an AI so it understands the deck.

To update a guide, replace both files with the same names (the slug is the deck's slug in `content/decks.json`, e.g. `horus-mitsurugi`). The build reads the version from the Markdown title line (`(v8.0)`) and the file sizes, and warns when a deck is missing either file. The offline copies link to these files on the live site instead of including them.

## Ideal end board

Each collection deck card shows an **Ideal end board** under "Best opening hand": the board its main going-first line ends on, taken from the deck's reference guide (the label names the line). It lives in `content/decks.json` as `endBoard`:

```json
"endBoard": {"line": "Line A", "cards": [{"n": "Card name", "z": "field"}], "note": "What the board does on their turn."}
```

`z` is `field`, `set`, `hand`, `gy` or `xd` (face-up in the Extra Deck). Brother's Decks use the same fields, plus `keyCards` for the best opening hand. The build warns if a card isn't in the deck. When a deck's combo lines change, update this too.

## Flyers

Each deck (the collection and the Brother's Decks chapter) shows its flyers on its card: the portrait **Deck Profile** and the two-slide **alternate flyer** (title slide, then decklist slide). Click a preview to view it full screen, or use ↓ to download it.

- Files: `flyers/<deck-id>/profile.webp`, `alternate-1.webp` (title slide) and `alternate-2.webp` (decklist slide). They are WebP at quality 82, full resolution.
- To replace one, save the new image over it as `.webp` with the same name. The build makes the small previews in `web/flyers/` itself.
- Offline copies include the previews and link to the live site for the full-size flyers.

## Offline copies

The [offline release](https://github.com/billionairepotential-pixel/the-vault-dec-2026/releases/tag/offline) always has the latest:

- **The-Vault-offline-standalone.html**: one file that opens anywhere, with smaller photos built in.
- **The-Vault-offline-package.zip**: unzip it and open `index.html`. This copy keeps the full-quality photos.

## Building on your own computer (optional)

```
pip install Pillow
python build/build.py --dist dist
```
