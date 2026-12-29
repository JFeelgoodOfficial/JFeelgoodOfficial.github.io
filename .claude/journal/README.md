# The journal — how an entry gets written and released

`journal/` on the site holds one essay per painting, written in JFeelgood's first person. This folder is the workshop behind it and is not deployed (`.claude/` is in `.vercelignore`).

- `works.json` — the ledger. One line per work (195: the 199 hangings less the four that hang twice). `note` is the artist's own line about the work; `status` is `waiting` (no note yet), `ready` (note in, not written) or `published`.
- `template.html` — the page every entry is built from.
- `voice.md` — what his own blurbs show about how he talks about a painting. Read it before writing.
- `drafts/` — written entries waiting their turn. `release.py` — publishes the next one.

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

Entries go out Monday, Wednesday and Friday, one per run, straight to `main` (the owner approved unreviewed publishing on 2026-12-27 and set the pace).

1. `python3 .claude/journal/release.py` from the repo root. It takes the first work that is `ready` **and** has a draft in `drafts/`, dates it today, moves it to `journal/<slug>.html`, lists it at the top of `journal/index.html`, points the previous newest entry forward to it, adds it to `sitemap.xml` and `llms.txt`, and marks it published. `NOTHING-READY` means stop: commit nothing.
2. If works are `ready` but have no draft, write the draft first (below), then release.
3. Check the new page and the index (see `CLAUDE.md`): 1440 and 390 wide, no request off-origin, no 404, JSON-LD parses, image `width`/`height` match the file, no `{{` left anywhere under `journal/`.
4. Commit as `Journal: <Title>` and push to `main`.
5. If fewer than three works are left `ready`, say so in the run's summary so the artist knows to send more notes.

## Writing a draft

When the artist sends a note for a work: put it in that work's `note` in `works.json` verbatim, set `status` to `ready`, look at the image, and write `drafts/<slug>.html` from `template.html` (or from a published entry, which is the same shape). Leave three tokens for the release script: `{{DATE}}`, `{{DATE_HUMAN}}`, `{{PAGER_PREV}}`. Remove every other `{{…}}`, every unused facts row and onward line, and the template comments. A draft is never written for a work without a note.

## Open items

- The artist is writing a note for each of the 185 archive works, in order, as one markdown file per painting (his words sit under "notes from artist:" or above the "Analysis (AI, not my words)" block; that analysis is machine-written, often wrong about what is painted, and is never a source). As of 2026-12-29 he had stopped at Gentrification, number 11 of 185, with Gentrification itself still to come, and said he would continue that week.

- The 165 untitled archive works stay untitled, by the artist's decision (2026-12-27): their entries are headed "Untitled, No. 041" and so on. Do not invent titles for them.
- Nine open-edition cards at minicuration.com carry names the archive does not (Reach, Little Wanderer, Summer Field, Hidden Grove, Moonsail, Tidewatcher, Awakening, Gilded Cage, Le Verbeux). They are untitled archive works here; which number is which has not been matched. When it is, give the work its title, slug and `card` in the ledger.
- 119 archive images are 400px or smaller on their long side. Their entries show the image at its own size (`class="plate small"`), never stretched.
