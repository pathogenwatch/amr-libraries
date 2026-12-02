# *S. aureus* AMR library 1280 change log

Updated: 2026-12-02

This log records the December 2026 update of `1280.toml`:
138 original mechanisms → **104 final mechanisms**, 45 → 44 reference targets,
and 19 → 21 profile drugs. Sixteen combination mechanisms were added and
50 standalone mechanisms removed or replaced. AMRFinderPlus and ResFinder
supplied candidates; CARD and primary literature informed interpretation. Rules were
also checked against genome+phenotype data where possible.

## Corrections to existing library data

| Change | Reason |
|---|---|
| `grlB R470D` → `N470D` | Corrected the reference-residue label; position and alternate D unchanged. |
| `fusA N453I` → `M453I` | Corrected the reference-residue label; the standalone rule was subsequently removed. |
| `fusA D436G` → `D463G` | Corrected the coordinate typo. D463G is retained in the supported four-variant combination. |
| `erm33`: remove trailing base after stop codon | Corrected 733 to 732 nt without altering the encoded protein. |
| `aphA-3`: remove TOB; retain AMI/KAN | Corrected the enzyme's drug spectrum. |
| `rpoB A621E` predicts DAP and VAN resistance | Allelic replacement raised DAP and VAN MICs. The study did not report a TEC MIC, so the TEC assignment was removed. [Cui et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2981288/) |
| Retain `ileS-1 G593V` for MUP | Published MICs of 2 and 4 mg/L meet the nasal decolonisation resistance breakpoint. A reported MIC of 1 mg/L shows variation around that breakpoint. [Hurdle et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC525403/), [Lee et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4187773/), [EUCAST v16.1](https://www.eucast.org/fileadmin/eucast/pdf/breakpoints/v_16.1_Breakpoint_Tables.pdf#page=122) |
| Retain `ermA_SDS` and `ermC_LP` regulation | Existing expert-reviewed interpretation preserved. |

## New reference sequences

| Library entry | Source | Reason |
|---|---|---|
| `vanR-A`, `vanS-A`, `vanH-A`, `vanX-A` | AMRFinderPlus references, matched to native VRS1 plasmid [AE017171.1](https://www.ncbi.nlm.nih.gov/nuccore/AE017171.1) | Complete the functional van operon around existing `vanA`. Each new target requires 100% reference coverage and 80% identity. RefSeq proteins: vanR-A WP_001280781.1, vanS-A WP_002305818.1, vanH-A WP_001059542.1 and vanX-A WP_000402347.1. |

Other existing reference sequences and thresholds are unchanged, apart from
the `erm33` trailing-base correction. Unused legacy reference targets remain.

## New or changed phenotype rules

| Rule | Source | Reason |
|---|---|---|
| Add SXT and DOX to the profile | Curator profile-scope decision | Co-trimoxazole and doxycycline are declared antimicrobials; no resistance mechanisms for them were imported in this update. |
| VAN: `vanR-A + vanS-A + vanH-A + vanA + vanX-A` → R | Native VRS1 and [VRSA genomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC3372964/) | Require the minimum functional operon; replace gene-only vanA. Twelve R carriers in the benchmark. |
| TEC: minimum van core + `vanZ` → R | [VRS1 phenotype](https://www.beiresources.org/ProductInformationSheet/tabid/784/Default.aspx?doc=47815.pdf) and operon literature | Encode the complete genotype observed in VRS1. The evidence is for that combination. |
| Eight explicit QRDR combinations for CIP/MFX | [QRDR genotype studies](https://pubmed.ncbi.nlm.nih.gov/21464250/) | Preserve complete observed genotypes and antimicrobial-specific scope; no arbitrary variant cross-product. |
| FUS: `E444V + L461F`, `F652S + Y654N`, `A376V + L461F + D463G + A655P` in fusA | Primary mutant/isolate studies | Encode complete resistant alleles; the F652S/Y654N pair replaces both singletons. |
| LNZ: `rplC G155R + M169L` → R | [19752277](https://pubmed.ncbi.nlm.nih.gov/19752277/) | Preserve the complete published genotype. G155R also has separate evidence and remains as a singleton. |
| RIF: `rpoB H481N + A477T` → R | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | Preserve the experimentally tested high-level genotype; A477T alone removed. |
| TMP: `dfrB L21V + N60I + F99Y` → R | [36935372](https://pubmed.ncbi.nlm.nih.gov/36935372/) | Complete resistant allele; L21V alone removed, F99Y retained independently. |

## Removed standalone mechanisms

Each row is one original mechanism removed or replaced. Supported
combinations containing these genes or variants remain where specified.

| Antimicrobial | Removed rule | Reason | Sources |
|---|---|---|---|
| FUS | `fusA L461F` → R | no qualifying direct standalone literature support found; documented resistant literature genotypes contain partners. Compound rules retained. | B082; curator decision; reviewed literature: [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) |
| CIP | `grlB P585S` → R | all observed carriers have other active CIP rules. | B046; curator decision; reviewed literature: [20407243](https://pubmed.ncbi.nlm.nih.gov/20407243/); [21996946](https://pubmed.ncbi.nlm.nih.gov/21996946/) |
| CIP | `grlB P451S` → R | all observed carriers have other active CIP rules. | B044; curator decision; reviewed literature: [12812718](https://pubmed.ncbi.nlm.nih.gov/12812718/) |
| CIP | `gyrA G106D` → R | all observed carriers have other active CIP rules. | B056; curator decision; reviewed literature: [9593159](https://pubmed.ncbi.nlm.nih.gov/9593159/) |
| CIP | `gyrA S84A` → R | no direct standalone resistance support verified; primary Table 3 resistant derivative also has GrlA S80F. Combination retained. | B051; curator decision; reviewed literature: [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/); [21245444](https://pubmed.ncbi.nlm.nih.gov/21245444/) |
| CIP | `gyrA S85P` → R | complete combination retained. | B052; curator decision; reviewed literature: [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/); [21245444](https://pubmed.ncbi.nlm.nih.gov/21245444/) |
| CIP | `grlB D432V` → R | all 12 observed R carriers have other active CIP mechanisms and no direct standalone resistance support was verified. | B039; curator decision; reviewed literature: [20407243](https://pubmed.ncbi.nlm.nih.gov/20407243/); [21996946](https://pubmed.ncbi.nlm.nih.gov/21996946/) |
| CIP | `gyrA S84L` → R | User approved removal of standalone rule; full target combinations retained. | B049; curator decision; reviewed literature: [11557465](https://pubmed.ncbi.nlm.nih.gov/11557465/) |
| CIP | `gyrA S84V` → R | User approved removal of standalone rule; no reference sequence changes. | B050; curator decision |
| TMP | `dfrB H31N` → R | No supporting phenotype evidence or direct literature support for standalone resistance. | B131; curator decision; reviewed literature: [22491688](https://pubmed.ncbi.nlm.nih.gov/22491688/); [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/) |
| LNZ | `rplD K68Q` → R | No supporting phenotype evidence or direct literature support; reviewed single-mutant experiment remained susceptible. | B099; curator decision; reviewed literature: [19752277](https://pubmed.ncbi.nlm.nih.gov/19752277/) |
| RIF | `rpoB A477T` → R | No supporting phenotype evidence or direct literature support for standalone resistance; H481N/A477T combination retained. | B122; curator decision; reviewed literature: [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/); [20202188](https://pubmed.ncbi.nlm.nih.gov/20202188/) |
| LNZ | `rplC G152D` → R | No unconfounded supporting phenotype evidence or direct literature support for standalone resistance; both resistant carriers have cfr. | B101; curator decision; reviewed literature: [19752277](https://pubmed.ncbi.nlm.nih.gov/19752277/) |
| RIF | `rpoB D552N` → R | Insufficient supporting phenotype evidence or direct literature support. | B119; curator decision |
| DAP | `mprF S295L` → R | Insufficient supporting phenotype evidence or direct literature support for an unconditional R rule. | B137; curator decision; reviewed literature: [16723576](https://pubmed.ncbi.nlm.nih.gov/16723576/) |
| MUP | `ileS-1 V631F` → R | Insufficient supporting phenotype evidence or direct literature support for an unconditional R rule. | B108; curator decision; reviewed literature: [11796355](https://pubmed.ncbi.nlm.nih.gov/11796355/) |
| FUS | `fusA M453I` → R | Insufficient supporting phenotype evidence or direct literature support for an unconditional R rule. | B076; curator decision; reviewed literature: [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) |
| CIP | `gyrA E88K` → R | No unconfounded supporting phenotype evidence or direct literature support for standalone resistance; S80F/E88K combination retained. All susceptible observations come from the source under review. The initial 69 S calls were from the subsequently excluded PMID32562543 source and are not used as current counterevidence. | B053; curator decision; reviewed literature: [9593159](https://pubmed.ncbi.nlm.nih.gov/9593159/) |
| CIP | `grlA E84K` → R | remove standalone rule after 1 R / 1 S without another active mechanism; retain all compound rules. Single-mutant CIP MIC 1.56 mg/L did not meet the reviewed resistance cutoffs (EUCAST R >2; FDA R ≥4 mg/L). | B036; curator decision; reviewed literature: [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/); [9593159](https://pubmed.ncbi.nlm.nih.gov/9593159/); [8723458](https://pubmed.ncbi.nlm.nih.gov/8723458/) |
| TMP | `dfrB L21V` → R | remove standalone L21V; R38 carries F99Y and the complete L21V/N60I/F99Y allele. Compound rule retained. | B130; curator decision; reviewed literature: [36935372](https://pubmed.ncbi.nlm.nih.gov/36935372/) |
| VAN + TEC | `vanA` → R | remove gene-only vanA for both antimicrobials; minimum-core VAN and operon-plus-vanZ TEC rules retained. | B032; curator decision; reviewed literature: [24454941](https://pubmed.ncbi.nlm.nih.gov/24454941/) |
| VAN + TEC | `vanZ` → R | The teicoplanin-resistant benchmark carrier also carries the complete van core. Require the core for VAN and the core plus vanZ for TEC. | B033; curator decision; [VRS1 phenotype](https://www.beiresources.org/ProductInformationSheet/tabid/784/Default.aspx?doc=47815.pdf) |
| FUS | `fusA F652S` → R | Replaced by fusA F652S + Y654N. Published mutant T975 has both substitutions, MIC 8 mg/L; the experiment does not establish either singleton. | B090; [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) |
| FUS | `fusA Y654N` → R | Replaced by fusA F652S + Y654N. Published mutant T975 has both substitutions, MIC 8 mg/L; the experiment does not establish either singleton. | B091; [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) |

## Additional legacy rule removals

The 26 rules below lacked sufficient evidence for standalone resistance in
*S. aureus*. The library still detects variants used in supported combinations.
Five reference targets became unused and were removed: `ereA`, `ereB`, `fusD`,
`mefA` and `mefE`.

| Antimicrobial | Removed rule | Reason | Original rule and sources |
|---|---|---|---|
| CIP | `grlA A116E` → R | The single-variant strain had a ciprofloxacin MIC of 1 mg/L. The higher MIC was measured with other changes. | B038, [11557465](https://pubmed.ncbi.nlm.nih.gov/11557465/), [32769975](https://pubmed.ncbi.nlm.nih.gov/32769975/) |
| CIP | `grlA A116V` → R | The resistance evidence is for the ACH-0130 combination, which remains in the library. | B037, [21464250](https://pubmed.ncbi.nlm.nih.gov/21464250/) |
| CIP | `grlB D432H` → R | Clinical carriers have additional quinolone resistance mutations. The benchmark carrier is also called resistant by retained rules. | B041, [21996946](https://pubmed.ncbi.nlm.nih.gov/21996946/), [20407243](https://pubmed.ncbi.nlm.nih.gov/20407243/) |
| CIP | `grlB D443E` → R | The reported genotype includes GrlA E84K and GyrA S84L. The supported combination remains. | B042, [16769192](https://pubmed.ncbi.nlm.nih.gov/16769192/) |
| CIP | `grlB N470D` → R | The single-variant strain had a ciprofloxacin MIC of 1 mg/L. The isolate with MIC 4 mg/L also had a gyrA mutation. | B045, [11557465](https://pubmed.ncbi.nlm.nih.gov/11557465/) |
| CIP | `grlB R444S` → R | The reported genotype includes GrlA E84K and GyrA S84L. The supported combination remains. | B043, [16769192](https://pubmed.ncbi.nlm.nih.gov/16769192/) |
| CIP | `gyrA D73G` → R | AMRFinderPlus lists a quinolone association. No matching measured ciprofloxacin resistance was verified. | B047, [AMRFinderPlus mutation catalogue](https://ftp.ncbi.nlm.nih.gov/pathogen/Antimicrobial_resistance/AMRFinderPlus/database/2026-10-29.1/AMRProt-mutation.tsv) |
| CIP | `gyrA E88L` → R | Reported with other quinolone resistance mutations. Standalone ciprofloxacin resistance was not verified. | B054, [16769192](https://pubmed.ncbi.nlm.nih.gov/16769192/), [21464250](https://pubmed.ncbi.nlm.nih.gov/21464250/) |
| CIP | `gyrA E88R` → R | AMRFinderPlus lists a quinolone association. No matching measured ciprofloxacin resistance was verified. | B055, [AMRFinderPlus mutation catalogue](https://ftp.ncbi.nlm.nih.gov/pathogen/Antimicrobial_resistance/AMRFinderPlus/database/2026-10-29.1/AMRProt-mutation.tsv) |
| CIP | `gyrA G82C` → R | The reported ciprofloxacin-resistant background carries additional quinolone resistance mutations. | B048, [8723458](https://pubmed.ncbi.nlm.nih.gov/8723458/), [DX-619 study, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC1196248/) |
| CIP | `gyrB D437N` → R | The study established resistance to QPT-1. Ciprofloxacin MIC was 0.25 mg/L in the D437N derivative. | B057, [18519725](https://pubmed.ncbi.nlm.nih.gov/18519725/) |
| CIP | `gyrB E477D` → R | The report describes third-generation quinolones. A ciprofloxacin MIC supporting the standalone rule was not verified. | B058, [24656690](https://pubmed.ncbi.nlm.nih.gov/24656690/) |
| ERY | `ereA` → R | PCR reports leave the exact allele and co-carried resistance determinants unresolved. | B017, [10898143](https://pubmed.ncbi.nlm.nih.gov/10898143/), [31182020](https://pubmed.ncbi.nlm.nih.gov/31182020/) |
| ERY | `ereB` → R | PCR detected ereB in erythromycin-resistant isolates. Its exact allele and independent contribution were unresolved. | B018, [10898143](https://pubmed.ncbi.nlm.nih.gov/10898143/) |
| ERY | `mefA` → R | The erythromycin-resistant reports do not isolate the effect of the legacy allele. The mefA and mefE reference sequences are identical. | B014, [15383170](https://pubmed.ncbi.nlm.nih.gov/15383170/), [32122903](https://pubmed.ncbi.nlm.nih.gov/32122903/), [CM05 study](https://doi.org/10.1128/aac.01806-16) |
| ERY | `mefE` → R | The reference duplicates mefA. Species-specific evidence for mefE alone was not verified. | B015, [32122903](https://pubmed.ncbi.nlm.nih.gov/32122903/) |
| FUS | `fusA A655P` → R | Fusidic acid MIC 256 mg/L was reported for the four-variant FusA combination, which remains. | B093, [11309125](https://pubmed.ncbi.nlm.nih.gov/11309125/) |
| FUS | `fusA D463G` → R | Fusidic acid MIC 256 mg/L was reported for the four-variant FusA combination, which remains. | B083, [11309125](https://pubmed.ncbi.nlm.nih.gov/11309125/) |
| FUS | `fusA E444V` → R | Fusidic acid MIC 32 mg/L was reported for E444V plus L461F. The pair remains. | B073, [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) |
| FUS | `fusD` → R | FusD was characterised from S. saprophyticus. Expression in an S. aureus recipient established activity, but native occurrence in S. aureus was not verified. | B025, [17325218](https://pubmed.ncbi.nlm.nih.gov/17325218/) |
| LNZ | `rplC G139R` → R | Linezolid-resistant carriers also had 23S rRNA G2576U, with cfr in some isolates. | B100, [26666940](https://pubmed.ncbi.nlm.nih.gov/26666940/) |
| LNZ | `rplC M169L` → R | The literature supports G155R plus M169L. The benchmark carrier with M169L alone had no linezolid result. | B103, [19752277](https://pubmed.ncbi.nlm.nih.gov/19752277/), [35736238](https://pubmed.ncbi.nlm.nih.gov/35736238/) |
| MUP | `ileS-1 F563L` → R | The published mupirocin MIC of 128 mg/L was for F563L with V588F. | B105, [15504866](https://pubmed.ncbi.nlm.nih.gov/15504866/) |
| MUP | `ileS-1 H67Q` → R | The published mupirocin MIC of 128 mg/L was for H67Q with V588F. | B104, [15504866](https://pubmed.ncbi.nlm.nih.gov/15504866/) |
| MUP | `ileS-1 R816C` → R | The published mupirocin MIC of 64 mg/L was for R816C with V588F. | B109, [15504866](https://pubmed.ncbi.nlm.nih.gov/15504866/) |
| RIF | `rpoB A477G` → R | AMRFinderPlus lists a rifampicin association. No matching measured resistance for this substitution was verified. | B125, [AMRFinderPlus mutation catalogue](https://ftp.ncbi.nlm.nih.gov/pathogen/Antimicrobial_resistance/AMRFinderPlus/database/2026-10-29.1/AMRProt-mutation.tsv) |
