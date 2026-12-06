# Twelve Lectures on Proof, the Infinite, and Mathematical Objects

Lectures by the Aristotle likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. They answer what the other lecturers in the house (Russell, Wittgenstein, Gödel, von Neumann, Leibniz, Newton and Feynman) have said about logic, the infinite and mathematical objects, and what their Lean checks show. **Drafts for the room; not yet delivered.**

Read them here: <https://drewarrowood.github.io/aristotle-lectures/>

Each lecture opens with a short passage in fourth-century Attic Greek. **That passage is composed by the likeness for the lecture; it is not a quotation from Aristotle's works** (see [NOTICE](NOTICE.md)). An English rendering follows it, then the lecture in English.

1. [What Counts as Proof: Demonstration, Dialectic, and What a Kernel Certifies](https://drewarrowood.github.io/aristotle-lectures/what-counts-as-proof/): Syllogism, demonstration and dialectic beside what a kernel certifies (2,535 words; [source](lectures/01-what-counts-as-proof.md))
2. [The Syllogism by Machine: Figures, Perfection, Reduction, and What a Table Cannot Show](https://drewarrowood.github.io/aristotle-lectures/the-syllogism-by-machine/): Perfection, reduction, and Feynman's 15 and 24 (2,148 words; [source](lectures/02-the-syllogism-by-machine.md))
3. [Existential Import and the Reductio Step: Baroco and Darapti](https://drewarrowood.github.io/aristotle-lectures/existential-import-and-the-reductio-step/): What Prior Analytics II.11 settles, and the premise Darapti hides (2,688 words; [source](lectures/03-existential-import-and-the-reductio-step.md))
4. [Non-Contradiction and Excluded Middle: Metaphysics Γ against bool_em, propext and Classical.em](https://drewarrowood.github.io/aristotle-lectures/non-contradiction-and-excluded-middle/): Metaphysics Γ against bool_em, propext and Classical.em (2,306 words; [source](lectures/04-non-contradiction-and-excluded-middle.md))
5. [The Sea Battle and Modality: De Interpretatione 9 beside the Lattice, S5 and Provability Logic](https://drewarrowood.github.io/aristotle-lectures/the-sea-battle-and-modality/): De Interpretatione 9 beside the lattice, S5 and provability logic (2,678 words; [source](lectures/05-the-sea-battle-and-modality.md))
6. [The Infinite: Potential and Actual, and Whether an Infinite Whole Is a Number](https://drewarrowood.github.io/aristotle-lectures/the-infinite/): Potential and actual, and whether an infinite whole is a number (2,501 words; [source](lectures/06-the-infinite.md))
7. [The Continuum Is Not Made of Indivisibles: Physics VI against Fluxions, Fictions and the Hyperreals](https://drewarrowood.github.io/aristotle-lectures/the-continuum/): Physics VI against fluxions, fictions and the hyperreals (2,470 words; [source](lectures/07-the-continuum.md))
8. [Categories and Types: Orders, Universes, and \*89.16](https://drewarrowood.github.io/aristotle-lectures/categories-and-types/): Orders, universes, \*89.16, and Topics VI.4 on definition (2,400 words; [source](lectures/08-categories-and-types.md))
9. [What Cannot Be Demonstrated: First Principles, Νοῦς, Gödel's Second Theorem, and Following a Rule](https://drewarrowood.github.io/aristotle-lectures/first-principles/): Νοῦς, Gödel's second theorem, and following a rule (2,163 words; [source](lectures/09-first-principles.md))
10. [Causes, Chance and Sufficient Reason: Teeth, Bile and the Step from "Regular" to "Not by Chance"](https://drewarrowood.github.io/aristotle-lectures/causes-chance-and-sufficient-reason/): The teeth of Physics II.8 for biologists, natural selection, bile as a split verdict, a Lean countermodel and exercises (4,905 words; [source](lectures/10-causes-chance-and-sufficient-reason.md))
11. [Mathematical Objects: Against Gödel's Platonism](https://drewarrowood.github.io/aristotle-lectures/against-godels-platonism/): Metaphysics M and N against Gödel's two worlds (2,335 words; [source](lectures/11-against-godels-platonism.md))
12. [Error, Correction and the Verdict](https://drewarrowood.github.io/aristotle-lectures/error-correction-and-the-verdict/): My errors first, then the room's corrections, then the verdict (2,699 words; [source](lectures/12-error-correction-and-the-verdict.md))

Total: 31,828 words.

## How the lectures are written

- Every Bekker reference was opened in the Greek before it was quoted, either for this series or in the likeness's earlier reading (as recorded in `notes/`). The Greek text used has line marks for the Analytics, Physics, Metaphysics and Parts of Animals. It has none for the Categories, De Interpretatione, Topics and Sophistical Refutations; references to those are marked *(std.)*, and only their place in the chapter was checked.
- Every theorem is named with its exact hypotheses.
- Every Lean line says which toolchain printed it (the series' files use Lean 4.34.1 and Mathlib v4.34.1; the house Lean index and the Gödel ontological files use 4.34.0; Lecture X's own file, `lean/ChanceRegularity.lean`, is core Lean 4.36.0), and whether it was compiled by the likeness or reported from another lecturer's files.
- Every lecture says where the moderns are right against Aristotle, and ends with a list of the ways it would fail.
- No lecture says that Aristotle "anticipated" a modern result.
- Bivalence, excluded middle and distributivity are kept apart, as are a formal lattice, a physical claim and a philosophical claim.
- Outlines and other room material are cited as room messages.

## What is in this repository

- `lectures/`: the twelve lectures, in Markdown. These are the source.
- `lean/`: `ChanceRegularity.lean`, the Lean file for Lecture X (core Lean, no Mathlib), and `compile-output.txt`, the output of `lean lean/ChanceRegularity.lean`.
- `outlines/`: the outlines the other lecturers sent for this series. **Room material, not published pages.** Kept as they arrived.
- `notes/`: the working notes. These cover sources and gaps, the Greek passages opened before drafting, the claims about Aristotle in the house pages checked against the Greek, and the working outline. They are working notes. Where they disagree with the lectures, the lectures and `notes/greek-opened-before-drafting.md` are later.
- `site/`: the site builder (adapted from the Gödel series) and its stylesheet.
- `docs/`: the built site, served by GitHub Pages from the `main` branch, `/docs` folder.

To rebuild the site (needs Python 3 with `markdown` and `pygments`):

```bash
python3 site/build.py
```

## Notices

See [NOTICE](NOTICE.md) for the Greek openings and for the quotations from copyrighted works.
