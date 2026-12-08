# Inclusion rules for species AMR libraries

Updated: 2026-11-18  
Initial scope: importing elements and mechanisms from AMRFinderPlus and NCBI
RefSeq into a species library.

## Mandatory requirements

Every gene, SNP and combinatorial mechanism must satisfy **both** requirements:

1. **It has been found in the target species.**
2. **Its proposed AMR interpretation has supporting evidence from the
   literature or from measured phenotype data showing resistance to the
   corresponding antimicrobial in the target species.** Either evidence route
   is sufficient; both are not required. For the *S. aureus* library, literature
   support must demonstrate resistance to that antimicrobial in *S. aureus*.

Occurrence and resistance support are separate requirements. The same source
may establish both, or they may be supported by separate sources. Presence in
an upstream database does not, by itself, satisfy both requirements.

## Library scope

Do not import S entries or rules assigning a category solely from wild-type
gene presence. Species-wide wild-type resistance is outside this mechanism
library's scope. In particular, a wild-type I category under a breakpoint
standard is not itself evidence for an acquired resistance mechanism.

## Evidence of occurrence in the species

| Candidate | Required occurrence evidence |
|---|---|
| Gene | The gene has been identified in an isolate of the target species. If the interpretation is allele-specific, establish occurrence of that allele. |
| SNP | The exact substitution has been identified in the target species; occurrence of the gene alone is insufficient. Record the reference and numbering used. |
| Combinatorial mechanism | The complete proposed combination has been found together in the target species. Finding its components separately in different isolates does not establish occurrence of the combination. |

Record a traceable publication, isolate/sequence accession or dataset record
supporting occurrence and species identity. A gene-family name, a BLAST
similarity hit or an upstream organism setting alone is insufficient to
establish the identity and occurrence of the proposed element or mechanism.

## Supporting AMR evidence

Evidence must support the **specific proposed interpretation**: the element or
complete combination, the antimicrobial, the target species and resistance.
Occurrence alone, biochemical activity, or an MIC increase that does not
demonstrate resistance is insufficient for a resistance rule.

- **Literature evidence:** link the relevant publication and identify the
  finding that supports the interpretation. A paper reporting occurrence alone
  does not establish resistance. The publication must show resistance to the
  corresponding antimicrobial in the target species. Results from another
  species may provide background, but cannot supply this resistance evidence,
  even if the element has separately been found in the target species. Record
  the experimental species/background and the measured resistance phenotype.
- **Phenotype evidence:** identify the isolates and measured susceptibility
  data demonstrating resistance in the target species, linked to their
  genotypes. Record the antimicrobial, assay, measurements and interpretive
  standard where available.
  Predictions from another AMR tool are not measured phenotype evidence.

For combinatorial mechanisms, evidence must support the combination and its
effect. Evidence for individual components does not automatically support an
arbitrary combination, and evidence for a combination does not establish that
each component independently confers resistance. Elements supported only as
components may be included for that purpose without standalone resistance
rules. Preserve required partners and relevant genetic-background conditions.

An effect on one antimicrobial must not automatically be extended to other
members of its class or to a combination drug. Assess each antimicrobial
separately, including individual components and their combination (for example,
TMP versus SXT).

Where the reviewed evidence does not demonstrate resistance to the corresponding
antimicrobial in *S. aureus*, use the annotation
**"Resistance in S. aureus not demonstrated"**. Identify the affected
antimicrobial(s) if a candidate has different evidence for different drugs.
This records an evidence gap, not proof of susceptibility. Keep any evidence
for a complete combination distinct from an unsupported standalone rule.

## Import record and disposition

For each accepted import, record in the species change/evidence logs:

- Upstream database release/commit and record/accession identifiers.
- Gene/allele identity or exact variant reference and coordinates; all members
  for a combinatorial mechanism.
- Target-species occurrence evidence.
- Literature links and/or phenotype dataset/record links supporting the effect.
- Proposed antimicrobial interpretation, limitations and relevant dependencies.
- Whether phenotype validation was performed locally, reported upstream, or
  has not been performed.

Candidates missing either mandatory requirement remain in the review/deferred
list, with the missing evidence stated, rather than being imported as supported
library entries. Literature-supported entries need not have been tested in a
local phenotype evaluation, but their validation status must remain explicit.
