# Update from a curated source

Use a curated species pipeline or a documented expert review as the starting
point for a library update. Establish which antimicrobials, variant references,
phenotype tiers and dependencies the source covers.

## Refine a curated pipeline import

1. Pin the source revision and retain its change notes, sequence identifiers
   and annotations. Check which entries are new upstream and which predate
   the source's revision notes. Record the provenance that can be verified.
2. Compare the upstream material with the tagged local release at both
   sequence and rule level. Align sequences to identify aliases, overlapping
   references and coordinate differences. Check whether an extra reference
   improves detection of a supported mechanism at the configured thresholds.
3. Translate the source model into local TOML using its supported antimicrobial
   assignments and required rule members. Review class-level annotations for
   compound-level support. Preserve dependencies, phenotype tiers and modifier
   semantics that apply to the local use case.
4. Record source-driven changes and local audit corrections with their own
   rationale. Check each candidate rule with the evidence principles in the
   [public-resource import guide](public-resource-import.md#evaluate-each-proposed-rule).

See the [curated pipeline change log](../1313-change-log.md) and
[evidence table](../1313-evidence.md) for examples of source attribution,
additional detection backgrounds and phenotype-specific refinements.

## Apply expert curation

1. Capture the expert's proposed gene or exact variant, applicable
   antimicrobial, effect and any required partners or genetic background.
   Record the publication or data supporting the interpretation where available.
2. Verify the stored sequence, strand, coding boundaries and variant numbering
   against the agreed reference. Flag discrepancies and unclear assignments
   for the curator, with a concrete proposal and rationale. Reconcile later
   corrections with the implemented rule and the logs.
3. Record expert judgement and any limitations, including weaker phenotype tiers
   and contextual markers. Preserve established expert-reviewed interpretations
   through mechanical clean-up. Route substantive reinterpretation through review.

See the [expert-curated change log](../666-change-log.md) and
[evidence table](../666-evidence.md) for examples of reference corrections,
graded effects and explicit combinations.

Finish with the [reference usage check](validation.md#check-reference-usage) and
use the [validation workflow](validation.md) where suitable data exist.
Distinguish literature support, expert review and local phenotype validation in
the evidence table.
