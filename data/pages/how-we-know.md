---
title: "How do we know the Riemann proof is correct? Lean explained"
description: "How a computer-checked proof works: the Lean kernel, independent checkers, statement matching and reproducible builds, applied to the Riemann proof."
h1: "How do we know the Riemann hypothesis proof is correct?"
path: /how-we-know/
target_queries:
  - how do they know the riemann hypothesis proof is correct
  - is the lean proof of the riemann hypothesis verified
  - can you trust a lean proof
  - riemann hypothesis lean verification
  - claude checked claude riemann proof
  - how does lean verify a proof
  - lean kernel soundness
as_of: "15 Dec 2026"
fold_sections:
  - lean-statements
  - checker-implementations
  - expert-detail
---

# How do we know the Riemann hypothesis proof is correct?

The theorem in Alpöge's archive was matched to RH as Mathlib states it, and the proof was accepted by Lean's kernel and independently written checkers. This is strong evidence, but it relies on trusting those checkers; it is not a proof that they are bug-free.

A Lean proof that passes the checks can still be wrong in only three ways: the statement may not say what we mean, the proof may rely on a non-standard axiom, or the kernel that checks it may have a bug. The checks below address each one: the statement in [sections 1 and 3](#statement), the axioms in [What you have to trust](#what-you-have-to-trust) and the kernel in [section 4](#independent-checks).

*Verification reports as of 26 November 2026, plus later reported checks and an audit under [Who ran the checks?](#who-ran-the-checks). The four checks below explain the original archive’s certification. The two Sernau rewrites have their own independent results and a compact build walkthrough. [Verification status](/status/) · [Compact walkthrough](#verify-compact)*

## What Lean checks {#what-lean-checks}

Lean represents a proof as code. A program called a kernel checks each step against fixed logical rules. Mathlib supplies the standard mathematical definitions used in the statements. [Lean reference manual](https://lean-lang.org/doc/reference/latest/) · [Lean community](https://leanprover-community.github.io/).

Kevin Buzzard's Xena Project blog put it this way on 12 Nov, before this proof appeared: "“It’s true because it’s checked in Lean” can be made to make sense. But one has to do some work beyond “the Lean code compiles”." ([Xena](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/))

Buzzard’s four questions give the order of the checks below. The Lean FRO and the Mathlib Initiative concluded that this proof satisfies all four. [Joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

## 1. What statement was checked? {#statement}

Mathlib's own definition of the Riemann hypothesis, `RiemannHypothesis`. It is part of Mathlib, and the joint statement says it "has been carefully vetted by experts in Lean and number theory."

Every zero of ζ that is not a trivial zero (−2, −4, −6, …) and is not s = 1 has real part ½. The condition `s ≠ 1` is there because Mathlib assigns ζ a conventional value at its pole. ([Mathlib source](https://github.com/leanprover-community/mathlib4/blob/0df444a3/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185), [Sutherland](https://math.mit.edu/~drew/grh/))

The generalised statement for Dirichlet L-functions is in a short file that imports only Mathlib. For every modulus N and every Dirichlet character χ mod N, every zero of the L-function L(χ, s) with 0 < Re s < 1 has real part ½. ([Sutherland](https://math.mit.edu/~drew/grh/))

The statement in plain words is also on [what is the Riemann hypothesis](/what-is-the-riemann-hypothesis/).

### Read the statements in Lean {#lean-statements}

```lean
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

```lean
theorem LFunction_eq_zero_re :
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

## 2. Did the release compile? {#compile}

Compiling means Lean reads every file and accepts it. All 175,187 files compile with zero errors. Andrew Sutherland at MIT and Michael Rubinstein at Waterloo reported this in detail. The joint statement says "dozens of people have reported correct compilation of the codebase, reproducing the same raw proof export file." ([Sutherland](https://math.mit.edu/~drew/grh/), [Rubinstein](https://mrubinst.github.io/grh-lean-verification/))

Compiling is the first check. The proof also uses custom tools that can put a result in place without Lean's front end checking it first. For those, the verification notes say "the kernel is the only check." That is why the fourth question matters. ([notes](https://github.com/leanprover-community/riemann-hypothesis/blob/main/verification/NOTES.md))

## 3. Did the proved theorem match? {#statement-match}

The codebase "depends directly only on Mathlib". The community also added a short file that states the Riemann hypothesis and imports only Mathlib. A comparison tool checks that the theorem proved in Alpöge's library is exactly that statement. Two independent tools did this, comparator and `con-leche --compare`, and both confirmed the match. Sutherland also reports a pass from `con-ron --compare`. ([joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/), [Sutherland](https://math.mit.edu/~drew/grh/))

## 4. Did independent checkers accept the proof? {#independent-checks}

Lean's kernel is the final check. In the reference manual's words: "The core type theory is implemented in a minimal kernel that does nothing other than check proof terms." Each tactic produces a term that the kernel checks, "so bugs in tactics do not threaten the soundness of Lean as a whole." ([Lean reference manual](https://lean-lang.org/doc/reference/latest/))

Lean is designed so that the same core theory can be checked by independently implemented kernels. ([external kernels](https://lean-lang.org/doc/reference/latest/External-Kernels/)) The community exported the proof to a plain file and ran such checkers on it. The joint statement lists:

- Lean's official kernel;
- two checkers called con-leche and con-ron;
- "several independent checkers contributed by third parties".

Con-leche and con-ron "come with a formal proof, relative to set theory, that they cannot accept a false proof." The statement says this addresses "concerns that Lean's logic itself might have flaws that the proof could exploit."

The checks ran on an "inert export of the proof, out of reach of hypothetical malicious code in the Lean proof sources." ([joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/))

## Who ran the checks? {#who-ran-the-checks}

- The checks were run by named people at several universities and by independent programs. Sutherland's page publishes file sizes and hashes, so anyone can confirm they are checking the same proof. ([Sutherland](https://math.mit.edu/~drew/grh/))
- Sutherland and Rubinstein both used Claude Code to help run their checks. The verdict comes from the checker programs.
- One contributor, jsp244, re-checked the original archive and reported it on 29 Nov in [issue #10689](https://github.com/leanprover-community/riemann-hypothesis/issues/10689) of the community repository. The report says a sandboxed, offline build from source (2 days 22 hours) produced all 175,187 of 175,187 `.olean` files byte-identical to [MIT’s list](https://math.mit.edu/~drew/grh/), and that `con-leche --olean --compare`, run on the compiled files, accepted all five theorems. This is one person’s report, and the issue had no replies on 29 Nov. It did not compare an export hash: the export step ran out of memory, so there is no export-based check from this run.
- Eryk Schiller reports an independent source build and dependency audit of the original archive. He finds the `True` predicate on the theorem’s dependency route and argues that this fact alone does not invalidate a sound kernel-checked derivation. He did not reproduce independent kernel verification and describes his audit as “not a certification of the claimed proof”. [Schiller’s preprint](https://arxiv.org/abs/2611.37492v1)
- Molnár reports a further compact-edition run at `72fead10` using Lean 4.35.0; the archived logs record successful build and paranoid Comparator outcomes. The published logs are sanitized and some execution details come from recovered records. [Paper](https://arxiv.org/abs/2611.39024v1) · [Archive](https://zenodo.org/records/24615971)
- Two more contributors posted their own re-checks as issues in the community repository on 26 Nov, both open on 29 Nov with no replies. **tsarihan** ([issue #8738](https://github.com/leanprover-community/riemann-hypothesis/issues/8738)) re-checked the original archive only, on an Apple M1 Max on 22 Nov. The report says the downloaded `challenge` and `solution` exports match the hashes on [MIT’s page](https://math.mit.edu/~drew/grh/), and that `con-ron --compare` exited 0, accepted 1,468,418 declarations and justified all five theorems, in about 25 minutes. ([receipt and logs](https://github.com/tsarihan/newmath-rgh/tree/main/verification))
- **Carlos Toledo** ([issue #8747](https://github.com/leanprover-community/riemann-hypothesis/issues/8747)) re-checked both of Sernau’s editions at `72fead10`, using AI agents (Claude and GPT) under rules he timestamped before any run. His report says both editions build from source, the five theorems use only the three standard axioms, Comparator in its sandbox, nanoda and `con-leche` accept, `leanchecker --fresh` exits 0, and three deliberately planted errors were refused. He also lists the limits: the sandbox on his machine is only partly enforced, and "Nobody read the mathematics". ([Toledo’s report](https://carlostoledo.co/grh-lean/))
- The repository [Hertaspace/alpoge-rh-lean-verification](https://github.com/Hertaspace/alpoge-rh-lean-verification) (created 20 Nov, last pushed 26 Nov) reports an independent check of the original archive. Its README says a build on a 256-core server compiled all 175,187 files with Lean v4.33.1, that its `Main.olean` is identical to MIT’s, that the five theorems depend only on the three standard axioms, that `con-leche --compare` matched all five statements, and that Lean’s kernel, nanoda, `con-leche` and `con-ron` accepted the proof. Comparator was stopped after 41 hours when the server ran out of memory and gave no result. The README says "We checked the formal proof only. We did not read the proof or the note." Its commit messages credit Claude as co-author. ([README](https://github.com/Hertaspace/alpoge-rh-lean-verification#readme), [verification record](https://github.com/Hertaspace/alpoge-rh-lean-verification/blob/main/VERIFICATION.md))
- We have not rerun any of these three reports.
- Scott Aaronson wrote on 20 Nov: "I note that, so far, not one of the AI results with Lean certificates has needed to be retracted (while several without Lean certificates have needed to be)." ([Aaronson](https://scottaaronson.blog/?p=10344))

Buzzard wrote on 12 Nov: "There may in theory be more soundness bugs in Lean’s kernel. However, this does not matter." His reason is that there are many independent kernels. Aaronson says Lean "still has issues, from kernel bugs ... to uncertain soundness of the underlying type theory". He adds: "I see zero indications that that’s happening right now."

## What must we still trust? {#what-you-have-to-trust}

- **Lean's kernel, cross-checked by independently implemented kernels.** Independent implementations reduce "the risk of bugs that affect soundness" ([Lean reference manual](https://lean-lang.org/doc/reference/latest/)). Each of these accepted the proof ([Sutherland](https://math.mit.edu/~drew/grh/)).
- **The three standard axioms.** The five theorems depend only on `propext`, `Classical.choice` and `Quot.sound`. The reference manual calls them "standard axioms of Lean's logic, and benign." ([Sutherland](https://math.mit.edu/~drew/grh/), [Lean reference manual](https://lean-lang.org/doc/reference/latest/ValidatingProofs/))
- **Mathlib's definitions** of ζ (`riemannZeta`) and of `RiemannHypothesis`, and, for the GRH theorems, of Dirichlet L-functions. ([Sutherland](https://math.mit.edu/~drew/grh/))
- **The hardware and the build.** A sandboxed `lake build` on a separate machine, with no network and a read-only source tree, produced an export byte-identical to the published one. Every check on the published export applies to it. ([Sutherland](https://math.mit.edu/~drew/grh/))

### Independent checker implementations {#checker-implementations}

The Lean reference manual describes the [independent kernel implementations](https://lean-lang.org/doc/reference/latest/External-Kernels/).

- nanoda: an implementation of the Lean kernel in Rust, by Chris Bailey, developed independently of Lean.
- lean4lean: a port of the official kernel to Lean, by Mario Carneiro. Significant parts of it are formally verified against a specification of Lean's type theory.
- con-leche: an implementation of the Lean kernel in Lean, by the Lean FRO, with a machine-checked proof that every environment it accepts has a model in set theory, so it never accepts a proof of `False`.
- con-ron: a port of con-leche to Rust, by the Lean FRO.

## How to check the compact edition {#verify-compact}

The verification record includes the MIT runs below, Waterloo’s compact paranoid run and Sho Sonoda’s standard runs for both shorter editions. [Compare the reported runs and sandbox setups](/status/#shorter-editions)

The commands below follow the release and Andrew Sutherland’s Linux instructions for commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Start in `grh-compact/`. The readable sibling, `grh/`, is a separate Lake project with the same five statements. [Pinned compact README](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/README.md) · [MIT reproduction instructions](https://math.mit.edu/~drew/shortgrh/)

1. **Read the target.** `src/Statements.lean` gives four explicit propositions using Mathlib definitions, and `src/Main.lean` names and proves all five targets including Mathlib’s RH. The placeholders in `Challenge.lean` supply the target types for the judge. Lake’s normal build excludes that file. [Five statements](/shorter-riemann-hypothesis-proof/#five-statements) · [Pinned challenge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/Challenge.lean)
2. **Select the pin and build.** Install Git and elan, then run the commands below. The project specifies Lean v4.35.0 and Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679`. The authors estimate one to two hours on 12 cores with 24 GB of RAM, plus about 85 minutes to build Mathlib from source if its cache is missing. A successful build can print linter and deprecation warnings. [elan](https://github.com/leanprover/elan) · [Build requirements](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/README.md#build)

   ```sh
   git clone https://github.com/lsernau/grh-lean.git
   cd grh-lean
   git checkout --detach 72fead102f663d5c7a407964a13dc0cf9d977207
   git rev-parse HEAD
   cd grh-compact
   lean --version
   lake exe cache get
   lake build
   ```

3. **Inspect the axioms.** Run `lake env lean scripts/PrintAxioms.lean`. Each of the five declarations should list `propext`, `Classical.choice` and `Quot.sound`. These let you equate logically equivalent propositions, select a witness whose existence is established, and identify equivalent representatives in a quotient. The audit tells you which axioms the proof uses. The statement comparison separately tests that the type of the proved theorem matches the challenge. [MIT axiom audit](https://math.mit.edu/~drew/shortgrh/) · [Lean axiom reference](https://lean-lang.org/theorem_proving_in_lean4/Axioms-and-Computation/)
4. **Run the statement comparison and independent checker replay.** On Linux with bubblewrap installed, use the following commands from `grh-compact/`. The `PATH` setting selects the checkers shipped with the pinned Lean. Allow several hours. The compact README specifies 64 GB of RAM for Comparator and says the authors used a sandbox stand-in. MIT’s full runs used bubblewrap and independently produced exit 0 for compact on two machines. The readable edition’s standalone lean4lean check peaked at 332 GB on the larger machine. [Authors’ check record](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/README.md#checks) · [MIT recipe and results](https://math.mit.edu/~drew/shortgrh/)

   ```sh
   ulimit -s unlimited
   PATH="$(dirname "$(elan which lean)"):$PATH" lake comparator --paranoid
   ```

The MIT logs show the build, statement match, axiom check and each kernel result. The smaller machine’s readable run stopped at a memory threshold. The process code 143 records termination and that run has no verdict. If you share a run, record the commit, folder, toolchain, checker command, machine, exit status and logs. To inspect the proof with a browser, follow the readable edition’s source route. [MIT results by stage](https://math.mit.edu/~drew/shortgrh/) · [Readable source route](/sernau/route/)

## Understanding the proof {#understanding-the-proof}

The formal check shows the proof is valid, assuming the checkers are sound. Understanding why it holds is the work ahead.

- Sutherland: "There is much work to be done to understand the mathematical details of the proof." ([Scientific American](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/))
- Maksym Radziwiłł, whom Alpöge's note thanks by name: "The object of mathematics as the rest of science is really the question ‘why?’ and this doesn’t answer it at all." ([Quanta](https://www.quantamagazine.org/updates/transformation/))
- Aaronson: mathematicians "won’t be satisfied with 17 million lines of Lean". ([Aaronson](https://scottaaronson.blog/?p=10344))

The joint statement says it looks forward to "all the activity in the mathematical community that will help explain the new ideas in this proof." Alpöge says he intends to write the argument up. See [status](/status/) and [press](/press/).

On 2 December, Polymath organiser Will Sawin called for human-written statements of key intermediate theorems A, B and C, saying it was too early for a human write-up of the whole proof. [Announcement](https://rh-polymath.zulipchat.com/#narrow/channel/658552-announcements/topic/Next.20steps.3A.20Human-written.20statements)

Kyle Pratt's five-page December overview sketches how theorems A, B and C imply Dirichlet GRH, leaving their proofs and underlying constructions for further work. [Overview](https://mathdept.byu.edu/~kpratt/grh_from_abc_high_level_overview.pdf)

## What the map adds {#what-the-map-adds}

The original map shows the shape of the 20 November archive. The readable rewrite has a separate source-group map and a walkthrough of the final RH step. [Readable map](/sernau/) · [Readable source route](/sernau/route/)

- The archive contains 175,187 files, 175,027 of them on the original map, in 2,647 clusters and 63 themes.
- The longest import chain is 203 files. The median file is 13 imports from `Main`, and the farthest is 43.
- By distance from the main-theorem cluster, the clusters fall into depth bands 0 to 8, with 1, 3, 22, 437, 1,443, 637, 76, 25 and 3 clusters.

See [how the proof is structured](/route/), the [main theorem's cluster](/cluster/k0677-explicit-formula-perron-kernel-and-zero-free-conditions-for/) and the [full list](/list/). The [proof in numbers](/proof-in-numbers/) gives the source counts. To learn the background, start with the [learning path](/learn/).

Primary sources: [Sutherland](https://math.mit.edu/~drew/grh/), [Rubinstein](https://mrubinst.github.io/grh-lean-verification/), [verification notes](https://github.com/leanprover-community/riemann-hypothesis/blob/main/verification/NOTES.md), [joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

## Expert detail {#expert-detail}

**Statement.** The release proves `riemannHypothesis : RiemannHypothesis` (see question 1) and the same statement in its own wording, which Lean accepts as equal by definition. It also proves three theorems on Dirichlet L-functions. The proof is written without hypotheses: `Main.lean` proves `riemannHypothesis` as `Formalism.VW.rh_of_every allChi`, where `allChi` says no Dirichlet L-function vanishes for Re s > 1/2. ([Sutherland](https://math.mit.edu/~drew/grh/), [notes](https://github.com/leanprover-community/riemann-hypothesis/blob/main/verification/NOTES.md))

**Axioms.** `propext`, `Classical.choice`, `Quot.sound` only. The environment has 15 axioms, all in `Init`. A static scan finds no `axiom`, `sorry`, `admit`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `debug.*` or `skipKernelTC`. ([notes](https://github.com/leanprover-community/riemann-hypothesis/blob/main/verification/NOTES.md))

**Custom metaprogramming.** The source defines tactics `kexactB` and `kcopy`, a command that copies declarations, and uses `run_tac` 33 times. For proofs made this way, "the elaborator has not checked the term against the goal, so the kernel is the only check."

**Builds.**
- Lean v4.33.1 and Mathlib v4.33.1. 175,187 of 175,187 modules compile. 8,322 Mathlib and 378 dependency `.olean` files match the official cache byte for byte.
- A sandboxed `lake build Main` (no network, read-only source) on a separate machine passes, and the export it makes is identical to the published one.
- Across two builds, 175,186 of 175,187 compiled files were byte-identical. One module is non-deterministic: a 38-byte difference in a bound variable name (Lean issue #15498, fixed in v4.36.0). The export is unaffected.
- A plain `lake build` was estimated at roughly 17 hours. Rubinstein's distributed build took 3 h 18 min. Checking needs roughly 100 GB of RAM and 70 GB of disk with Lean v4.36.0 and the exports.
- The notes say "The judging is done by Lean 4.36.0 and independent checkers." A pass by the 4.33.1 kernel alone "counts as limited evidence here."
- The community's public build cache "includes outputs from untrusted pull requests and volunteer machines. Download integrity checks do not verify proofs."

**Checkers.**
- `leanchecker` kernel replay: 175,187 of 175,187, zero rejections.
- nanoda (Rust): exit 0 in 27 min 42 s on 80 threads (Sutherland). Rubinstein's run: 1,484,729 declarations, no typechecker errors.
- con-leche in `--verified` mode: 1,468,418 declarations in 3 min 15 s on 64 threads.
- con-leche and con-ron `--compare`: all five theorems "justified by the solution".
- lean4lean: accepts every compiled module. Five needed a raised step limit on `decide +kernel` computations.
- Declaration counts differ by tool. We quote each with its checker.
- `comparator.json` names only Lean paranoid and nanoda. The bundled con-leche and con-ron refuse a mutual inductive block that has a reflexive member, and built from master they accept. The bundled v4.36.0 binaries "declined (exit 2, not a rejection)".

**Hashes.**
- Submission archive (14 parts joined): 239,275,554 bytes, SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`.
- Proof export: 61,570,595,788 bytes unpacked (7,699,933,588 compressed), SHA-256 beginning `5ea74b91`.
- Challenge export: 350,862,970 bytes, SHA-256 `bd484ac9886a96f26b1d9a7a59ebd45b7a70d102c015d4f31f9302bbdd6ab2b9`. It equals the one built by continuous integration in Deicyde/riemann-hypothesis.

**Cross-check outside Mathlib's zeta function.** Sutherland combined the proof with kimihiro64/Robin1984, an independent formalisation of Robin's and Lagarias's criteria, which are equivalent forms of the Riemann hypothesis. The combination gives Robin's inequality for the divisor sum for n > 5040 and Lagarias's inequality for n > 0 as theorems with no hypotheses. This is Sutherland's addition to the release. ([Sutherland](https://math.mit.edu/~drew/grh/), [Lagarias](https://arxiv.org/abs/math/0008177), [Robin's theorem](https://mathworld.wolfram.com/RobinsTheorem.html))

**Size.** Every file is imported by `Main`. The theorem's dependency closure is 1,478,198 declarations, and Rubinstein notes that many statements in the 175,187 files are "parallel or earlier formulations that it never uses". ([Rubinstein](https://mrubinst.github.io/grh-lean-verification/))

**Mirror.** The community repository's first commit, `40e56bab`, is the unmodified submission. The released archive has 175,187 files. Later clean-up removes unused files: at commit [6866a9c6](https://github.com/leanprover-community/riemann-hypothesis/commit/6866a9c6260d77b88a7b5477433e3044b6844f9b) (24 Nov 2026, 13:39 UTC) the repository had 60,156 `.lean` files. Our "175,187 files" refers to the original archive.
