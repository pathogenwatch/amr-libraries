# *S. aureus* AMR library evidence

Updated: 2026-12-01
Applies to: final reviewed `1280.toml` (131 mechanisms; 49 reference targets).

Validation support names test sets with relevant measured phenotypes. Main
cohorts comprise CABBAGE, its Cambridge subset and Saudi Arabia; literature
controls are the added VRSA, LGA251, R38, DAP and LNZ records. These are
carrier associations, not proof of standalone causality. Empty cells mean
no qualifying support was identified. No future proposals are included.
R means resistant; CLI induction modifiers remain as encoded in the library.
Full counts and co-mechanisms are in the [benchmark evidence](1280-benchmark-rule-evidence.md);
sources and methods are in the [evaluation log](1280-evaluation-log.md).

Source candidates not imported are listed in the [exclusion log](1280-excluded-log.md).

## Supported rules retained in the library

| Profile | Phenotype rule in `1280.toml` | Validation support | Literature support | Interpretation |
|---|---|---|---|---|
| AMI + KAN | `aphA-3` → R | AMI: Main cohorts | [24972115](https://pubmed.ncbi.nlm.nih.gov/24972115/); [23354696](https://pubmed.ncbi.nlm.nih.gov/23354696/) | native association and S. aureus expression evidence. AMI: 28 R/0 I/3 S. |
| AMI + TOB + KAN | `aadD` → R | AMI: Main cohorts; TOB: Main cohorts | [24972115](https://pubmed.ncbi.nlm.nih.gov/24972115/) | native drug-specific resistance association. AMI: 45 R/0 I/3 S; TOB: 89 R/1 I/14 S. |
| CIP | `grlA E84K + gyrA S84L` → R | CIP: Main cohorts | [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/) | CIP only; variable MFX data do not support a universal MFX call. |
| CIP | `grlA S80F + gyrA E88K` → R | CIP: Main cohorts | [9593159](https://pubmed.ncbi.nlm.nih.gov/9593159/) | Complete CIP-associated pair; gyrA E88K is not retained as a standalone rule. |
| CIP | `grlA S80F + gyrA S84A` → R | CIP: Main cohorts | [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/) | Complete tested CIP-resistant pair; the S84A singleton is removed. |
| CIP | `grlA S80F` → R | CIP: Main cohorts | [12121924](https://pubmed.ncbi.nlm.nih.gov/12121924/) | laboratory-selected S. aureus single-target mutants. CIP: 1300 R/2 I/7 S. |
| CIP | `grlA S80Y` → R | CIP: Main cohorts | [12121924](https://pubmed.ncbi.nlm.nih.gov/12121924/) | laboratory-selected S. aureus single-target mutants. CIP: 178 R/0 I/3 S. |
| CIP | `grlB D432N` → R | CIP: Main cohorts |  | Only one resistant carrier lacks another active CIP mechanism. |
| CIP + MFX | `grlA S80F + A116V + gyrA S84L + E88V` → R |  | [21464250](https://pubmed.ncbi.nlm.nih.gov/21464250/) | full four-change genotype; no independent A116V claim. |
| CIP + MFX | `grlA S80Y + E84G + gyrA S84L` → R | CIP: Main cohorts; MFX: Main cohorts | [21464250](https://pubmed.ncbi.nlm.nih.gov/21464250/); [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/) | complete clinical/selected genotype; overlaps prior candidate proposal R023. |
| CIP + MFX | `grlA S80F + E84K + gyrA S84L + S85P` → R |  | [21464250](https://pubmed.ncbi.nlm.nih.gov/21464250/) | full clinical genotype; no independent S85P claim. |
| CIP + MFX | `grlA S80F + gyrA S84L` → R | CIP: Main cohorts; MFX: Main cohorts | [11557465](https://pubmed.ncbi.nlm.nih.gov/11557465/); [12654680](https://pubmed.ncbi.nlm.nih.gov/12654680/); [21464250](https://pubmed.ncbi.nlm.nih.gov/21464250/) | drug-specific double-target evidence; background-dependent MICs. CIP: 1242 R/0 I/6 S; MFX: 452 R/34 I/20 S. |
| CIP + MFX | `grlA S80Y + gyrA S84L` → R | CIP: Main cohorts; MFX: Main cohorts | [11181385](https://pubmed.ncbi.nlm.nih.gov/11181385/); [19029326](https://pubmed.ncbi.nlm.nih.gov/19029326/) | observed pair; no arbitrary cross-product of QRDR variants. CIP: 171 R/0 I/1 S; MFX: 30 R/10 I/2 S. |
| CLI | `ermA + ermA_SDS` → R | CLI: Main cohorts |  | Expert-reviewed regulatory rule retained; induction context matters. CLI: 488 R/0 I/36 S. |
| DAP | `mprF T345A` → R | DAP: Literature controls | [30563904](https://pubmed.ncbi.nlm.nih.gov/30563904/); [16723576](https://pubmed.ncbi.nlm.nih.gov/16723576/); [Weber et al., Figure 3](https://doi.org/10.3389/fmicb.2021.639660) | Functional support plus three DAP-R carriers; other genomic changes remain possible confounders. |
| ERY | `erm33` → R |  | [25824234](https://pubmed.ncbi.nlm.nih.gov/25824234/); [12384375](https://pubmed.ncbi.nlm.nih.gov/12384375/) | native ST63 ERY-resistant isolate plus expression evidence; susceptible carrier also reported |
| ERY | `ermA` → R | ERY: Main cohorts | [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/); [3004956](https://pubmed.ncbi.nlm.nih.gov/3004956/) | active ermA supported; regulatory defects matter. ERY: 580 R/1 I/15 S. |
| ERY | `ermB` → R | ERY: Main cohorts | [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/) | active ermB mechanism supported. ERY: 7 R/0 I/1 S. |
| ERY | `ermT` → R | ERY: Main cohorts | [20008780](https://pubmed.ncbi.nlm.nih.gov/20008780/) | native plasmid transfer supports ERY resistance. |
| ERY | `msrA` → R | ERY: Main cohorts | [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/); [9809423](https://pubmed.ncbi.nlm.nih.gov/9809423/) | Partial reference target; no disruption established in the inspected susceptible-carrier spans. ERY: 230 R/5 I/13 S. |
| ERY + CLI | `ermC` → ERY R; CLI R with `ermC_LP` induction modifier | CLI: Main cohorts; ERY: Main cohorts | [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/); [24972115](https://pubmed.ncbi.nlm.nih.gov/24972115/) | Expert-reviewed CLI induction modifier retained. ERY-S coding-span checks found no disruption override. CLI: 401 R/0 I/132 S; ERY: 820 R/0 I/56 S. |
| FUS | `fusA A376V + L461F + D463G + A655P` → R |  | [11309125](https://pubmed.ncbi.nlm.nih.gov/11309125/) | Complete observed resistant allele; does not establish each component independently. |
| FUS | `fusA A655E` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA D434N` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA E444K` → R | FUS: Main cohorts | [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | Native resistant-genotype association. |
| FUS | `fusA E444V + L461F` → R |  | [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | Complete native resistant pair; no independent E444V claim. |
| FUS | `fusA F652S + Y654N` → R |  | [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | Complete resistant double mutant; the two standalone rules are removed. |
| FUS | `fusA F88L` → R |  | [11309125](https://pubmed.ncbi.nlm.nih.gov/11309125/) | laboratory-selected single mutant; MIC96 mg/L. |
| FUS | `fusA G451V` → R |  | [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | Native resistant-genotype association. |
| FUS | `fusA G452C` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | laboratory-selected S. aureus resistance mutants. |
| FUS | `fusA G452S` → R | FUS: Main cohorts | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | laboratory-selected S. aureus resistance mutants. |
| FUS | `fusA G556S` → R |  | [21569422](https://pubmed.ncbi.nlm.nih.gov/21569422/) | two native isolates, FUS MIC 16, fusB/fusC absent |
| FUS | `fusA G617D` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA G664S` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA H438N` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA H457Q` → R | FUS: Main cohorts | [21149625](https://pubmed.ncbi.nlm.nih.gov/21149625/); [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | native FUS-resistant genotypes; MIC2–16 mg/L. |
| FUS | `fusA H457Y` → R | FUS: Main cohorts | [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | S. aureus expression supports causality. |
| FUS | `fusA L456F` → R | FUS: Main cohorts | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | laboratory-selected S. aureus resistance mutants. |
| FUS | `fusA L461K` → R | FUS: Main cohorts | [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | S. aureus expression supports causality. FUS: 81 R/0 I/2 S. |
| FUS | `fusA L461S` → R | FUS: Main cohorts | [21149625](https://pubmed.ncbi.nlm.nih.gov/21149625/); [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | native FUS-resistant genotypes; MIC2–16 mg/L. FUS: 16 R/0 I/1 S. |
| FUS | `fusA P114H` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA P404L` → R | FUS: Main cohorts | [21149625](https://pubmed.ncbi.nlm.nih.gov/21149625/); [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | native FUS-resistant genotypes; MIC2–16 mg/L. |
| FUS | `fusA P404Q` → R | FUS: Main cohorts | [21149625](https://pubmed.ncbi.nlm.nih.gov/21149625/); [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | native FUS-resistant genotypes; MIC2–16 mg/L. |
| FUS | `fusA P406L` → R | FUS: Main cohorts | [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | S. aureus expression supports causality. |
| FUS | `fusA P478S` → R | FUS: Main cohorts | [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | Native resistant-genotype association. |
| FUS | `fusA Q115L` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA R464C` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | laboratory-selected S. aureus resistance mutants. |
| FUS | `fusA R464H` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | laboratory-selected S. aureus resistance mutants. |
| FUS | `fusA R464S` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | laboratory-selected S. aureus resistance mutants. |
| FUS | `fusA R659C` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA R659L` → R | FUS: Main cohorts |  | Phenotype association; no direct literature support. |
| FUS | `fusA R659S` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA T385N` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/) | laboratory-selected resistance/SCV association. |
| FUS | `fusA T436I` → R |  | [17923494](https://pubmed.ncbi.nlm.nih.gov/17923494/); [12519196](https://pubmed.ncbi.nlm.nih.gov/12519196/) | laboratory-selected S. aureus resistance mutants. |
| FUS | `fusA T656K` → R | FUS: Main cohorts | [21149625](https://pubmed.ncbi.nlm.nih.gov/21149625/); [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | native FUS-resistant genotypes; MIC2–16 mg/L. |
| FUS | `fusA V90I` → R | FUS: Main cohorts | [11309125](https://pubmed.ncbi.nlm.nih.gov/11309125/) | native association; low-level/background variation. FUS: 21 R/0 I/4 S. |
| FUS | `fusB` → R | FUS: Main cohorts | [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | native gene-specific FUS resistance association. FUS: 80 R/0 I/3 S. |
| FUS | `fusC` → R | FUS: Main cohorts | [20855746](https://pubmed.ncbi.nlm.nih.gov/20855746/) | native gene-specific FUS resistance association. FUS: 480 R/0 I/18 S. |
| LNZ | `cfr` → R | LNZ: Main cohorts | [27073268](https://pubmed.ncbi.nlm.nih.gov/27073268/) | Retain with susceptible-carrier and expression-context caveat. LNZ: 3 R/0 I/1 S. |
| LNZ | `rplC G155R` → R | LNZ: Literature controls | [2025 selection study, Table 1](https://doi.org/10.1093/jacamr/dlaf108) | Three selected mutants, LNZ MIC8 mg/L; same parental background. |
| LNZ | `rplC G155R + M169L` → R |  | [19752277](https://pubmed.ncbi.nlm.nih.gov/19752277/) | Complete published resistant genotype; M169L alone is not established. |
| MET | `mecC` → R | FOX: Main cohorts | [21641281](https://pubmed.ncbi.nlm.nih.gov/21641281/); [26392513](https://pubmed.ncbi.nlm.nih.gov/26392513/) | native MRSA and functional evidence. |
| MET + PEN | `mecA` → R | MET: Main cohorts; PEN: Main cohorts; FOX: Main cohorts; OXA: Main cohorts; FOX_SCREEN: Main cohorts | [32706832](https://pubmed.ncbi.nlm.nih.gov/32706832/); [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/) | established mecA marker; expression affects phenotype. MET: 1444 R/0 I/4 S; PEN: 1284 R/1 I/6 S; FOX: 1071 R/0 I/96 S; OXA: 1065 R/1 I/59 S; FOX_SCREEN: 496 R/0 I/8 S. |
| MUP | `ileS-1 V588F` → R | MUP: Main cohorts | [15504866](https://pubmed.ncbi.nlm.nih.gov/15504866/) | Retain R by curator decision despite mixed R/I/S and low-/high-level endpoint differences. MUP: 23 R/10 I/12 S. |
| MUP | `ileS-2` → R | MUP: Main cohorts | [22252810](https://pubmed.ncbi.nlm.nih.gov/22252810/) | Partial target. Six S carriers share a frameshifted allele also seen in one R carrier; no suppression rule added. MUP: 62 R/0 I/10 S. |
| MUP | `mupB` → R |  | [22252810](https://pubmed.ncbi.nlm.nih.gov/22252810/) | native and cloning support; target is partial. |
| PEN | `blaZ` → R | PEN: Main cohorts | [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/) | active blaZ mechanism supported; intact alleles matter. PEN: 2678 R/1 I/34 S. |
| PEN | `blaZ_LGA251` → R | PEN: Literature controls | [26392513](https://pubmed.ncbi.nlm.nih.gov/26392513/); [LGA251 genome and phenotype](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829197/) | Deletion/complementation supports PEN resistance independently of mecC. |
| RIF | `rpoB A477D` → R | RIF: Main cohorts | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. |
| RIF | `rpoB A477V` → R |  | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. |
| RIF | `rpoB D471Y` → R | RIF: Main cohorts | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. RIF: 1 R/0 I/1 S. |
| RIF | `rpoB D550G` → R |  | [9756760](https://pubmed.ncbi.nlm.nih.gov/9756760/) | native BM4627 RIF MIC 128 |
| RIF | `rpoB H481D` → R | RIF: Main cohorts | [16377701](https://pubmed.ncbi.nlm.nih.gov/16377701/) | single-mutant resistance; MIC1024 mg/L. |
| RIF | `rpoB H481N` → R | RIF: Main cohorts | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. RIF: 19 R/1 I/5 S. |
| RIF | `rpoB H481N + A477T` → R |  | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | observed high-level genotype; H481N already predicts binary R. |
| RIF | `rpoB H481Y` → R | RIF: Main cohorts | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. RIF: 16 R/0 I/1 S. |
| RIF | `rpoB I527F` → R |  | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. |
| RIF | `rpoB N474K` → R | RIF: Main cohorts | [12384339, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC128759/); [CBR-2092 study, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2443886/) | Retain R: mutant MIC8 mg/L; other study MIC2 mg/L and one benchmark I carrier. RIF: 0 R/1 I/0 S. |
| RIF | `rpoB Q468K` → R | RIF: Main cohorts | [10543773](https://pubmed.ncbi.nlm.nih.gov/10543773/) | single high-level mutant; MIC512 mg/L. |
| RIF | `rpoB Q468L` → R | RIF: Main cohorts | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. |
| RIF | `rpoB Q468R` → R |  | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. |
| RIF | `rpoB R484H` → R | RIF: Main cohorts | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. |
| RIF | `rpoB S464P` → R | RIF: Main cohorts | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. RIF: 6 R/0 I/1 S. |
| RIF | `rpoB S486L` → R | RIF: Main cohorts | [12384339](https://pubmed.ncbi.nlm.nih.gov/12384339/) | S. aureus single-mutant resistance evidence. |
| TCY | `tetK` → R | TCY: Main cohorts | [10837427](https://pubmed.ncbi.nlm.nih.gov/10837427/) | native TCY-resistant single-gene groups. TCY: 370 R/1 I/26 S. |
| TCY | `tetL` → R | TCY: Main cohorts | [20008780](https://pubmed.ncbi.nlm.nih.gov/20008780/) | native occurrence and plasmid-transfer TCY phenotype. TCY: 9 R/0 I/1 S. |
| TCY | `tetM` → R | TCY: Main cohorts | [10837427](https://pubmed.ncbi.nlm.nih.gov/10837427/) | native TCY-resistant single-gene groups. TCY: 230 R/0 I/6 S. |
| TCY | `tetO` → R |  | [35633704](https://pubmed.ncbi.nlm.nih.gov/35633704/) | native resistant PCR-positive isolate; allele identity and |
| TEC | `vanR-A + vanS-A + vanH-A + vanA + vanX-A + vanZ` → R | TEC: Literature controls | [15504853](https://pubmed.ncbi.nlm.nih.gov/15504853/); [32318043](https://pubmed.ncbi.nlm.nih.gov/32318043/); [VRS1 donor MICs](https://www.beiresources.org/ProductInformationSheet/tabid/784/Default.aspx?doc=47815.pdf) | VRS1 TEC MIC32 mg/L supports this context; vanZ necessity is not established. |
| TEC | `vanZ` → R | TEC: Literature controls |  | Retained by curator decision. VRS1 is co-carriage evidence; standalone sufficiency is not established. |
| TMP | `dfrA` → R | TMP: Main cohorts | [19546364](https://pubmed.ncbi.nlm.nih.gov/19546364/); [20547176](https://pubmed.ncbi.nlm.nih.gov/20547176/) | S1-DHFR supported; upstream dfrC alias reconciled. |
| TMP | `dfrB F99I` → R |  | [22491688](https://pubmed.ncbi.nlm.nih.gov/22491688/) | TMP MIC5 mg/L; numbering/standard qualified. |
| TMP | `dfrB F99S` → R |  | [19383727](https://pubmed.ncbi.nlm.nih.gov/19383727/); [36935372](https://pubmed.ncbi.nlm.nih.gov/36935372/) | S. aureus functional and native genotype evidence. |
| TMP | `dfrB F99Y` → R | TMP: Main cohorts, Literature controls | [19383727](https://pubmed.ncbi.nlm.nih.gov/19383727/); [36935372](https://pubmed.ncbi.nlm.nih.gov/36935372/) | S. aureus functional and native genotype evidence. |
| TMP | `dfrB H150R` → R | TMP: Main cohorts | [19383727](https://pubmed.ncbi.nlm.nih.gov/19383727/); [36935372](https://pubmed.ncbi.nlm.nih.gov/36935372/) | S. aureus functional and native genotype evidence. |
| TMP | `dfrB L21V + N60I + F99Y` → R | TMP: Literature controls | [36935372, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10154128/) | R38 TMP MIC256 mg/L supports the full allele; standalone L21V removed. |
| TMP | `dfrB L41F` → R | TMP: Main cohorts | [19383727](https://pubmed.ncbi.nlm.nih.gov/19383727/); [36935372](https://pubmed.ncbi.nlm.nih.gov/36935372/) | S. aureus functional and native genotype evidence. |
| TMP | `dfrG` → R | TMP: Main cohorts | [19546364](https://pubmed.ncbi.nlm.nih.gov/19546364/) | native dfrG-specific TMP resistance association. |
| TMP | `dfrK` → R | TMP: Main cohorts | [20008780](https://pubmed.ncbi.nlm.nih.gov/20008780/) | native plasmid transfer supports TMP resistance. |
| TOB + GEN + KAN | `aacA-aphD` → R | GEN: Main cohorts; TOB: Main cohorts | [24972115](https://pubmed.ncbi.nlm.nih.gov/24972115/); [24501024](https://pubmed.ncbi.nlm.nih.gov/24501024/) | native resistance association for all three drugs. GEN: 495 R/0 I/43 S; TOB: 114 R/1 I/33 S. |
| VAN | `vanR-A + vanS-A + vanH-A + vanA + vanX-A` → R | VAN: Literature controls | [24454941](https://pubmed.ncbi.nlm.nih.gov/24454941/); [15504853](https://pubmed.ncbi.nlm.nih.gov/15504853/); [14645850](https://pubmed.ncbi.nlm.nih.gov/14645850/); [VRSA genome collection](https://pmc.ncbi.nlm.nih.gov/articles/PMC3372964/) | Complete minimum core supported by 12 VRSA carriers; gene presence does not prove physical linkage or expression. |

## Retained rules without demonstrated resistance support

| Profile | Phenotype rule in `1280.toml` | Validation support | Literature support | Interpretation |
|---|---|---|---|---|
| CIP | `grlA A116E` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `grlA A116V` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `grlB D432H` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `grlB D443E` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `grlB N470D` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `grlB R444S` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `gyrA D73G` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `gyrA E88L` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `gyrA E88R` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `gyrA G82C` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `gyrB D437N` → R |  |  | Resistance in S. aureus not demonstrated |
| CIP | `gyrB E477D` → R |  |  | Resistance in S. aureus not demonstrated |
| DAP + TEC + VAN | `rpoB A621E` → R |  |  | Resistance in S. aureus not demonstrated |
| ERY | `ereA` → R |  |  | Resistance in S. aureus not demonstrated |
| ERY | `ereB` → R |  |  | Resistance in S. aureus not demonstrated |
| ERY | `mefA` → R |  |  | Resistance in S. aureus not demonstrated |
| ERY | `mefE` → R |  |  | Resistance in S. aureus not demonstrated |
| FUS | `fusA A655P` → R |  |  | Resistance in S. aureus not demonstrated |
| FUS | `fusA D463G` → R |  |  | Resistance in S. aureus not demonstrated |
| FUS | `fusA E444V` → R |  |  | Resistance in S. aureus not demonstrated |
| FUS | `fusA V90A` → R |  |  | Resistance in S. aureus not demonstrated |
| FUS | `fusD` → R |  |  | Resistance in S. aureus not demonstrated |
| LNZ | `rplC G139R` → R |  |  | Resistance in S. aureus not demonstrated |
| LNZ | `rplC M169L` → R |  |  | Resistance in S. aureus not demonstrated |
| MUP | `ileS-1 F563L` → R |  |  | Resistance in S. aureus not demonstrated |
| MUP | `ileS-1 G593V` → R |  |  | Resistance in S. aureus not demonstrated |
| MUP | `ileS-1 H67Q` → R |  |  | Resistance in S. aureus not demonstrated |
| MUP | `ileS-1 R816C` → R |  |  | Resistance in S. aureus not demonstrated |
| RIF | `rpoB A477G` → R |  |  | Resistance in S. aureus not demonstrated |
| RIF | `rpoB S463P` → R |  |  | Resistance in S. aureus not demonstrated |

The second table records retained review decisions transparently; lack of evidence is not a new removal decision. No S or wild-type category rules are included. Detailed prior proposals remain in the [working history](1280-candidates/evidence-review/working-history-20261201/1280-evidence.md).
