# *S. aureus* AMR library 1280 evaluation log

Updated: 2026-12-03
Release version: `0.0.24`
Baseline version: `0.0.23`

The comparison uses the original library tagged `0.0.23`. `NOT_FOUND` is counted
as susceptible (S). Rows in every phenotype–genotype concordance matrix are
the reference phenotype and columns are the Paarsnp prediction.

The original library was evaluated, along with candidate genes and SNPs from AMRFinderPlus, ResFinder, and AMRrules.

## Test sets

| Test set            | Genome source / URL                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Phenotype data and purpose                                                                           | Citation                                                                                                                                                                                                                                                                           |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CABBAGE 2026-07     | [Part 1](https://pathogen.watch/collections/wrASGVzRxMvsdURsHu1ro5-s-aureus-amr-benchmark-1280-0024-cabbage-july-2026-1-of-3) (2,450 genomes), [Part 2](https://pathogen.watch/collections/pbY37emBSCnPTJqDkRkAL5-s-aureus-amr-benchmark-1280-0024-cabbage-july-2026-2-of-3) (2,449 genomes), [Part 3](https://pathogen.watch/collections/qnrjiQjGFAZgJMVvhUR2oY-s-aureus-amr-benchmark-1280-0024-cabbage-july-2026-3-of-3) (2,449 genomes). 7,353 benchmark genomes from NCBI assemblies and AllTheBacteria. | Public original AST categories; main benchmark                                                       | [CABBAGE](https://www.ebi.ac.uk/amr/)                                                                                                                                                                                                                                              |
| Cambridge 2020      | [Cambridge 2020 on Pathogenwatch](https://pathogen.watch/collections/3TTdgHaGkeS38iWAURcor7-s-aureus-amr-benchmark-1280-0024-cambridge-2020). 777 retained AllTheBacteria assemblies; subset of CABBAGE.                                                                                                                                                                                                                                                                                                      | Original disk AST; retained once in pooled counts                                                    | [Kumar et al.](https://doi.org/10.1093/jac/dkz570)                                                                                                                                                                                                                                 |
| Saudi Arabia 2025   | [Saudi Arabia 2025 on Pathogenwatch](https://pathogen.watch/collections/wbUKNbKNjF9z4BRR1zRbLA-s-aureus-amr-benchmark-1280-0024-saudi-arabia-2025). 581 retained NCBI / AllTheBacteria assemblies.                                                                                                                                                                                                                                                                                                            | Authors' VITEK categories; complementary collection                                                  | [Alarawi et al.](https://doi.org/10.1099/mgen.0.001540)                                                                                                                                                                                                                            |
| Literature controls | [Literature controls on Pathogenwatch](https://pathogen.watch/collections/h3Q3Cwd7pYPDP8vaamCmma-s-aureus-amr-benchmark-1280-0024-literature-controls). 17 new genomes plus three existing DAP genomes; published FASTAs / AllTheBacteria.                                                                                                                                                                                                                                                                    | 21 added comparisons: 12 VAN, one TEC, three LNZ, one PEN, one TMP, three DAP; all R, all concordant | [VRSA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3372964/); [LGA251](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829197/); [R38](https://pmc.ncbi.nlm.nih.gov/articles/PMC10154128/); [DAP](https://doi.org/10.3389/fmicb.2021.639660); [LNZ](https://doi.org/10.1093/jacamr/dlaf108) |

- Assemblies with metric flags or conflicting original annotations are excluded.
- We also identified an import error into CABBAGE for genomes from Castro *et al* (2020), so these genomes were also
  excluded.
- Pathogenwatch species assignments excluded 8 benchmark assemblies from the public *S. aureus* collections (5 CABBAGE
  and 3 Saudi Arabia). Pathogenwatch assigned these assemblies to *Acinetobacter baumannii* (SAMN38637788; confirmed by MLST),
  *Mammaliicoccus sciuri* (SAMN02391337), *Staphylococcus argenteus* (SAMEA114860321, SAMEA114860491, SAMEA114860752,
  SAMN26198723), *Staphylococcus haemolyticus* (SAMEA2041213, SAMN30236620).
- Original categories are retained without silently reinterpreting historical MICs.
- The Pathogenwatch API capped collections at 3,000 genomes, so the CABBAGE genomes are split into three collections by
  sample accession.
- INDUCIBLE CLI predictions were not validated . KAN has no
  paired AST; DOX and SXT have profile entries but no implemented mechanisms.

## Data availability

- The [phenotype CSV](./1280-evaluation-phenotypes.csv) contains one row per
  benchmark genome and the S/I/R categories used in the comparisons. A blank
  cell means no phenotype was used for that genome and antimicrobial.
- FASTA files can be downloaded from the Pathogenwatch collections in
  [Test sets](#test-sets). The CSV also lists source assembly URLs, including
  for the eight genomes outside the public collections.

## Benchmark methods

The benchmark comprises **7,951 genomes and 50,181 sample–antimicrobial comparisons**.
Of the 104 final mechanisms, 66 had matched phenotype observations and 38 had none.
Phenotypes come from the published cohorts and targeted literature controls
described above. Source categories were retained without inventing missing
phenotypes; all qualitative cefoxitin-screen records are excluded.

The baseline reuses 7,934 original-library Java/BLAST outputs after checking
their recorded checksums, tagged library content and assembly identities.
Fresh baseline runs cover all 20 literature genomes, including 17 added
for this evaluation. All inputs were FASTA assemblies.

The 104-rule library was evaluated by rescoring cached predictions with the
removed rules omitted. None of the 50,181 phenotype comparisons changed
after the legacy rule removals or the teicoplanin assignment removal from
`rpoB A621E`. All 12 genomes that triggered the standalone `vanZ` rule also
triggered the retained teicoplanin combination. One genome, SAMN02391337,
lost a linezolid resistance prediction after removal of standalone
`rplC M169L`. It had no matched linezolid phenotype. Fresh Java/BLAST runs
with the 104-rule library agreed with the rescored predictions for all
20 literature genomes and the two additional genomes that triggered a removed
rule.

## Release comparison summary

For antimicrobials present in both libraries: exact agreement 45,646/47,445 (96.21%) → 46,150/47,445 (97.27%); change
+504.
False I/R 570 → 534; missed I/R 1,204 → 693; wrong I/R tier 25 → 68.

Across the complete candidate profile: exact agreement 45,646/49,810 (91.64%) → 48,171/49,810 (96.71%); change +2,525.
False I/R 570 → 534; missed I/R 1,204 → 1,037; wrong I/R tier 25 → 68.

Exact agreement means identical S/I/R categories. “False I/R” counts an I or R
prediction for a phenotype-S isolate; “missed I/R” counts an S prediction for a
phenotype-I/R isolate; “wrong I/R tier” counts an I/R prediction that has the
wrong non-susceptible category.

| Antimicrobial |       Baseline exact |          Final exact | Change | False I/R baseline → final | Missed I/R baseline → final | Wrong I/R tier baseline → final |
|---------------|---------------------:|---------------------:|-------:|---------------------------:|----------------------------:|--------------------------------:|
| AMI           |       76/84 (90.48%) |       76/84 (90.48%) |     +0 |                      5 → 5 |                       3 → 3 |                           0 → 0 |
| GEN           | 4,116/4,207 (97.84%) | 4,116/4,207 (97.84%) |     +0 |                    43 → 43 |                     48 → 48 |                           0 → 0 |
| TOB           |     555/662 (83.84%) |     594/662 (89.73%) |    +39 |                    89 → 42 |                     17 → 25 |                           1 → 1 |
| KAN           |         No phenotype |         No phenotype |      — |                          — |                           — |                               — |
| MET           | 2,335/2,358 (99.02%) | 2,335/2,358 (99.02%) |     +0 |                      4 → 4 |                     19 → 19 |                           0 → 0 |
| PEN           | 3,026/3,113 (97.21%) | 3,026/3,113 (97.21%) |     +0 |                    36 → 36 |                     50 → 50 |                           1 → 1 |
| FUS           | 3,344/3,412 (98.01%) | 3,343/3,412 (97.98%) |     -1 |                    30 → 28 |                     38 → 41 |                           0 → 0 |
| VAN           | 2,966/3,034 (97.76%) | 2,966/3,034 (97.76%) |     +0 |                      0 → 0 |                     68 → 68 |                           0 → 0 |
| CLI*          | 2,336/2,542 (91.90%) | 2,336/2,542 (91.90%) |     +0 |                    43 → 43 |                   163 → 163 |                           0 → 0 |
| ERY           | 4,065/4,243 (95.80%) | 4,065/4,243 (95.80%) |     +0 |                    83 → 83 |                     89 → 89 |                           6 → 6 |
| MUP           | 2,168/2,209 (98.14%) | 2,169/2,209 (98.19%) |     +1 |                    23 → 22 |                       7 → 8 |                         11 → 10 |
| LNZ           | 2,495/2,504 (99.64%) | 2,496/2,504 (99.68%) |     +1 |                      2 → 1 |                       7 → 7 |                           0 → 0 |
| TCY           | 3,615/3,678 (98.29%) | 3,615/3,678 (98.29%) |     +0 |                    32 → 32 |                     30 → 30 |                           1 → 1 |
| DOX           |         0/98 (0.00%) |       89/98 (90.82%) |    +89 |                      0 → 0 |                       0 → 9 |                           0 → 0 |
| TMP           |     631/640 (98.59%) |     632/640 (98.75%) |     +1 |                      1 → 0 |                       8 → 8 |                           0 → 0 |
| SXT           |      0/2,267 (0.00%) | 1,932/2,267 (85.22%) |  +1932 |                      0 → 0 |                     0 → 335 |                           0 → 0 |
| DAP           | 1,225/1,241 (98.71%) | 1,226/1,241 (98.79%) |     +1 |                      2 → 0 |                     14 → 15 |                           0 → 0 |
| RIF           | 3,782/3,808 (99.32%) | 3,784/3,808 (99.37%) |     +2 |                     11 → 8 |                     13 → 14 |                           2 → 2 |
| CIP           | 3,209/3,249 (98.77%) | 3,209/3,249 (98.77%) |     +0 |                    11 → 10 |                     27 → 28 |                           2 → 2 |
| MFX           |   638/1,201 (53.12%) | 1,098/1,201 (91.42%) |   +460 |                     0 → 22 |                    563 → 37 |                          0 → 44 |
| TEC           | 1,392/1,401 (99.36%) | 1,392/1,401 (99.36%) |     +0 |                      0 → 0 |                       9 → 9 |                           0 → 0 |
| FOX           | 1,454/1,558 (93.32%) | 1,454/1,558 (93.32%) |     +0 |                    96 → 96 |                       8 → 8 |                           0 → 0 |
| OXA           | 2,218/2,301 (96.39%) | 2,218/2,301 (96.39%) |     +0 |                    59 → 59 |                     23 → 23 |                           1 → 1 |

## Pooled phenotype–genotype concordance matrices

Each cell is baseline → final. Inducible CLI calls are omitted from S/I/R counts; see the asterisk note below.

| Antimicrobial | Phenotype | Predicted S | Predicted I | Predicted R |
|---------------|-----------|------------:|------------:|------------:|
| AMI           | S         |       7 → 7 |       0 → 0 |       5 → 5 |
| AMI           | I         |       0 → 0 |       0 → 0 |       0 → 0 |
| AMI           | R         |       3 → 3 |       0 → 0 |     69 → 69 |
| GEN           | S         | 3621 → 3621 |       0 → 0 |     43 → 43 |
| GEN           | I         |       0 → 0 |       0 → 0 |       0 → 0 |
| GEN           | R         |     48 → 48 |       0 → 0 |   495 → 495 |
| TOB           | S         |   368 → 415 |       0 → 0 |     89 → 42 |
| TOB           | I         |       0 → 0 |       0 → 0 |       1 → 1 |
| TOB           | R         |     17 → 25 |       0 → 0 |   187 → 179 |
| MET           | S         |   891 → 891 |       0 → 0 |       4 → 4 |
| MET           | I         |       0 → 0 |       0 → 0 |       0 → 0 |
| MET           | R         |     19 → 19 |       0 → 0 | 1444 → 1444 |
| PEN           | S         |   251 → 251 |       0 → 0 |     36 → 36 |
| PEN           | I         |       0 → 0 |       0 → 0 |       1 → 1 |
| PEN           | R         |     50 → 50 |       0 → 0 | 2775 → 2775 |
| FUS           | S         | 2623 → 2625 |       0 → 0 |     30 → 28 |
| FUS           | I         |       0 → 0 |       0 → 0 |       0 → 0 |
| FUS           | R         |     38 → 41 |       0 → 0 |   721 → 718 |
| VAN           | S         | 2954 → 2954 |       0 → 0 |       0 → 0 |
| VAN           | I         |     19 → 19 |       0 → 0 |       0 → 0 |
| VAN           | R         |     49 → 49 |       0 → 0 |     12 → 12 |
| CLI*          | S         | 1727 → 1727 |       0 → 0 |     43 → 43 |
| CLI*          | I         |       1 → 1 |       0 → 0 |       0 → 0 |
| CLI*          | R         |   162 → 162 |       0 → 0 |   609 → 609 |
| ERY           | S         | 2472 → 2472 |       0 → 0 |     83 → 83 |
| ERY           | I         |       6 → 6 |       0 → 0 |       6 → 6 |
| ERY           | R         |     83 → 83 |       0 → 0 | 1593 → 1593 |
| MUP           | S         | 2084 → 2085 |       0 → 0 |     23 → 22 |
| MUP           | I         |       0 → 1 |       0 → 0 |     11 → 10 |
| MUP           | R         |       7 → 7 |       0 → 0 |     84 → 84 |
| LNZ           | S         | 2489 → 2490 |       0 → 0 |       2 → 1 |
| LNZ           | I         |       0 → 0 |       0 → 0 |       0 → 0 |
| LNZ           | R         |       7 → 7 |       0 → 0 |       6 → 6 |
| TCY           | S         | 3156 → 3156 |       0 → 0 |     32 → 32 |
| TCY           | I         |       1 → 1 |       0 → 0 |       1 → 1 |
| TCY           | R         |     29 → 29 |       0 → 0 |   459 → 459 |
| DOX           | S         |      0 → 89 |       0 → 0 |       0 → 0 |
| DOX           | I         |       0 → 7 |       0 → 0 |       0 → 0 |
| DOX           | R         |       0 → 2 |       0 → 0 |       0 → 0 |
| TMP           | S         |   606 → 607 |       0 → 0 |       1 → 0 |
| TMP           | I         |       0 → 0 |       0 → 0 |       0 → 0 |
| TMP           | R         |       8 → 8 |       0 → 0 |     25 → 25 |
| SXT           | S         |    0 → 1932 |       0 → 0 |       0 → 0 |
| SXT           | I         |       0 → 3 |       0 → 0 |       0 → 0 |
| SXT           | R         |     0 → 332 |       0 → 0 |       0 → 0 |
| DAP           | S         | 1221 → 1223 |       0 → 0 |       2 → 0 |
| DAP           | I         |       0 → 0 |       0 → 0 |       0 → 0 |
| DAP           | R         |     14 → 15 |       0 → 0 |       4 → 3 |
| RIF           | S         | 3728 → 3731 |       0 → 0 |      11 → 8 |
| RIF           | I         |       1 → 1 |       0 → 0 |       2 → 2 |
| RIF           | R         |     12 → 13 |       0 → 0 |     54 → 53 |
| CIP           | S         | 1724 → 1725 |       0 → 0 |     11 → 10 |
| CIP           | I         |       0 → 0 |       0 → 0 |       2 → 2 |
| CIP           | R         |     27 → 28 |       0 → 0 | 1485 → 1484 |
| MFX           | S         |   638 → 616 |       0 → 0 |      0 → 22 |
| MFX           | I         |      51 → 7 |       0 → 0 |      0 → 44 |
| MFX           | R         |    512 → 30 |       0 → 0 |     0 → 482 |
| TEC           | S         | 1391 → 1391 |       0 → 0 |       0 → 0 |
| TEC           | I         |       1 → 1 |       0 → 0 |       0 → 0 |
| TEC           | R         |       8 → 8 |       0 → 0 |       1 → 1 |
| FOX           | S         |   378 → 378 |       0 → 0 |     96 → 96 |
| FOX           | I         |       0 → 0 |       0 → 0 |       0 → 0 |
| FOX           | R         |       8 → 8 |       0 → 0 | 1076 → 1076 |
| OXA           | S         | 1153 → 1153 |       0 → 0 |     59 → 59 |
| OXA           | I         |       0 → 0 |       0 → 0 |       1 → 1 |
| OXA           | R         |     23 → 23 |       0 → 0 | 1065 → 1065 |
