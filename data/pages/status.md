---
title: "Has the Riemann hypothesis been solved? Proof status"
description: "Status of Levent Alpöge’s Lean proof of the Riemann hypothesis as of 4 Dec 2026: what was checked, by whom, and what is still open (peer review, Clay)."
h1: "Has the Riemann hypothesis been solved?"
path: /status/
target_queries:
  - is the riemann hypothesis solved
  - has the riemann hypothesis been solved yet
  - riemann hypothesis status
  - riemann hypothesis update latest
  - riemann hypothesis solved confirmed
  - riemann hypothesis lean proof verified
as_of: "15 Dec 2026"
---

# Has the Riemann hypothesis been solved?

As of 4 Dec 2026, Alpöge's Lean proof of the Riemann hypothesis has been [machine-checked and independently re-checked](/how-we-know/) (assuming the Lean kernel and checkers are free of bugs); no peer-reviewed paper has been announced, and Clay still lists the problem as ["Active"](https://www.claymath.org/millennium/riemann-hypothesis/).

| Question | Status | Source |
|---|---|---|
| Does the theorem state the Riemann hypothesis? | Matched to Mathlib's statement, 21 Nov | [Joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) |
| Was the proof checked? | Accepted by Lean's kernel and independent checkers (MIT, Waterloo) | [MIT](https://math.mit.edu/~drew/grh/) · [Waterloo](https://mrubinst.github.io/grh-lean-verification/) |
| Could a checker bug make it wrong? | Not ruled out; independently written checkers agree | [How we know → What you have to trust](/how-we-know/#what-you-have-to-trust) |
| Peer-reviewed paper? | None announced (checked 4 Dec) | [Alpöge's note](https://alpo.ge/remark.pdf) |
| Clay Millennium Prize? | Problem listed "Active" (checked 4 Dec) | [Clay problem page](https://www.claymath.org/millennium/riemann-hypothesis/) · [Prize rules](https://www.claymath.org/millennium-problems/rules/) |
| Sernau's shorter versions? | Both accepted by MIT's checks | [MIT shortgrh](https://math.mit.edu/~drew/shortgrh/) |
| Masullo's separate claim? | Gaps recorded | [Formalization README](https://github.com/mccorvie/riemann-masullo/blob/9c791d74a81f1191d900e6d96f1270acee9b033e/README.md) · [/press/#masullo-gaps](/press/#masullo-gaps) |

“No paper announced” is our page’s search finding, not a claim established by Alpöge’s note alone. The prize row reports Clay’s problem label, not a prize decision. Masullo’s row concerns his separate manuscript, not Alpöge’s proof; see [our account](/press/#masullo-gaps).

## What changed

- **30 November 2026.** Clay’s president Martin Bridson discussed the prize rules and AI-assisted solutions. [Publication and the Clay prize](#publication-and-the-clay-prize)
- **28 November 2026.** A kernel-replay failure on the community repository’s `main` branch (issue #7560, opened 26 Nov) was fixed by PR #8358, merged at 13:53 UTC. Contributors report that stock `leanchecker`, nanoda, con-leche and con-ron now accept `main`. It never affected the original archive or Sernau’s pinned `72fead10`. [Dated details](/timeline/#nov-28)

- **27 November 2026.** Zoltán Gábor Molnár reports a sandboxed paranoid Comparator run on the compact edition. [Shorter-edition checks](#shorter-editions)

- **27 November 2026.** Sutherland reported that paranoid Comparator accepted a Lean equivalence between RH and Schoenfeld’s explicit bound, and the bound derived using the compact edition. The checks finished on 26 November. [MIT report](https://math.mit.edu/~drew/shortgrh/#schoenfeld) · [Dated details](/timeline/#nov-26)

- **26 November 2026.** Andrew Sutherland reported full paranoid Comparator passes for both of Luke Sernau’s shorter editions. [MIT results](https://math.mit.edu/~drew/shortgrh/) · [Shorter-edition checks](#shorter-editions)
- **26 November 2026.** Michael Rubinstein’s Waterloo team reported a paranoid Comparator pass for the compact edition. Sho Sonoda reported standard Comparator passes for both editions. [Shorter-edition checks](#shorter-editions)
- **25 November 2026.** Sutherland’s Comparator run on the original proof export passed the statement, axiom and kernel checks. [MIT verification log](https://math.mit.edu/~drew/grh/)

See the [timeline](/timeline/) for the full dated record or [follow updates via RSS](/changelog/feed.xml).

{{newsletter}}

## Check the evidence

- [How the proof was checked](/how-we-know/) explains the statement comparison and independent checks.
- [Compare the shorter editions and their verification results](/shorter-riemann-hypothesis-proof/#verification).
- [Is the proof a tautology?](/faq/#tautology) covers the objection and the verifiers’ response.
- [Sutherland’s MIT verification guide](/guides/sutherland/) and [Rubinstein’s Waterloo verification guide](/guides/rubinstein-check/) collect the original-archive checks.
- [Guides to reading the Lean proof](/guides/) cover the original and shorter editions.
- [Rubinstein’s outline of the shortened proof](/guides/rubinstein-sernau/) is a 45-page study guide to Sernau’s shortened proof in fifteen steps, written with Claude, Codex and Gemini. It explains the proof and takes three theorems from the Lean development.

## What was released

- On 20 Nov 2026 Levent Alpöge posted a four-page note and a 14-part archive of Lean files on his personal website. ([note](https://alpo.ge/remark.pdf))
- The archive holds 175,187 Lean files and about 17.4 million lines (17,374,215). ([verification notes](https://github.com/leanprover-community/riemann-hypothesis/blob/main/verification/NOTES.md))
- `Main.lean` proves five theorems, two formulations of the classical Riemann hypothesis and three statements about Dirichlet L-functions. The two RH formulations use Mathlib's statement and an explicit statement about zeta zeros. For Dirichlet characters of every modulus, the L-functions have no zeros to the right of the critical line, with the pole at `s = 1` excluded for the trivial character, and all zeros in the critical strip lie on the critical line. A third statement gives the critical-strip result for primitive characters. ([pinned `Main.lean`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean), [Sutherland](https://math.mit.edu/~drew/grh/))
- Alpöge is a mathematician at Anthropic and a junior fellow of the Harvard Society of Fellows. ([his site](https://alpo.ge/)) His note says: "I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis." ([note](https://alpo.ge/remark.pdf))

Axiom Math’s separate, conditional Lean proof for totally real and CM fields (29 Nov) is a different result and is not covered here. [How does it compare?](/faq/#other-results)

Liu and Richey report a separate Lean development for Dedekind zeta functions of totally real and CM fields. On 10 December 2026, their merged revision formalized the two remaining literature inputs; its README reports that the target theorems depend only on Lean's three standard axioms. [Merge PR #12](https://github.com/liubaiying101/extended-riemann-hypothesis-totally-real-CM/pull/12) [Historical pinned README](https://github.com/liubaiying101/extended-riemann-hypothesis-totally-real-CM/tree/3f71ab605565308bf9434b48fa0ca38173072cf0)

On 12 December 2026, OpenAI released a separate Lean development and preprint claiming the extended Riemann hypothesis for Dedekind zeta functions of every number field. Andrew Sutherland and Michael Rubinstein report successful checks of specified formal statements at commit `0a7d702`; whether those statements express the papers' claims is a separate question. [Release](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) · [Challenge](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean) · [Sutherland](https://math.mit.edu/~drew/erh/) · [Rubinstein](https://github.com/mrubinst/openai-erh-lean-check/blob/d6688059aef3c856f3b6b372d318e895600049f2/index.html)

In early December, Levent Alpöge announced further claims with an anonymous co-author and released Lean statements. Lean files for a separate batch appeared on Andrew Sutherland's MIT page on 14 December. For its extended-RH target, Sutherland reports a sandboxed build, statement comparison and checker runs; whether the formal statements say what was intended remains a separate question. [Announcement](https://x.com/__alpoge__/status/2130080183470411888) · [MIT report](https://math.mit.edu/~drew/alpoge-anon-claude/) · [Target](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) · [Bridges](https://math.mit.edu/~drew/alpoge-anon-claude/bridges/)

## What was verified

Independent checkers have verified both the original 20 November release and Luke Sernau’s two shorter editions of 25 November.

### Shorter editions (Sernau, 25 November) {#shorter-editions}

The readable (`grh/`, 803 modules) and compact (`grh-compact/`, 794 modules) editions prove the same five theorems as the original, on Lean v4.35.0 and Mathlib commit `56a00585`. Every check below used the pinned commit `72fead10`. [Release and five-statement comparison](/shorter-riemann-hypothesis-proof/) · [Pinned source](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)

| Check | Who | Result |
|---|---|---|
| Full compile (Lean v4.35.0, Mathlib `56a00585`) | Andrew Sutherland (MIT), sandboxed; Michael Rubinstein (Waterloo), compact only; Sho Sonoda | Both editions compile with no errors |
| Kernel replay of every module (`leanchecker`) | Sutherland; Rubinstein, compact only | Readable 803 of 803, compact 794 of 794 accepted |
| Axioms used | Sutherland | Only `propext`, `Classical.choice`, `Quot.sound`, in both editions |
| Exports made on two machines, compared | Sutherland | Byte-identical, both editions |
| Statement comparison (`--compare`), con-leche and con-ron | Sutherland | All five theorems accepted, both editions |
| nanoda, con-leche and con-ron on the full export | Sutherland | All accept, both editions |
| Sandboxed `lake comparator --paranoid` | Sutherland | “Your solution is okay!” for both editions on 26 November. Compact passed on two machines. Readable passed on one; on the other, the operator stopped lean4lean at a memory threshold, so that run has no verdict. |
| `lake comparator --paranoid`, sandbox disabled | Rubinstein, compact only | Passed, 26 November, 05:34 UTC |
| Sandboxed `lake comparator --paranoid` | Zoltán Gábor Molnár, compact only | Molnár reports a pass on an AArch64 DGX Spark, completed 27 November. His archived log records seven accepting checker invocations and exit code 0; nanoda ran twice. The whole Comparator run took 3 h 47 min 15 s. [Paper](https://arxiv.org/abs/2611.39024v1) · [Archive](https://zenodo.org/records/24615971) |
| Standard Comparator v4.35.0 | Sonoda | Lean’s default kernel and nanoda accept both editions |

Sutherland and Rubinstein ran their checks with Claude Code. Waterloo’s cluster blocks the sandbox, so its run lacks the sandbox guarantee that MIT’s has. The joint certification below concerns the original release. [Sutherland (MIT), updated 27 November at 17:27 UTC](https://math.mit.edu/~drew/shortgrh/) · [Rubinstein (Waterloo)](https://mrubinst.github.io/grh-lean-compact-check/) · [Sonoda](https://shosonoda.github.io/lean-rh-alpoge/grh.html#grh-comparator) · [Compact verification walkthrough](/how-we-know/#verify-compact)

### Original release (20 November) {#original-checks}

| Check | Who | Result |
|---|---|---|
| Full compile (Lean v4.33.1, Mathlib v4.33.1) | Andrew Sutherland (MIT); Michael Rubinstein (Waterloo) | 175,187 of 175,187 modules, zero errors |
| Sandboxed rebuild, no network, separate machine | Sutherland | Passes; its export is identical to the published one |
| Kernel replay of every module (`leanchecker`) | Sutherland; Rubinstein | 175,187 of 175,187 accepted |
| nanoda, an independent kernel in Rust, on the full export | Sutherland; Rubinstein | Accepted |
| con-leche on the full export | Sutherland | 1,468,418 declarations accepted |
| Statement comparison (`--compare`), con-leche and con-ron | Sutherland | All five theorems accepted |
| Lean default and paranoid kernels on the full export | Sutherland | Both accept |
| Unmodified Comparator v4.33.0 on the original build files | Sutherland | Statement and axiom checks pass. Two kernels accept. The build step used a stub. |
| `lake comparator` (Lean v4.36.0) on the submitted archive’s exports | Sutherland | Passes with the canonical challenge export. Statement and axiom checks pass. Lean’s paranoid kernel, nanoda and Lean’s default kernel accept. |
| lean4lean, module by module | Sutherland | 175,187 of 175,187 accepted |
| Axioms used | Sutherland | Only `propext`, `Classical.choice`, `Quot.sound` |

Sutherland’s log was last updated on 25 November 2026 at 22:05 UTC. Sutherland and Rubinstein ran their checks with Claude Code. Elliot Arledge and Bartosz Naskręcki published their own results. [Sutherland](https://math.mit.edu/~drew/grh/) · [Rubinstein](https://mrubinst.github.io/grh-lean-verification/) · [Arledge](https://github.com/Infatoshi/rh-verification-receipts) · [Naskręcki](https://nasqret.github.io/riemann-rev/) · [Timeline](/timeline/)

**Is any of this one single-threaded run?** A reader on the Lean Zulip asked on 26 Nov whether the whole solution compiled single-threaded, with hash verification and statement comparison. MIT’s pages record these as separate steps. For the original archive, a sandboxed rebuild on a separate machine reproduced the published export byte for byte and 175,186 of 175,187 compiled files; statement comparison was run by `con-leche --compare`, `con-ron --compare` and Comparator; and the kernel stages of the 122 h 45 min `lake comparator` run were single-threaded, as was the 48 h replay in Lean’s default kernel. For the shorter editions, `lake comparator --paranoid` builds the project in its own sandbox, compares the five statements, checks the axioms and then runs the kernels in sequence, and the exports made on two machines were byte-identical. MIT’s pages do not say that any build was single-threaded. [MIT original archive](https://math.mit.edu/~drew/grh/) · [MIT shorter editions](https://math.mit.edu/~drew/shortgrh/)

## What was certified, and by whom

On 21 Nov 2026 at 13:55 UTC the Lean community blog published a joint statement by the Lean FRO and the Mathlib Initiative; its byline took that form on 23 Nov. It says: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct." ([statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)) The Mathlib Initiative's home page carries a banner saying it "fully endorses" the communities' verification. ([Mathlib Initiative](https://mathlib-initiative.org/))

The statement certifies four things:

1. The formal statement is the Riemann hypothesis as Mathlib states it.
2. The library compiles without errors, and dozens of people reproduced the same proof export.
3. Two independent tools confirmed that the theorem proved, `riemannHypothesis`, is exactly Mathlib's statement of the Riemann hypothesis.
4. Several independent proof checkers accepted the exported proof.

The joint statement covers the Riemann hypothesis. Sutherland's checks also cover all three Dirichlet L-function statements. See [how we know](/how-we-know/) for how the four certification criteria work. ([joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/), [Sutherland](https://math.mit.edu/~drew/grh/))

## Publication and the Clay prize {#publication-and-the-clay-prize}

As of 24 Nov 2026 we have found no announcement of a refereed paper on the proof. Alpöge's four-page note is his only write-up so far; he says he intends "to write it properly". The Clay Millennium Prize rules require a solution to be published in a qualifying outlet, at least two years to pass after publication, and general acceptance in the mathematics community. ([note](https://alpo.ge/remark.pdf), [Clay rules](https://www.claymath.org/millennium-problems/rules/), [rules in full, §4 and §6](https://www.claymath.org/wp-content/uploads/2022/03/millennium_prize_rules_0.pdf))

On 30 Nov 2026 Clay’s president Martin Bridson said in a [Numberphile interview](https://www.youtube.com/watch?v=pPIfPh8VCcI) that Clay will follow its existing rules (publication, a two-year wait, general acceptance), that “a Lean certificate is not enough because the rules don’t talk about a Lean certificate”, but that a Lean certificate has something to say about correctness, and that how to credit an AI-assisted solution “hasn’t yet been decided”. He said two of the open problems are labelled “active” rather than settled; he did not name them.

As of 29 Nov 2026, Clay’s [Riemann Hypothesis problem page](https://www.claymath.org/millennium/riemann-hypothesis/) is labelled “Active”, and Clay’s [news page](https://www.claymath.org/news/) has no item newer than 11 Sep 2026.

## What Alpöge has said since the release

On 23 Nov Alpöge posted on X that "250,000+ pages was a joke guys!" and that "The Lean is full of garbage obviously, but compiles". ([post](https://x.com/__alpoge__/status/2124987173439209561)) We do not use 250,000 pages as the length of the proof. On 24 Nov he added: "People seem to be reading this as me saying there’s something wrong with the proof. I’m pretty confused. No? It literally checked out days ago?" ([post](https://x.com/__alpoge__/status/2125062170207457583))

The checks test the exported proof, not how tidy the source is, so these posts do not change them; they do confirm that a readable account of the argument is still to come. Times and his replies: [timeline](/timeline/#nov-24).

## Reactions

Named reactions from 20 to 21 Nov. None reports a failed check; the doubts are about readability, the release and responsibility. More on [press](/press/).

- **Andrew Sutherland (MIT). Accepts the formal check.** "Honestly the chance that anything is fishy here is approximately zero." ([Scientific American](https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/))
- **Scott Aaronson, blog. Accepts the check.** On 21 Nov: "The proof is correct." On 20 Nov: mathematicians will be satisfied "when, and only when, they’re able to explain and distill and reconstruct the ideas for themselves." ([Shtetl-Optimized](https://scottaaronson.blog/?p=10344))
- **James Maynard (University of Oxford), 20 Nov. Expects it to hold.** "I suspect that the proof will turn out to be correct," ([Nature](https://www.nature.com/articles/d41586-026-03812-7))
- **Alex Kontorovich (Rutgers), 20 Nov. Accepts the check; still has to read it.** "…if you can satisfy the computer, there's a very, very good chance you're going to satisfy me too," and "But I have to do the work." ([AP via ABC News](https://abcnews.com/Technology/wireStory/anthropic-worker-claims-solved-holy-grail-math-problems-138338426))
- **Kevin Buzzard (Imperial College London), 21 Nov. Cautious about readability.** "At the minute, we don’t even know why the theorem is true," ([Al Jazeera](https://www.aljazeera.com/news/2026/11/21/riemann-hypothesis-has-the-worlds-most-famous-maths-problem-been-cracked))
- **Maksym Radziwiłł (NYU), 20 Nov. Cautious about understanding.** "The object of mathematics as the rest of science is really the question ‘why?’ and this doesn’t answer it at all." ([Quanta](https://www.quantamagazine.org/updates/transformation/))
- **Andrew Granville (University of Montreal), 20 Nov. Objects to the write-up.** "What he released is garbled," ([Nature](https://www.nature.com/articles/d41586-026-03812-7))
- **Association for Human Mathematics, 20 Nov, before the joint statement. Objects to the process.** "Neither can any mathematician confirm with full certainty that the proof is correct." ([AHM](https://www.ahmath.org/statements))

## Objections and responses

J. L. Nielsen's preprint grants that the code typechecks but argues that its geometric part is "a manufactured witness" (p. 1). ([preprint](https://philarchive.org/rec/NIEIOT-2)) The verifiers answer that the theorem proved is stated with Mathlib's own definition of the Riemann hypothesis and was compared with it by two tools, so definitions inside the proof cannot make the checkers accept a wrong statement. ([joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/), [Bailey on MathOverflow](https://mathoverflow.net/questions/518109/after-the-lean-verification-of-the-riemann-hypothesis-proof-what-residual-trust#comment1354173_518119), [Toledo](https://carlostoledo.co/reports/alpoge-grh.html), [Bloom](https://x.com/thomasfbloom/status/2124221582105014284)) [Detailed FAQ](/faq/#tautology) · [Controversies and responses](/press/#controversies)

## Community work on the proof

Three examples; the rest are on [guides](/guides/).

- **Michael Rubinstein (Waterloo):** a 265-page [working guide](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) to the proof for the zeta function (version 2, 22 Nov 2026).
- **Jimmie Adriazola (Arizona State):** a 297-page [reconstruction](/guides/adriazola/) in conventional mathematics. The author reports that the correspondence between the manuscript and the archive remains partial.
- **verifytask.cn:** a [board](https://riemann.verifytask.cn/) ([GitHub](https://github.com/Osgood001/riemann-hypothesis)) tracking how far contributors can shorten parts of the proof while Lean still accepts them.

## Primary sources

- [Alpöge's note (PDF)](https://alpo.ge/remark.pdf) and [home page](https://alpo.ge/)
- [Joint statement by the Lean FRO and the Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- [Community repository](https://github.com/leanprover-community/riemann-hypothesis) and its [verification notes](https://github.com/leanprover-community/riemann-hypothesis/blob/main/verification/NOTES.md). Its `main` branch is the community’s maintenance branch, based on Sernau’s readable edition. From PR #5768 it failed a stock kernel replay of its export ([issue #7560](https://github.com/leanprover-community/riemann-hypothesis/issues/7560)). The fix, [PR #8358](https://github.com/leanprover-community/riemann-hypothesis/pull/8358), merged on 28 Nov at 13:53 UTC and the issue is closed. Contributors report that stock `leanchecker`, nanoda, con-leche and con-ron accept `main` since the fix; we have not rerun these checks. The failure never affected the original archive (`40e56bab`) or Sernau’s `72fead10`, which MIT and Waterloo checked.
- [Sutherland's verification files (MIT)](https://math.mit.edu/~drew/grh/)
- [Rubinstein's check (Waterloo)](https://mrubinst.github.io/grh-lean-verification/) and [working guide](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
- [Toledo's audit](https://carlostoledo.co/reports/alpoge-grh.html) (independent, last updated 24 Nov 2026 at 10:27 UTC) and the [MathOverflow thread on trust assumptions](https://mathoverflow.net/questions/518109/after-the-lean-verification-of-the-riemann-hypothesis-proof-what-residual-trust)

For coverage and expert reactions, see [press](/press/). For guides by other authors that explain the proof, see [guides](/guides/).

## See it in the map

The proof is a library of 175,187 Lean files (175,027 on our map), grouped into 2,647 clusters and 63 themes. The main theorem is in [its own cluster](/cluster/k0677-explicit-formula-perron-kernel-and-zero-free-conditions-for/). [How the proof is structured](/route/) shows the route from the main theorem outwards. You can also [browse every cluster as a list](/list/) or follow a [reading path](/learn/).

## About this site

riemannhypothesissolved.com is free, and independent of Levent Alpöge, Anthropic, the Lean FRO, the Lean and Mathlib communities, and the Mathlib Initiative.

## Changelog

- **29 Nov 2026.** Added Rubinstein’s outline of the shortened proof to the reading links.

- **28 Nov 2026.** Put the shorter editions’ checks first under “What was verified”, in one Check, Who, Result table covering MIT, Waterloo and Sonoda.
- **27 Nov 2026.** Added Sutherland’s checked Schoenfeld bound and equivalence to the latest developments.

- **27 Nov 2026.** Moved the current answer, including Sernau's shorter editions, and the latest checks to the top; added links to the evidence pages.
- **26 Nov 2026.** Recorded the completed v4.36.0 Comparator run on the original archive’s exports.
- **25 Nov 2026.** Corrected the scope of the five theorems in `Main.lean` and clarified the scope of the verification runs on the [timeline](/timeline/#nov-24).
- **24 Nov 2026, restructure.** This page now gives the current answer only. The dated log "What changed when" moved to the [timeline](/timeline/); repeated detail was shortened.
- **24 Nov 2026, later.** Added Alpöge's two clarifying posts (23 Nov, 22:03 UTC; 24 Nov, 03:01 UTC), a short list of named reactions, and a short entry on the objection that the proof is a tautology, with the full text in the [FAQ](/faq/#tautology).
- **24 Nov 2026.** Updated the checks to Sutherland's page as last updated 24 Nov 2026 at 05:25 UTC: Lean's default and paranoid kernels and the unmodified Comparator v4.33.0 accept; the `lake comparator` run on Lean v4.36.0 is still in progress. Corrected the date of Sutherland's con-leche runs to 20 Nov. Added a section on refereed publication and the Clay prize rules.
- **23 Nov 2026.** Updated the checks to Sutherland's page as last updated 22 Nov 2026 at 16:20 UTC. Added "Community work on the proof".
- **22 Nov 2026.** First version.
