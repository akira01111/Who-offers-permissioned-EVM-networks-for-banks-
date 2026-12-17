# Núclea Chain and Rayls technology attribution — source reconciliation

**Review date:** 2026-12-17  
**Purpose:** Resolve whether Núclea Chain and Rayls are necessarily competing/contradictory descriptions, and assess the strength of public evidence for a production deployment.

## RAYLS-032 — Rayls x Núclea AMA recap
URL: https://www.rayls.com/blog/nuclea-rayls-ama-recap  
Published: 2025-12-11

The recap says Núclea has tokenised receivables on a Rayls Private Network in production since June 2024 and had tokenised close to R$1 billion by December 2025. It says the AMA included Leandro Pereira, Head of Digital Assets at Núclea, and Marcos Viriato, CEO/co-founder of Parfin, the main developer of Rayls. The piece says Núclea selected Rayls infrastructure, built a middleware layer called a "translate orchestrator" to connect legacy systems, and began with receivables.

The interview is presented as a Rayls-hosted AMA with a named Núclea executive speaking. This is stronger than an unsupported vendor slogan, but it remains a provider-hosted account rather than an independently audited deployment report. The R$1bn figure is an attributed project/company statement, not independently reconciled against public on-chain data in this research.

## RAYLS-033 — What is Rayls?
URL: https://www.rayls.com/what-is-rayls  
Crawled/published as a current Rayls explainer; accessed 2026-12-17.

The current page says Núclea is in production on Rayls since June 2024 and tokenises around 40,000 corporate receivables per month. This is a current provider claim. It should not be added to the R$1bn cumulative figure or interpreted as public on-chain activity without a dated methodology and independently inspectable data.

## RAYLS-034 — Brazil Tokenization Report 2025: The Convergence Moment
URL: https://substack-post-media.s3.us-east-1.amazonaws.com/post-files/176781646/3fbdf971-6fc0-4a83-85c6-51dabe2a880a.pdf  
Relevant section: Núclea Chain case study, PDF anchor around page 55.

The report is produced by Nexa / Fintrender and describes itself as an ecosystem report with contributions from more than 110 companies and detailed use cases. In its Núclea Chain case study it says:
- Núclea launched Núclea Chain in June 2024.
- Rayls' zero-knowledge technology powers Núclea Chain.
- The platform uses EVM-compatible segregated ledgers and permissioned DLT networks.
- It describes receivables as the starting asset and says tokenisation since June 2024 demonstrates institutional use.

This is an industry report, not a regulator audit or customer annual report. Its explicit attribution is useful for distinguishing the Núclea-branded platform from the underlying Rayls technology, but its use-case metrics and architecture claims still require customer-side or technical corroboration.

The PDF text was parsed by the web document reader. The screenshot endpoint for the relevant PDF page returned an internal error; no page image is archived in this run.

## RAYLS-035 — Núclea Sustainability Report 2024
URL: https://www2.nuclea.com.br/Compliance/Relat%C3%B3rio%20de%20Sustentabilidade%202024%20-%20N%C3%BAclea.pdf  
Relevant report section: Timeline, report page 11 (PDF page index approximately 10); period covered: 1 Jan–31 Dec 2024.

Núclea's own report lists among its 2024 milestones: "Início da tokenização de duplicatas na Núclea Chain em conjunto com a AmFi" — the start of invoice/receivables tokenisation on Núclea Chain together with AmFi.

This customer-authored disclosure independently supports that Núclea Chain tokenisation started in 2024 and that AmFi participated. It does not name Rayls or Parfin as the underlying technology provider. The PDF reader exposed parsed text at lines 217–225; the screenshot attempt for the referenced PDF page returned an internal error, so no screenshot is archived.

## RAYLS-030 — Núclea investor-relations partnership statement (previously registered)
URL: https://ri.nuclea.com.br/noticias/nuclea-ex-cip-fecha-parceria-com-parfin-e-mobiup-para-criar-infraestrutura-blockchain/

Núclea's investor-relations statement says it partnered with Parfin and Mobiup to build its own EVM-compatible blockchain infrastructure. The article describes the teams as being in technical alignment at the time. It corroborates the early Parfin/Mobiup relationship and EVM orientation, but does not by itself establish June 2024 production operation.

## Reconciliation and evidence weight

The names refer to potentially different layers, not necessarily contradictory networks:
- **Núclea Chain** is the customer-branded financial-market/tokenisation platform.
- **Rayls** is described by the 2025 Brazil Tokenization Report and Rayls-hosted Núclea AMA as the underlying EVM/permissioned-network technology.
- **AmFi** is named in Núclea's own 2024 report as a partner in the receivables-tokenisation initiative.

The strongest customer-authored evidence is Núclea's own 2024 report that it started tokenising receivables on Núclea Chain with AmFi. The Rayls-specific technology attribution is supported by a 2025 industry report and a provider-hosted AMA with Núclea's Head of Digital Assets. This is credible triangulation for the relationship and production claim, but not the same as a live RPC/contract verification or an independently audited production report.

Do not describe Núclea Chain as unrelated to Rayls based solely on its customer brand name. Equally, do not claim the R$1bn or 40,000/month figures are independently verified on-chain metrics. No explorer, RPC, contract addresses, issuance registry or settlement records for the Núclea deployment were inspected.
