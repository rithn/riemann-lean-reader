---
title: "Guides to the Lean proof of the Riemann hypothesis"
description: "Browse guides and verification reports for Alpöge’s original Lean proof and Sernau’s readable and compact editions."
h1: "Guides to the Lean proof of the Riemann hypothesis"
path: /guides/
target_queries:
  - riemann hypothesis proof explained
  - alpöge riemann hypothesis proof guide
  - riemann hypothesis lean proof explained
  - riemann hypothesis lean proof blueprint
  - who verified the riemann hypothesis proof
  - riemann hypothesis lean proof reading guide
as_of: "15 Dec 2026"
fold_sections: [sernau-reading-help]
---

# Guides to the Lean proof of the Riemann hypothesis

New to the Riemann hypothesis? Start with the [plain-English introduction](/what-is-the-riemann-hypothesis/#simple). To follow Sernau's readable Lean proof, begin with the five statements in Main.lean, then trace classical RH back to the L-function result it uses ([route](/sernau/route/)).

*As of 15 Dec 2026. Each guide shows the date of the version we read.*

## Sernau readable {#sernau-readable}

New to RH? Start with the [plain-English introduction](/what-is-the-riemann-hypothesis/#simple).

## Need help reading the proof? {#sernau-reading-help}

Start with the conclusion, then work back to the estimate that the argument needs. These links follow `grh/`, the readable edition of the rewrite that Luke Sernau produced with colleagues at Anthropic and Claude, based on Levent Alpöge’s proof. The Explorer adapted this reading order with AI assistance from the upstream documentation at `72fead10`. The readable edition credits Claude with writing the Lean text and documentation. [Release README](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/README.md) · [Readable edition README](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/README.md)

1. **Read what Lean proves.** Start with the five declarations in `Main.lean`. Open `Statements.lean` when a declaration points to a named proposition and you want to see its exact hypotheses and conclusion. [Open Main in the reader](https://riemannhypothesissolved.com/sernau/file/Main#riemannHypothesis) · [Pinned Statements.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean) · [Five statements in plain English](/shorter-riemann-hypothesis-proof/#five-statements)
2. **Follow classical RH back one step.** The Explorer’s route starts at `riemannHypothesis` and shows how `New.zeta_zeros_on_line` deduces it from `New.grh`. That result asserts nonvanishing for every Dirichlet character of every positive modulus when Re(s) > ½. The one exception is s = 1 for the principal character, where the L-function has a pole. [Route from Main](/sernau/route/) · [Open New.grh in the reader](https://riemannhypothesissolved.com/sernau/file/New.Reduction.OneSidedBound#New.grh)
3. **Find the estimate behind that result.** `OneSidedBound.lean` uses `star_inequality` and a prime number theorem estimate at a second cutoff to bound a weighted prime-sum remainder from above. The opening comment of `MainInequality.lean` lists the inputs and shows how a common main term cancels. The results index identifies Theorem A (short forms and an index bound), B (near spanning), and C (a lower bound for covolume plus twice the index, in logarithmic terms). [Pinned MainInequality.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) · [Results index](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#the-last-step)
4. **Look up a file or unfamiliar term.** Use the contents to see how `New/` groups the steps of the argument and how `Lib/` groups background results. The upstream guide gives a fuller reading order and a glossary that pairs mathematical terms with Lean names. [File contents](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md) · [Upstream reading guide](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md)

## Sernau readable · Outside guides {#sernau-outside-guides}

{{readable_guides}}

## Sernau compact {#sernau-compact-guides}

[Pinned compact source at 72fead10](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact) · [Shorter-edition verification](/status/#shorter-editions)

{{compact_guides}}

## Alpöge original {#alpoge-original}

Map links and node counts refer to the original archive. The counts show where guides point into the map. [Verification status](/status/)

{{guides}}

## Other tools {#other-tools}

- **riemann.world.** [riemann.world](https://riemann.world/) is a zoomable map of Alpöge’s original Lean files, with their declarations and source.
- **GRH proof explorer (draft).** [GRH proof explorer](https://math.mit.edu/~drew/grhexplorer/) by Andrew Sutherland is a map, dependency graph and search for both editions of Sernau’s shorter proof. The page marks itself as a draft.
- **Zero to Riemann Zeros.** [Zero to Riemann Zeros](https://academy.functorial.inc/courses/riemann) is a free Functorial Academy course of 18 units and 223 exercises that takes a reader with no Lean to the final steps of Sernau’s compact edition. Exercises need an email sign-in. We have not worked through them.
- **Riemann proof map.** [Riemann proof map](https://riemannmap.mireklzicar.com/) by Miroslav Lžičař is a map of Alpöge’s original archive at `40e56bab`, with the declarations each endpoint reaches and the dominator tree of that graph, for the Riemann hypothesis and for Dirichlet GRH. The labels written for it by the author, other than Naskręcki’s blueprint ones, are drafts, in the author’s words.

- **Science Markets: Schoenfeld-bound illustration.** [Science Markets](https://science-markets.github.io/riemann-hypothesis-short-proof/) gives a finite numerical illustration of a consequence linked to the shorter Lean development, with a sieve script. The publisher discloses a prediction-market interest; the illustration is not a proof or a check of the Lean development.

## Suggest a guide

Post to [@SomTheBuilder](https://x.com/SomTheBuilder) on X with the link. We list public guides from named authors or consistent public handles. Authors can ask us to correct how their guide is described.

## Changelog

- **23 Nov 2026.** First version, with 11 guides.
- **24 Nov 2026.** One list of 10 guides instead of two groups. Nine have their own page, with links to the nodes of the map they cite.
- **24 Nov 2026, evening.** 13 more guides, 23 in all, 22 with their own page. A guide carries an AI label when its author says AI was used, and we quote the author: "AI-written" where the words say AI wrote or generated the text, "AI-assisted" where they say AI helped. One guide is labelled "AI-assisted (repository history)" because its commit history says so. Each guide shows how many nodes of the map it names, 0 included.
- **27 Nov 2026.** Added Nelson’s exercise sheets and Bolan’s manuscript; recorded Hexagon v2 for Zhang’s note; listed Sutherland’s GRH proof explorer under Other tools.
- **29 Nov 2026.** Added the original-archive roadmap organized by Jizhou Guo, Ye Yu’s readable-edition exposition, Jin’s compact-edition manuscript, Rubinstein’s outline and Adriazola’s readable-edition reconstruction. Updated the Tam handbook to v1.0.1, Naskręcki’s write-up to edition 33 and Nelson’s exercise sheets to the 28 November snapshot.
- **29 Nov 2026, later.** Every guide now shows one date, for example "Version of 28 Nov 2026": the date of the version we read. A "Version read" line appears only where the author numbers the version. Every guide has a Licence line, "Licence: none stated" where the author gives none.
- **29 Nov 2026, evening.** Added Vincent Liu’s 497-page exposition *The Rhythm of Primes* and Yutian Li’s 660-page exposition, both written from Sernau’s readable edition and listed on every readable group page they link to, and Nihar Gargava’s two-page summary of the proof (snapshot of 29 November). Updated Rubinstein’s outline to version 1.5.1 (with his longer statement on AI use), Naskręcki’s write-up to edition 34, Nelson’s exercise sheets to the 29 November snapshot and the Guo roadmap to the repository’s v46 (1,687 pages; the Zenodo record is still v45). Added Adriazola’s 73-page manuscript as a companion to his readable-edition guide, and Zero to Riemann Zeros and the Riemann proof map under Other tools. Every list of guides now shows the latest version first.

- **1 Dec 2026.** Added Longteng Wang’s monograph, Dabi Wei’s exposition and Artur Flamandzki’s note; updated Jin’s manuscript and Nelson’s exercise sheets and linked Adriazola’s newer manuscript while keeping its earlier map citations. Added Science Markets under Other tools and a Weil-representation background link to Gargava’s guide.
- **2 Dec 2026.** Added Baiying Liu’s 603-page written proof of the Riemann hypothesis (arXiv v1 of 27 November), which follows Sernau’s shorter arrangement without the Lean files. The author lists Codex and Claude as aids for drafting, references, reasoning and auditing. Its arXiv file was replaced on 1 December by a different paper, so we pin v1.
- **4 Dec 2026.** Updated Jin’s manuscript (a corrected introduction), Naskręcki’s compact-edition handout (edition 35) and Nelson’s exercise sheets (3 December snapshot, with recounted readable-edition citations); linked Naskręcki’s layered browser. Noted Jesús Vilela’s report of a character-counting error in Proposition 17.21 of Adriazola’s 297-page reconstruction, which the repository’s later manuscript replaces with a multiplicity argument; this concerns the reconstruction, not the Lean proof.

- **8 Dec 2026.** Added Simkin’s five-tome exposition and Eto’s illustrated companion to Sernau’s readable edition. Neither cites Lean files or declarations.

- **15 Dec 2026.** Updated Guo’s roadmap to v47, Li’s exposition to 8 December, Nelson’s workbook, Rubinstein’s zeta guide and Rubinstein’s outline to 1.5.15.
