# Import candidates from public AMR resources

AMRFinderPlus and ResFinder/PointFinder nominate genes, variants and
interpretations for review. A library rule needs evidence that the exact
element or complete combination occurs in the target species and that it
supports the proposed effect for the **specific antimicrobial in that
species**. Either primary literature or measured susceptibility data linked
to the relevant genotypes can support the effect.

## Extract and reconcile candidates

1. Start with the tagged library and its antimicrobial panel. Treat a panel
   expansion as a separate decision. Consider treatment relevance, routine
   testing and whether the evidence supports reporting the antimicrobial.
2. Pin the AMRFinderPlus database release and the ResFinder and PointFinder
   snapshots. Save retrieval URLs, release or commit IDs and file checksums.
   Extract acquired-gene sequences, species-specific variant records,
   reference sequences and annotations. Keep original identifiers, names,
   cited papers and dependency notes. An explicit taxon filter helps select
   mutation records. Acquired-gene categories and organism tags help prioritise
   review and still require occurrence evidence.
3. Compare candidates with the tagged library using sequence alignment.
   Record identity and coverage of both sequences, alongside aliases and
   allele IDs. BLAST is sufficient for a first pass on reference overlap.
   Check partial hits, paralogues and differing reference boundaries before
   calling an overlap. For variants, verify the reference base or residue,
   strand, coordinate convention and alternate on the local reference.
   Inspect RNA, regulatory and disruption records in their own coordinate
   context.
4. Compare rule membership, phenotype tier and antimicrobial assignments
   separately from sequence overlap. Record a candidate that is already
   represented, adds a detection reference, changes a rule, or needs further
   review. Keep candidate IDs stable when consolidating aliases or source records.

## Evaluate each proposed rule

- **Establish occurrence.** Link an isolate, sequence accession or primary
  report that shows the exact allele, substitution or complete combination in
  the target species. An experimental construct can demonstrate an effect in
  that host. Establish occurrence in a target-species isolate separately.
- **Verify the effect.** Use CARD, AMRrules, RefSeq and upstream citations to
  locate and cross-check evidence. Read the relevant primary result, including
  its genotype, experimental background, antimicrobial, assay and category or
  measured value. Treat catalogue predictions and activity in another species
  as leads. Check the applicable breakpoint and context when interpreting an
  MIC. An increase alone may fall short of the proposed category.
- **Model the supported genotype.** Encode the minimum supported functional
  combination, including required operon members or modifiers where evidence
  warrants them. Check the literature for combinations that upstream catalogues
  represent as individual markers. Evidence for a complete combination is
  specific to that genotype. Require independent support for a standalone
  member and distinguish co-carriage from demonstrated necessity. Encode
  alternative supported genotypes as separate rules. Keep an
  antimicrobial and any combination drug as separate interpretations. Import
  acquired resistance mechanisms and supported variant effects. Leave
  susceptible assignments and species-wide wild-type effects outside the import.

## Where curator judgement matters

| Situation | What to review |
|---|---|
| Resistant carriers also trigger other rules | Count the carriers with and without other mechanisms for that antimicrobial. Assess whether the candidate adds a supported call. Prefer direct evidence or an observed, supported combination when co-carriage prevents attribution. |
| Few informative carriers or limited independence | Report the counts and note related isolates or a single background. A small number of informative carriers or a direct experiment can support retention with a caveat. With no matched phenotypes, record the coverage gap and look for targeted data if the decision depends on it. |
| Mixed susceptible, intermediate and resistant carriers | Review AST methods, standards and breakpoints. Inspect susceptible carriers for partial hits, disruption or regulatory context. Change thresholds or add a modifier when evidence supports it. Discuss ambiguous tiers with the curator and record the rationale for retaining, changing or withholding the rule. |
| Legacy rule with unclear provenance | Check the original intent and literature again. Carry uncertain rules into phenotype review where appropriate. Distinguish a clear error from sparse testing. Preserve the original prediction for testing until the review decision is made. Record expert retention decisions and review their caveats. |

## Record decisions and prepare the release

Keep a review record per candidate and antimicrobial with upstream identifiers,
local reference and rule members, occurrence evidence, the primary citation and
specific finding, proposed category, phenotype validation status, and decision
with rationale. Mark unsupported interpretations as
`Resistance in <target species> not demonstrated` and leave the literature support cell
empty when no citation demonstrates the effect. Keep source citations in the
candidate record where they explain the exclusion.

Automate snapshotting, extraction, alignments, exact-match checks, comparison
counts and report generation. Use those outputs to assemble a reviewable proposal.
Have a curator resolve uncertain evidence, dependencies, phenotype tiers and
legacy-rule changes before release.

Apply accepted changes to TOML, then build the library and verify that rules
resolve to the intended references, modifiers and antimicrobial keys. Keep
references used by supported combinations when removing standalone rules.

Record retained rules in the evidence log, with literature support and local
phenotype support in separate columns. Put additions, corrections and removed
legacy rules in the change log. List reviewed public-source candidates that
were excluded in the exclusion log with their reasons and sources. Use
[validation](validation.md) to test changes and feed case-level findings back
into the review.

Examples are in the [change log](../1280-change-log.md),
[evidence table](../1280-evidence.md) and [excluded candidates](../1280-excluded-log.md).
