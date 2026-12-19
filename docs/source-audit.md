# Source Audit Log

This document records the verification review of the initial 10 submitted URLs and documents the rationale for every **kept**, **consolidated**, **excluded**, and **added** source in this repository.

---

## 1. Audit of Initial 10 Submitted Links

All 10 original URLs contained tracking parameters (e.g., `utm_source=chatgpt.com`, plus McKinsey campaign parameters `cid`, `hdpid`, `hlkid`, `stcr`). All tracking parameters were stripped.

| # | Domain / Article | HTTP / Index Check | Financial Disclosure | Decision | Rationale |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `adnoc.ae` — $920M contract to extend AI-powered well digitalization (Nov 5, 2024) | HTTP 403 (bot filter); verified via search index & secondary press | **Yes:** up to $920M (AED 3.38B), >2,000 wells | **Keep** | Tier-1 primary operator disclosure showing physical EPC cost scale of well digitalization. |
| 2 | `timesofindia.indiatimes.com` — Oil India deploys IIoT on production wells | HTTP 200 | **Yes:** ~$2.5M, 77 wells, 482 devices | **Keep + Corroborate** | Concrete small-scale monitoring benchmark (~$32.5K/well derived); corroborated with Business Standard (June 9, 2026) since it is a secondary news report. |
| 3 | `rystadenergy.com/insights/ai-in-upstream-oil-and-gas` | HTTP 200 | Industry value forecast (~$500B, 2026–2030) | **Consolidate** | Covers the same Rystad upstream digital/AI research program as item #9. Consolidated into the whitepaper entry to avoid double-counting. |
| 4 | `slb.com` — Petrobras 5-year Delfi digital transformation (July 6, 2023) | HTTP 200 | **No** (amount undisclosed) | **Keep (with caveat)** | Primary vendor press release confirming a 5-year enterprise cloud/AI commitment described as one of Petrobras' largest cloud investments; financial omission is explicitly noted. |
| 5 | `halliburton.com` — Libra Consortium digital twin (Dec 11, 2023) | HTTP 200 | **No** (amount undisclosed) | **Exclude from core dataset** | Older (Dec 2023) vendor collaboration announcement with zero disclosed cost, capex, or audited financial outcome. Replaced with concrete financial contracts (Elea/Petrobras R$2.3B, AIQ/ADNOC $340M). |
| 6 | `bp.com` — Gulf of America digital twin featured story | HTTP 200 | **No** (amount undisclosed) | **Exclude** | Corporate promotional "featured story" containing qualitative descriptions (laser scanning, FAA antennas) with no contract cost, capex, or ROI dollar figure. Does not meet research evidence standards. |
| 7 | `equinor.com` — AI saved Equinor USD 130 million (Jan 7, 2026) | HTTP 200 | **Yes (value):** $130M in 2025; >$330M since 2020 | **Keep** | Primary operator disclosure essential for **unbiased framing**; also documents the underlying 24,000-sensor infrastructure footprint and multi-year realization period. |
| 8 | `spglobal.com` — Oil companies race for AI edge in upstream projects (July 10, 2025) | HTTP 403 (bot filter); verified via search index | **Yes (value):** Aramco $4B reported savings (~500 use cases) | **Keep** | Independent tier-1 energy journalism providing balanced operator benchmarks from the OPEC International Seminar. |
| 9 | `rystadenergy.com/insights/digital-and-ai-in-upstream-whitepaper` | HTTP 200 | Industry value forecast (~$500B, 2026–2030) | **Keep** | Primary analyst landing page for Rystad's upstream digital/AI whitepaper; kept as a balanced industry-level reference. |
| 10 | `mckinsey.com` — AI's $230B pay zone (Aug 2026) | Timeout on automated HEAD; verified via search index & OGJ | **Yes (cost + net value):** >$30B/yr implementation costs; $65B–$230B net value | **Keep + Corroborate** | Highest-value analytical anchor in the repo because it explicitly separates **implementation costs (>$30B/year)** from gross/net upside. Corroborated with Oil & Gas Journal (HTTP 200). |

---

## 2. Newly Added Replacement & Supplemental Sources

Selected specifically to replace excluded non-financial PR pieces and broaden evidence across **AI software contracts, HPC/data-center capex, macro compute spending, and legacy data barriers**.

| Source | Date | Verification Status | Why Added |
| :--- | :--- | :--- | :--- |
| AIQ / ADNOC — $340M ENERGYai contract (`aiq.ae`) | 2025-03-10 | HTTP 200 (+ Offshore Technology & Drilling Contractor HTTP 200) | Documents the large standalone cost of enterprise agentic AI deployment across >28 fields. |
| SLB / AIQ — ENERGYai & Lumi collaboration (`slb.com`) | 2025-08-07 | HTTP 200 | Shows multi-vendor stack complexity (SLB Lumi, Microsoft, G42, AIQ) required to scale subsurface AI. |
| Elea Data Centers / Petrobras — R$2.3B 30 MVA data center (`eleadatacenters.com`) | 2025-09-30 | HTTP 200 (+ Data Centre Magazine search-verified) | Concrete 17-year HPC/AI compute infrastructure commitment (~$418M–$500M equivalent depending on FX date). *(Note: An earlier BNamericas slug mentioned a US$180M bid figure; Elea's official press release and trade coverage cite the full R$2.3B 17-year contract value.)* |
| Saudi Aramco / HUMAIN — SAR 9.9B (~$2.6B) 49% stake (`arabnews.com`, `humain.com`) | 2026-11-01 | Arab News HTTP 200; HUMAIN HTTP 403 (search-verified) | Illustrates sovereign-scale AI/compute capital intensity (clearly flagged as corporate equity investment, not single-field EPC). |
| Oil & Gas Journal — McKinsey $230B / >$30B cost analysis (`ogj.com`) | 2026-08 | HTTP 200 | Independent, accessible trade-press corroboration of McKinsey's cost and net-value figures. |
| Business Standard — Kellton / Oil India deployment (`business-standard.com`) | 2026-06-09 | HTTP 200 | Corroborates the Oil India IIoT deployment scope, AWS/Emerson stack, and publication timing. |
| IEA — *Key Questions on Energy and AI* Executive Summary (`iea.org`) | 2026-04 | HTTP 200 | Authoritative intergovernmental benchmark on AI data-center capex (>$400B in 2025 for 5 hyperscalers) and electricity demand growth. |
| EY — *AI and energy: the two-way dependency* PDF (`ey.com`) | 2026-05 | HTTP 200 | Documents unstructured legacy data (>90%), integration hurdles, and grid/energy constraints. |
| ADNOC — $500M AI value in 2023 (`adnoc.ae`, `jpt.spe.org`) | 2024-03 | JPT/SPE HTTP 200; ADNOC HTTP 403 (search-verified) | Balanced operator value benchmark alongside ADNOC's subsequent $920M and $340M spending commitments. |
| Grand View Research & Fortune Business Insights — Digital Oilfield Market | 2025–2026 | HTTP 403 (search-verified) | Order-of-magnitude commercial market sizing (~$30.2B–$33.9B annual market); flagged as lower-tier commercial estimates. |

---

## 3. Links Checked and Intentionally Not Included

- **SLB / Petrobras $800M integrated services contract (Dec 2024):** Primarily deepwater well construction, drilling, cementing, and fluids across 100+ wells rather than a dedicated AI/digitalization contract. Excluded to avoid inflating digital-spending totals with conventional drilling services.
- **Unverified ADNOC "$1.5B digital capex" figure:** Referenced in a secondary search snippet summarizing Rystad Energy's whitepaper, but could not be corroborated against a direct ADNOC primary release during this audit. Excluded until directly verified.
- **Redirected/404 URLs from search results** (e.g., `kellton.com` PR 404, older `iea.org` / `ey.com` / `deloitte.com` campaign paths that returned 404): Excluded; only live canonical URLs are listed.
