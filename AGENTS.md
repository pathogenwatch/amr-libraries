# Pathogenwatch AMR libraries

This repository contains the reference sequences and interpretation rules that
AMRSearch (Paarsnp) uses to predict antimicrobial resistance in Pathogenwatch.
Git tags identify released library versions. See the [repository overview](README.md)
and [TOML format](FORMAT.md).

| Component | Purpose |
|---|---|
| `<taxid>.toml` | Species or taxon profile. `antimicrobials` defines the predictions in scope, `genes` defines reference sequences and detection thresholds, and `mechanisms` maps required genes or variants to phenotype effects. |
| `gram_neg_*.toml` | Shared determinant libraries inherited through `extends`. Check the affected inheriting libraries before changing a shared rule. |
| `antimicrobials.toml` | Shared antimicrobial keys, names and classes. |
| `<taxid>-change-log.md` and `<taxid>-evidence.md` | Changes from the release baseline and evidence for retained rules. |
| `<taxid>-excluded-log.md` | Reviewed public-source candidates that were withheld. Record removals of original library rules in the change log. |
| `<taxid>-evaluation-log.md` and `<taxid>-evaluation-phenotypes.csv` | Benchmark methods, results and reusable phenotype inputs, where available. |

## Updating libraries

Start from the relevant tagged release. Confirm the target species, antimicrobial
panel and update scope. Use the existing library and logs to identify earlier
curation decisions, especially around combination rules, reference thresholds
and regulatory modifiers.

| Library | Update route |
|---|---|
| [1313](1313.toml), *Streptococcus pneumoniae* | Refined import of GPS pipeline annotations. Reconcile source reference sequences and rules with the existing library, then review the interpretation for each antimicrobial. [Curated-source guide](agents_docs/curated-source-updates.md) · [Change log](1313-change-log.md) |
| [666](666.toml), *Vibrio cholerae* | Vibriowatch expert curation informed by published literature. Capture the curator's interpretation and check the TOML against the agreed sequences, antimicrobial assignments and combinations. [Curated-source guide](agents_docs/curated-source-updates.md) · [Change log](666-change-log.md) |
| [1280](1280.toml), *Staphylococcus aureus* | Discover candidates using AMRFinderPlus and ResFinder/PointFinder. Review species occurrence and antimicrobial-specific evidence before translating candidates into rules. [Public-resource import guide](agents_docs/public-resource-import.md) · [Change log](1280-change-log.md) |

For another library, identify its source and curation history first. Use the
curated-source route when there is a suitable species-specific source or expert
review. Use the public-resource route when the work starts from broader catalogues.
Record the chosen route and versioned source inputs.

After editing rules, [remove unused reference sequences](agents_docs/validation.md#check-reference-usage)
before the final build. Count references used by modifiers as well as rule members.

## Validation

Use measured susceptibility data paired with existing FASTA assemblies. Build
the tagged baseline and candidate, run both against the same retained benchmark
genomes and compare mapped antimicrobial predictions. Review rule activation,
co-carriage and discordance alongside the aggregate results. Record which
rules have observed phenotypes and which remain untested.

The [validation guide](agents_docs/validation.md) describes the workflow and
release artefacts. The [evaluation utilities](evaluation-utils/README.md)
document the commands for matching inputs and analysing AMRSearch JSON.
