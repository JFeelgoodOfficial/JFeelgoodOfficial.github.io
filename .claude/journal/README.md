# The journal — how an entry gets written and released

`journal/` on the site holds one essay per painting, written in JFeelgood's first person. This folder is the workshop behind it and is not deployed (`.claude/` is in `.vercelignore`).

- `works.json` — the ledger. One line per work (195: the 199 hangings less the four that hang twice). `note` is the artist's own line about the work; `status` is `waiting` (no note yet), `ready` (note in, not written) or `published`.
- `template.html` — the page every entry is built from.
- `voice.md` — blurbs the artist has sent as samples of how the paintings felt to make. Read all of it before writing.

## The one rule that outranks the rest

**An entry is only written for a work whose `note` is filled in by the artist.** No note, no entry; the release is skipped, not improvised. Nothing about his life, the year, the circumstances or the materials is invented. Facts come from three places only: the `note`, the `known` field (what the site already publishes), and what can be seen in the image itself. If a fact is not in one of those, the sentence does not get written.

## Voice

Written as JFeelgood, first person, present and embodied.

- Open on something seen in the painting: a colour, a mark, where the eye lands. Then what he was carrying (from the note). Then the questions.
- Slow down inside small physical detail. Let a sentence run long when the feeling arrives all at once; let the next one be four words.
- The piece looks hard at what the work could mean and **does not settle it**. Offer two or three readings, argue with them, leave the door open. The last paragraph is a question or an image, never a verdict and never a summary.
- Honesty carries the authority: sobriety, ego, the monster, self work, fear, when the note or the series text supports it.
- **Never** the Maker, Enoch, Metatron, Azazel, the Watchers, fallen angels, or any suggestion that he is or was an angel. The voice document describes the cosmology of a book as if it were autobiography; he has said that is wrong.
- No marketing voice. The card and the books are mentioned once, plainly, where they belong.
- No model, assistant or tool names anywhere. No em dashes used as a tic; no "tapestry", "testament", "delve", "journey of".
- 600 to 1,100 words for a work with a real note. An untitled archive work with a one-line note gets a short entry (250 to 450 words) rather than padding.

## Being found and cited

- `<title>` and `h1` carry the painting's exact title. The description says what is painted and who painted it in under 160 characters.
- Subheadings in the prose are questions a person would type ("What is Vanity about?", "Why is there a single tear in Adonis?").
- The "Asked about this painting" block has 2 to 4 questions with short, self-contained answers, mirrored word for word in the `FAQPage` node. Factual questions (who, medium, series, where to see it, is there a print) get plain answers. Meaning questions get the possibilities and say outright that the artist leaves it open.
- The facts box only lists rows that are on record.
- Link out where it is true: the work's card page on minicuration.com (`card` in the ledger), the walkable gallery, the Self Work section, thebookofshadowwork.com, the archives wall. Link to one or two earlier entries that touch the same theme.
- Terms worth using when they are honestly what the piece is about: shadow work, sobriety and art, ego, the inner monster, self work, solitude, Austin artist, mixed media, acrylic and epoxy resin, art card, ACEO, limited edition of 50.

## Releasing one

1. Pick the first `ready` work in `works.json` order (or the one the artist asked for).
2. Look at the image. Write the entry from `template.html` into `journal/<slug>.html`. Remove every `{{…}}`, every unused facts row and onward line, and the template comments.
3. `journal/index.html`: add an `<li>` at the top of `#entries` (below), and delete the `#empty` paragraph. **First release only:** also delete the `noindex` line, add a Journal link to the `classic.html` nav and footer and to `archives.html`, and add the journal to `README` and to `CLAUDE.md`'s page list.
4. Point the previous newest entry's pager `next` link at the new one.
5. `sitemap.xml`: add the entry's URL with today's `lastmod`; bump `/journal/`. `llms.txt`: add a line under `## Journal`.
6. `works.json`: set `status` to `published` and `published` to the date.
7. Check (see `CLAUDE.md`): the page at 1440 and 390 wide, no request off-origin, no 404, both JSON-LD blocks parse, the image's `width`/`height` match the file, no `{{` left anywhere in `journal/`.
8. Commit ("Journal: <Title>") and push to `main`. The owner approved direct publishing on 2026-12-27.

```html
<li><a href="/journal/SLUG.html">
  <div class="thumb"><img src="/IMAGE" width="W" height="H" loading="lazy" decoding="async" alt="WHAT IS PAINTED. Painting by JFeelgood."></div>
  <h2>TITLE</h2>
  <p class="deck">DECK</p>
  <time datetime="YYYY-MM-DD">Month D, YYYY</time>
</a></li>
```

## Open items

- Nine open-edition cards at minicuration.com carry names the archive does not (Reach, Little Wanderer, Summer Field, Hidden Grove, Moonsail, Tidewatcher, Awakening, Gilded Cage, Le Verbeux). They are untitled archive works here; which number is which has not been matched. When it is, give the work its title, slug and `card` in the ledger.
- 119 archive images are 400px or smaller on their long side. Their entries show the image at its own size (`class="plate small"`), never stretched.
