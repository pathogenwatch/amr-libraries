# *S. aureus* AMR library 1280 evaluation log

Updated: 2026-12-01
Candidate: final reviewed set, 131 mechanisms
Comparison baseline: frozen 143-rule intermediate library (2026-11-30).

The original pre-update library had 138 mechanisms. The paired comparison
below uses the later 143-rule intermediate baseline on identical cleaned,
extended inputs; it is not a release-to-original comparison. No release
version has been assigned here. NOT_FOUND is counted as susceptible (S).
Rows in concordance matrices are reference phenotypes; columns are predictions.

Source candidates not imported are listed in the [exclusion log](1280-excluded-log.md).

## Test sets

| Test set | Genome source / URL | Phenotype data and purpose | Citation |
|---|---|---|---|
| CABBAGE 2026-07 | 7,353 retained genomes; NCBI assemblies / AllTheBacteria | Public original AST categories; main benchmark | [CABBAGE](https://www.ebi.ac.uk/amr/) |
| Cambridge 2020 | 777 retained AllTheBacteria assemblies; subset of CABBAGE | Original disk AST; retained once in pooled counts | [Kumar et al.](https://doi.org/10.1093/jac/dkz570) |
| Saudi Arabia 2025 | 581 retained NCBI / AllTheBacteria assemblies | Authors' VITEK categories; complementary collection | [Alarawi et al.](https://doi.org/10.1099/mgen.0.001540) |
| Literature controls | 17 new genomes plus three existing DAP genomes; published FASTAs / AllTheBacteria | 21 added comparisons: 12 VAN, one TEC, three LNZ, one PEN, one TMP, three DAP; all R, all concordant | [Source/accession log](1280-untested-literature-data.md) |

Assemblies with metric flags or conflicting original annotations are excluded.
All phenotype records attributed to PMID32562543 are excluded; independent
sources are retained. The source extraction had incorrect methicillin labels
and unreported phenotypes encoded as S; its VSSA comparator group is MRSA.
MET, OXA, FOX and FOX_SCREEN remain separate endpoints. Original categories
are retained without silently reinterpreting historical MICs. INDUCIBLE CLI
predictions are reported as U; D-tests are evaluated separately. KAN has no
paired AST; DOX and SXT have profile entries but no implemented mechanisms.

## Data availability

The benchmark comprises **7,951 genomes and 50,762 sample/endpoint comparisons**.
Final library: 67 mechanisms with phenotype observations and 64 untested.
Inputs, source locators, checksums, snapshots, paired predictions and matrices
are in `Saur-update-20261113/benchmark-20261201/` in the parent workspace.
The final two deletions were audited separately in
`Saur-update-20261113/round8-rescore-20261201.json`.

The 133-rule execution used exact deletion-only rescoring of 7,934 cached
genomes. Fresh Java/BLAST runs checked all 20 literature genomes under both
libraries and all 21 original genomes with changed final calls. The final
133→131 deletion-only audit changes one TMP prediction without paired AST;
none of the 50,762 comparisons changes. The raw 133-rule outputs are preserved
as executed, rather than relabelled as fresh 131-rule BLAST results. No FASTQs
were downloaded or assembled. Earlier evaluations and review prose are in the
[working history](1280-candidates/evidence-review/working-history-20261201/1280-evaluation-log.md).

## Release comparison summary

On identical inputs, final exact agreement is 48,740/50,762 (96.02%). Compared
with the intermediate baseline there are two fewer false I/R calls, three
additional missed I/R calls and one fewer exact agreement. There are 68 wrong
I/R tiers and 371 unresolved CLI predictions in both versions. The added
literature data are resistance-enriched and do not estimate specificity.

| Endpoint | Baseline exact | Final exact | Change | False I/R baseline → final | Missed I/R baseline → final | Wrong I/R tier baseline → final |
|---|---:|---:|---:|---:|---:|---:|
| AMI | 76/84 (90.48%) | 76/84 (90.48%) | +0 | 5 → 5 | 3 → 3 | 0 → 0 |
| GEN | 4,116/4,207 (97.84%) | 4,116/4,207 (97.84%) | +0 | 43 → 43 | 48 → 48 | 0 → 0 |
| TOB | 594/662 (89.73%) | 594/662 (89.73%) | +0 | 42 → 42 | 25 → 25 | 1 → 1 |
| KAN | No phenotype | No phenotype | — | — | — | — |
| MET | 2,335/2,358 (99.02%) | 2,335/2,358 (99.02%) | +0 | 4 → 4 | 19 → 19 | 0 → 0 |
| PEN | 3,026/3,113 (97.21%) | 3,026/3,113 (97.21%) | +0 | 36 → 36 | 50 → 50 | 1 → 1 |
| FUS | 3,344/3,412 (98.01%) | 3,343/3,412 (97.98%) | -1 | 29 → 28 | 39 → 41 | 0 → 0 |
| VAN | 2,966/3,034 (97.76%) | 2,966/3,034 (97.76%) | +0 | 0 → 0 | 68 → 68 | 0 → 0 |
| CLI | 2,336/2,913 (80.19%) | 2,336/2,913 (80.19%) | +0 | 43 → 43 | 163 → 163 | 0 → 0 |
| ERY | 4,065/4,243 (95.80%) | 4,065/4,243 (95.80%) | +0 | 83 → 83 | 89 → 89 | 6 → 6 |
| MUP | 2,169/2,209 (98.19%) | 2,169/2,209 (98.19%) | +0 | 22 → 22 | 8 → 8 | 10 → 10 |
| LNZ | 2,496/2,504 (99.68%) | 2,496/2,504 (99.68%) | +0 | 1 → 1 | 7 → 7 | 0 → 0 |
| TCY | 3,615/3,678 (98.29%) | 3,615/3,678 (98.29%) | +0 | 32 → 32 | 30 → 30 | 1 → 1 |
| DOX | 89/98 (90.82%) | 89/98 (90.82%) | +0 | 0 → 0 | 9 → 9 | 0 → 0 |
| TMP | 632/640 (98.75%) | 632/640 (98.75%) | +0 | 0 → 0 | 8 → 8 | 0 → 0 |
| SXT | 1,932/2,267 (85.22%) | 1,932/2,267 (85.22%) | +0 | 0 → 0 | 335 → 335 | 0 → 0 |
| DAP | 1,226/1,241 (98.79%) | 1,226/1,241 (98.79%) | +0 | 0 → 0 | 15 → 15 | 0 → 0 |
| RIF | 3,784/3,808 (99.37%) | 3,784/3,808 (99.37%) | +0 | 8 → 8 | 14 → 14 | 2 → 2 |
| CIP | 3,209/3,249 (98.77%) | 3,209/3,249 (98.77%) | +0 | 11 → 10 | 27 → 28 | 2 → 2 |
| MFX | 1,098/1,201 (91.42%) | 1,098/1,201 (91.42%) | +0 | 22 → 22 | 37 → 37 | 44 → 44 |
| TEC | 1,392/1,401 (99.36%) | 1,392/1,401 (99.36%) | +0 | 0 → 0 | 9 → 9 | 0 → 0 |
| FOX | 1,454/1,558 (93.32%) | 1,454/1,558 (93.32%) | +0 | 96 → 96 | 8 → 8 | 0 → 0 |
| OXA | 2,218/2,301 (96.39%) | 2,218/2,301 (96.39%) | +0 | 59 → 59 | 23 → 23 | 1 → 1 |
| FOX_SCREEN | 569/581 (97.93%) | 569/581 (97.93%) | +0 | 8 → 8 | 4 → 4 | 0 → 0 |

## Pooled phenotype–genotype concordance matrices

Each cell is baseline → final; U denotes unresolved/inducible interpretation.

| Endpoint | Phenotype | Predicted S | Predicted I | Predicted R | U |
|---|---|---:|---:|---:|---:|
| AMI | S | 7 → 7 | 0 → 0 | 5 → 5 | 0 → 0 |
| AMI | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AMI | R | 3 → 3 | 0 → 0 | 69 → 69 | 0 → 0 |
| GEN | S | 3621 → 3621 | 0 → 0 | 43 → 43 | 0 → 0 |
| GEN | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| GEN | R | 48 → 48 | 0 → 0 | 495 → 495 | 0 → 0 |
| TOB | S | 415 → 415 | 0 → 0 | 42 → 42 | 0 → 0 |
| TOB | I | 0 → 0 | 0 → 0 | 1 → 1 | 0 → 0 |
| TOB | R | 25 → 25 | 0 → 0 | 179 → 179 | 0 → 0 |
| MET | S | 891 → 891 | 0 → 0 | 4 → 4 | 0 → 0 |
| MET | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| MET | R | 19 → 19 | 0 → 0 | 1444 → 1444 | 0 → 0 |
| PEN | S | 251 → 251 | 0 → 0 | 36 → 36 | 0 → 0 |
| PEN | I | 0 → 0 | 0 → 0 | 1 → 1 | 0 → 0 |
| PEN | R | 50 → 50 | 0 → 0 | 2775 → 2775 | 0 → 0 |
| FUS | S | 2624 → 2625 | 0 → 0 | 29 → 28 | 0 → 0 |
| FUS | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| FUS | R | 39 → 41 | 0 → 0 | 720 → 718 | 0 → 0 |
| VAN | S | 2954 → 2954 | 0 → 0 | 0 → 0 | 0 → 0 |
| VAN | I | 19 → 19 | 0 → 0 | 0 → 0 | 0 → 0 |
| VAN | R | 49 → 49 | 0 → 0 | 12 → 12 | 0 → 0 |
| CLI | S | 1727 → 1727 | 0 → 0 | 43 → 43 | 125 → 125 |
| CLI | I | 1 → 1 | 0 → 0 | 0 → 0 | 0 → 0 |
| CLI | R | 162 → 162 | 0 → 0 | 609 → 609 | 246 → 246 |
| ERY | S | 2472 → 2472 | 0 → 0 | 83 → 83 | 0 → 0 |
| ERY | I | 6 → 6 | 0 → 0 | 6 → 6 | 0 → 0 |
| ERY | R | 83 → 83 | 0 → 0 | 1593 → 1593 | 0 → 0 |
| MUP | S | 2085 → 2085 | 0 → 0 | 22 → 22 | 0 → 0 |
| MUP | I | 1 → 1 | 0 → 0 | 10 → 10 | 0 → 0 |
| MUP | R | 7 → 7 | 0 → 0 | 84 → 84 | 0 → 0 |
| LNZ | S | 2490 → 2490 | 0 → 0 | 1 → 1 | 0 → 0 |
| LNZ | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| LNZ | R | 7 → 7 | 0 → 0 | 6 → 6 | 0 → 0 |
| TCY | S | 3156 → 3156 | 0 → 0 | 32 → 32 | 0 → 0 |
| TCY | I | 1 → 1 | 0 → 0 | 1 → 1 | 0 → 0 |
| TCY | R | 29 → 29 | 0 → 0 | 459 → 459 | 0 → 0 |
| DOX | S | 89 → 89 | 0 → 0 | 0 → 0 | 0 → 0 |
| DOX | I | 7 → 7 | 0 → 0 | 0 → 0 | 0 → 0 |
| DOX | R | 2 → 2 | 0 → 0 | 0 → 0 | 0 → 0 |
| TMP | S | 607 → 607 | 0 → 0 | 0 → 0 | 0 → 0 |
| TMP | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| TMP | R | 8 → 8 | 0 → 0 | 25 → 25 | 0 → 0 |
| SXT | S | 1932 → 1932 | 0 → 0 | 0 → 0 | 0 → 0 |
| SXT | I | 3 → 3 | 0 → 0 | 0 → 0 | 0 → 0 |
| SXT | R | 332 → 332 | 0 → 0 | 0 → 0 | 0 → 0 |
| DAP | S | 1223 → 1223 | 0 → 0 | 0 → 0 | 0 → 0 |
| DAP | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| DAP | R | 15 → 15 | 0 → 0 | 3 → 3 | 0 → 0 |
| RIF | S | 3731 → 3731 | 0 → 0 | 8 → 8 | 0 → 0 |
| RIF | I | 1 → 1 | 0 → 0 | 2 → 2 | 0 → 0 |
| RIF | R | 13 → 13 | 0 → 0 | 53 → 53 | 0 → 0 |
| CIP | S | 1724 → 1725 | 0 → 0 | 11 → 10 | 0 → 0 |
| CIP | I | 0 → 0 | 0 → 0 | 2 → 2 | 0 → 0 |
| CIP | R | 27 → 28 | 0 → 0 | 1485 → 1484 | 0 → 0 |
| MFX | S | 616 → 616 | 0 → 0 | 22 → 22 | 0 → 0 |
| MFX | I | 7 → 7 | 0 → 0 | 44 → 44 | 0 → 0 |
| MFX | R | 30 → 30 | 0 → 0 | 482 → 482 | 0 → 0 |
| TEC | S | 1391 → 1391 | 0 → 0 | 0 → 0 | 0 → 0 |
| TEC | I | 1 → 1 | 0 → 0 | 0 → 0 | 0 → 0 |
| TEC | R | 8 → 8 | 0 → 0 | 1 → 1 | 0 → 0 |
| FOX | S | 378 → 378 | 0 → 0 | 96 → 96 | 0 → 0 |
| FOX | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| FOX | R | 8 → 8 | 0 → 0 | 1076 → 1076 | 0 → 0 |
| OXA | S | 1153 → 1153 | 0 → 0 | 59 → 59 | 0 → 0 |
| OXA | I | 0 → 0 | 0 → 0 | 1 → 1 | 0 → 0 |
| OXA | R | 23 → 23 | 0 → 0 | 1065 → 1065 | 0 → 0 |
| FOX_SCREEN | S | 73 → 73 | 0 → 0 | 8 → 8 | 0 → 0 |
| FOX_SCREEN | I | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| FOX_SCREEN | R | 4 → 4 | 0 → 0 | 496 → 496 | 0 → 0 |

## Interpretation for the final set

- All 21 added phenotype comparisons agree. Nine formerly untested mechanisms
  were observed at the 133-rule stage; two co-carried singleton mechanisms were
  subsequently removed, leaving seven newly covered retained mechanisms.
- The dfrB triple and van operon rules retain required partners. vanZ alone
  remains by curator decision, with only co-carriage evidence in VRS1.
- N474K remains R despite one I observation; V588F remains R despite mixed
  MUP categories. The evidence table records these explicit decisions.
- No disruption rule was added: identical disrupted ileS-2 alleles occurred
  in S and R carriers, and ermC S carriers supplied no coding-disruption rule.
- An observed association or absence of false positives is not proof that an
  individual component is sufficient. Untested rules remain visibly unvalidated.
