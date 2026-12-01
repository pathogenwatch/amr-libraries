# *S. aureus* AMR library 1280 change log

Updated: 2026-12-01

This log records the December 2026 update of `1280.toml`:
138 original mechanisms → **131 final mechanisms**, 45 → 49 reference targets,
and 19 → 21 profile drugs. Sixteen combination mechanisms were added and
23 standalone mechanisms removed or replaced. AMRFinderPlus and ResFinder
supplied candidates; CARD and primary literature informed interpretation. Rules were
also checked against genome+phenotype data where possible.

## Corrections to existing library data

| Change | Reason |
|---|---|
| `grlB R470D` → `N470D` | Corrected the reference-residue label; position and alternate D unchanged. |
| `fusA N453I` → `M453I` | Corrected the reference-residue label; the standalone rule was subsequently removed. |
| `fusA D436G` → `D463G` | Corrected the coordinate typo; retained at the literature-supported position. |
| `erm33`: remove trailing base after stop codon | Corrected 733 to 732 nt without altering the encoded protein. |
| `aphA-3`: remove TOB; retain AMI/KAN | Corrected the enzyme's drug spectrum. |
| `vanZ`: remove VAN; retain TEC | Isolated vanZ does not establish VAN resistance. TEC retained by curator decision with co-carriage caveat. |
| Retain `ermA_SDS` and `ermC_LP` regulation | Existing expert-reviewed interpretation preserved. |

## New reference sequences

| Library entry | Source | Reason |
|---|---|---|
| `vanR-A`, `vanS-A`, `vanH-A`, `vanX-A` | AMRFinderPlus references, matched to native VRS1 plasmid [AE017171.1](https://www.ncbi.nlm.nih.gov/nuccore/AE017171.1) | Complete the functional van operon around existing `vanA`. Each new target requires 100% reference coverage and 80% identity. Exact source accessions are in [followup-review.json](1280-candidates/evidence-review/followup-review.json). |

Other existing reference sequences and thresholds are unchanged, apart from
the `erm33` trailing-base correction. Unused legacy reference targets remain.

## New or changed phenotype rules

| Rule | Source | Reason |
|---|---|---|
| Add SXT and DOX to the profile | [Antimicrobial scope review](1280-antimicrobial-scope-review.md) | Co-trimoxazole and doxycycline are declared endpoints; no resistance mechanisms for them were imported in this update. |
| VAN: `vanR-A + vanS-A + vanH-A + vanA + vanX-A` → R | Native VRS1 and [VRSA genomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC3372964/) | Require the minimum functional operon; replace gene-only vanA. Twelve R carriers in the benchmark. |
| TEC: minimum van core + `vanZ` → R | [VRS1 phenotype](https://www.beiresources.org/ProductInformationSheet/tabid/784/Default.aspx?doc=47815.pdf) and operon literature | Complete observed context; not a claim that vanZ is necessary. Standalone vanZ retained separately by curator decision. |
| Eight explicit QRDR combinations for CIP/MFX | Drug-specific literature in [evidence](1280-evidence.md) | Preserve complete observed genotypes and endpoint-specific scope; no arbitrary variant cross-product. |
| FUS: `E444V + L461F`, `F652S + Y654N`, `A376V + L461F + D463G + A655P` in fusA | Primary mutant/isolate studies | Encode complete resistant alleles; the F652S/Y654N pair replaces both singletons. |
| LNZ: `rplC G155R + M169L` → R | [19752277](https://pubmed.ncbi.nlm.nih.gov/19752277/) | Preserve the complete published genotype. G155R also has separate evidence and remains as a singleton. |
| RIF: `rpoB H481N + A477T` → R | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | Preserve the experimentally tested high-level genotype; A477T alone removed. |
| TMP: `dfrB L21V + N60I + F99Y` → R | [36935372](https://pubmed.ncbi.nlm.nih.gov/36935372/) | Complete resistant allele; L21V alone removed, F99Y retained independently. |

## Removed standalone mechanisms

Each row is one original mechanism removed or replaced. Gene-only vanA
covered both VAN and TEC. Supported combinations containing these variants
remain where specified.

| Endpoint | Removed rule | Reason | Sources |
|---|---|---|---|
| FUS | `fusA L461F` → R | no qualifying direct standalone literature support found; documented resistant literature genotypes contain partners. Compound rules retained. | [B082](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round2.json); reviewed literature: [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) |
| CIP | `grlB P585S` → R | all observed carriers have other active CIP rules. | [B046](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round2.json); reviewed literature: [20407243](https://pubmed.ncbi.nlm.nih.gov/20407243/); [21996946](https://pubmed.ncbi.nlm.nih.gov/21996946/) |
| CIP | `grlB P451S` → R | all observed carriers have other active CIP rules. | [B044](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round2.json); reviewed literature: [12812718](https://pubmed.ncbi.nlm.nih.gov/12812718/) |
| CIP | `gyrA G106D` → R | all observed carriers have other active CIP rules. | [B056](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round2.json); reviewed literature: [9593159](https://pubmed.ncbi.nlm.nih.gov/9593159/) |
| CIP | `gyrA S84A` → R | no direct standalone resistance support verified; primary Table 3 resistant derivative also has GrlA S80F. Combination retained. | [B051](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round3.json); reviewed literature: [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/); [21245444](https://pubmed.ncbi.nlm.nih.gov/21245444/) |
| CIP | `gyrA S85P` → R | complete combination retained. | [B052](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round3.json); reviewed literature: [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/); [21245444](https://pubmed.ncbi.nlm.nih.gov/21245444/) |
| CIP | `grlB D432V` → R | all 12 observed R carriers have other active CIP mechanisms and no direct standalone resistance support was verified. | [B039](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round4.json); reviewed literature: [20407243](https://pubmed.ncbi.nlm.nih.gov/20407243/); [21996946](https://pubmed.ncbi.nlm.nih.gov/21996946/) |
| CIP | `gyrA S84L` → R | User approved removal of standalone rule; full target combinations retained. | [B049](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round5.json); reviewed literature: [11557465](https://pubmed.ncbi.nlm.nih.gov/11557465/) |
| CIP | `gyrA S84V` → R | User approved removal of standalone rule; no reference sequence changes. | [B050](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130-round5.json) |
| TMP | `dfrB H31N` → R | No supporting phenotype evidence or direct literature support for standalone resistance. | [B131](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json); reviewed literature: [22491688](https://pubmed.ncbi.nlm.nih.gov/22491688/); [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/) |
| LNZ | `rplD K68Q` → R | No supporting phenotype evidence or direct literature support; reviewed single-mutant experiment remained susceptible. | [B099](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json); reviewed literature: [19752277](https://pubmed.ncbi.nlm.nih.gov/19752277/) |
| RIF | `rpoB A477T` → R | No supporting phenotype evidence or direct literature support for standalone resistance; H481N/A477T combination retained. | [B122](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json); reviewed literature: [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/); [20202188](https://pubmed.ncbi.nlm.nih.gov/20202188/) |
| LNZ | `rplC G152D` → R | No unconfounded supporting phenotype evidence or direct literature support for standalone resistance; both resistant carriers have cfr. | [B101](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json); reviewed literature: [19752277](https://pubmed.ncbi.nlm.nih.gov/19752277/) |
| RIF | `rpoB D552N` → R | Insufficient supporting phenotype evidence or direct literature support. | [B119](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json) |
| DAP | `mprF S295L` → R | Insufficient supporting phenotype evidence or direct literature support for an unconditional R rule. | [B137](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json); reviewed literature: [16723576](https://pubmed.ncbi.nlm.nih.gov/16723576/) |
| MUP | `ileS-1 V631F` → R | Insufficient supporting phenotype evidence or direct literature support for an unconditional R rule. | [B108](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json); reviewed literature: [11796355](https://pubmed.ncbi.nlm.nih.gov/11796355/) |
| FUS | `fusA M453I` → R | Insufficient supporting phenotype evidence or direct literature support for an unconditional R rule. | [B076](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json); reviewed literature: [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) |
| CIP | `gyrA E88K` → R | No unconfounded supporting phenotype evidence or direct literature support for standalone resistance; S80F/E88K combination retained. All susceptible observations come from the source under review. The initial 69 S calls were from the subsequently excluded PMID32562543 source and are not used as current counterevidence. | [B053](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261130.json); reviewed literature: [9593159](https://pubmed.ncbi.nlm.nih.gov/9593159/) |
| CIP | `grlA E84K` → R | remove standalone rule after 1 R / 1 S without another active mechanism; retain all compound rules. Single-mutant CIP MIC 1.56 mg/L did not meet the reviewed resistance cutoffs (EUCAST R >2; FDA R ≥4 mg/L). | [B036](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261201-round7.json); reviewed literature: [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/); [9593159](https://pubmed.ncbi.nlm.nih.gov/9593159/); [8723458](https://pubmed.ncbi.nlm.nih.gov/8723458/) |
| TMP | `dfrB L21V` → R | remove standalone L21V; R38 carries F99Y and the complete L21V/N60I/F99Y allele. Compound rule retained. | [B130](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261201-round8.json); reviewed literature: [36935372](https://pubmed.ncbi.nlm.nih.gov/36935372/) |
| VAN + TEC | `vanA` → R | remove gene-only vanA for both endpoints; minimum-core VAN and operon-plus-vanZ TEC rules retained. | [B032](1280-candidates/evidence-review/original-rules.json); [decision](1280-candidates/evidence-review/benchmark-decisions-20261201-round8.json); reviewed literature: [24454941](https://pubmed.ncbi.nlm.nih.gov/24454941/) |
| FUS | `fusA F652S` → R | Replaced by fusA F652S + Y654N. Published mutant T975 has both substitutions, MIC 8 mg/L; the experiment does not establish either singleton. | [B090](1280-candidates/evidence-review/original-rules.json); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) |
| FUS | `fusA Y654N` → R | Replaced by fusA F652S + Y654N. Published mutant T975 has both substitutions, MIC 8 mg/L; the experiment does not establish either singleton. | [B091](1280-candidates/evidence-review/original-rules.json); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) |

## Source candidates not imported

AMRFinderPlus and ResFinder/PointFinder candidates that were not imported,
with individual reasons and sources, are recorded in
[1280-excluded-log.md](1280-excluded-log.md).

AMRrules supplied no qualifying imports; its separate catalogue review is in
[1280-amrrules-review.md](1280-amrrules-review.md). Sensitive-carrier checks
supplied no reliable disruption override; see the
[investigation](1280-sensitive-gene-integrity.md).

Retained evidence gaps and phenotype caveats are explicit in
[1280-evidence.md](1280-evidence.md). Benchmark methods, source exclusions and
final concordance are in [1280-evaluation-log.md](1280-evaluation-log.md).
