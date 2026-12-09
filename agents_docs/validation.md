# Validate a library update

Benchmark the candidate against the relevant tagged release on a shared set of
genome assemblies and measured antimicrobial susceptibility phenotypes. Use
the [evaluation utilities](../evaluation-utils/README.md) for input matching,
verification and comparison. Build the libraries and run AMRSearch separately.

## Check reference usage

After the final rule edits, collect every reference name used by a retained
mechanism, including gene names in variant records and phenotype modifiers.
Remove entries from `genes` that this check finds unused. For shared libraries,
check the rules of inheriting libraries before removing a reference.

Build the cleaned library and confirm that the retained rules resolve to the
intended references, modifiers and antimicrobial keys. Check that the cleanup
preserves the intended mechanism list. Record removed references in the change
log and update any reference counts in the release documentation.

## Prepare the benchmark

1. Look for large collections with accessible assemblies and isolate-level
   AST. Add smaller literature controls for underrepresented mechanisms
   or antimicrobials. Record data versions, original citations, cohort overlap,
   assays and interpretive standards where available.
2. Join phenotypes to the intended sample and assembly by accession. Prefer
   linked FASTAs and use public assembly catalogues such as AllTheBacteria
   when needed. Use existing assemblies for this workflow. Keep a manifest of
   accessions, FASTA sources and checksums. A Pathogenwatch record for the same
   sample can represent a different assembly, so use the manifest when matching
   exact benchmark inputs.
3. Choose reliable records for scoring. Exclude missing assemblies, samples
   that fail the agreed species or assembly quality checks, and unresolved
   phenotype conflicts. Check suspected source errors against the original
   study or data. Record reasons and counts for exclusions. Apply
   exclusions at the smallest reliably affected level, preserving independent
   data where possible. Deduplicate repeated genome and antimicrobial
   observations across cohorts for pooled scores.
4. Preserve reported S/I/R categories and the original measurements where
   available. Keep missing measurements blank. Record each mapping between
   a measured antimicrobial and a prediction profile. Score distinct
   surrogate tests separately, and exclude qualitative or induction records
   from S/I/R scoring when the tests are incompatible with the comparison.

## Compare and review

1. Freeze the baseline and candidate library contents, engine version,
   assembly and phenotype manifests. Run both on identical retained FASTAs
   and preserve raw per-genome JSON. Reuse cached results only after checking
   their library, engine and assembly provenance. If rescoring after
   rule deletions, verify that the original rule activations are complete
   and check the rescored predictions with fresh runs on informative genomes.
   Changes affecting detection require new runs for affected inputs.
2. Report per-antimicrobial denominators, S/I/R concordance matrices, exact
   agreement, false I/R calls, missed I/R calls and incorrect I/R tiers.
   The comparisons normally count `NOT_FOUND` as S for a profile present in
   the library. Report a baseline without a candidate antimicrobial profile
   as unavailable for prediction and explain any score for that column.
   Flag induction predictions without compatible testing and document their
   exclusion from the corresponding S/I/R matrix. If a report includes both
   the shared and expanded antimicrobial panels, show their totals separately.
3. Review each rule using complete activations with matched phenotypes. Separate
   resistant carriers with and without other active mechanisms, and inspect
   susceptible carriers before changing rule scope. Note untested rules and
   cases where identical genetic backgrounds or repeated cohorts limit the
   evidence. Distinguish data used to choose rules from independent validation.
   Recheck revised rules and report any changes to benchmark predictions.

## Publish the evaluation

Record the tagged baseline, candidate, cohorts, exclusions, scoring conventions
and results in the evaluation log. Link a phenotype CSV with one row per genome
and columns for `sample_accession`, `isolate`, `pathogenwatch_uuid`, `cohorts`,
the measured antimicrobials and `assembly_url`. Leave UUIDs blank when unavailable.
Link the corresponding Pathogenwatch collections where available and record
coverage differences between the benchmark and collections.

See the [1313 evaluation](../1313-evaluation-log.md) for a main cohort plus
targeted control panel, and the [1280 evaluation](../1280-evaluation-log.md)
for pooled cohorts, a tagged baseline and assay-specific handling.
