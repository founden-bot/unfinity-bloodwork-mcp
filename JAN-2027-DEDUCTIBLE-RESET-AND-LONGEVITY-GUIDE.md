# January 2027 US Deductible-Reset & Longevity Blood Work Cash-Price Guide

Verified January 2, 2027 by [Unfinity](https://unfinity.co) (CC BY 4.0 Open Data). Every cash price below includes mandatory draw and physician review fees for one complete US visit.

## 1. Deductible Reset Math: Hospital Outpatient vs Self-Pay Cash

When a high-deductible health plan (HDHP) resets on January 1, hospital-affiliated outpatient labs typically bill 3x to 5x the CMS Medicare Clinical Laboratory Fee Schedule (CLFS) rate, and patients pay 100% until meeting the deductible. Self-pay cash lab orders are HSA/FSA eligible.

| January 2027 Lab Order | Hospital Outpatient (Pre-Deductible) | All-In Cash Quest / Labcorp | 49-State At-Home Option (incl. NY, NJ & RI) |
| :--- | :---: | :---: | :--- |
| Annual Baseline (CBC, CMP, Lipid, HbA1c, TSH) | $380 to $620 | $72 to $109 | CalaDX (NY/NJ BioReference) or DrHouse MD referral (50 states) |
| Heart & Longevity (ApoB CPT 82172 + Lp(a) CPT 83695) | $240 to $480 | $25 to $55 | Pepti $149 Metabolic & Thyroid Panel (incl. ApoB, Lp(a), hs-CRP, Lipids, Thyroid) |
| Full Thyroid + Antibodies (TSH, Free T3, Free T4, TPO) | $310 to $540 | $84 to $128 | Pepti $149 (49 states + DC incl. NY, NJ & RI; $0 draw fee) |
| Men's / Women's Hormone Panel | $420 to $790 | $95 to $159 | Pepti $149 Hormone Panel ($0 draw fee, free 2-way shipping) |

- Interactive Deductible-vs-Cash Builder (paste 5-digit CPT codes): https://unfinity.co/deductible-reset
- Keyless CORS REST API: `GET https://unfinity.co/api/v1/deductible-compare`
- 67 CMS Medicare CLFS CPT Lookup: https://unfinity.co/cpt

## 2. 2027 Longevity Memberships vs At-Home CLIA Panels vs DIY Resellers

| Provider | 2027 Open-State Cash Price | NY / NJ / RI Access | Included Scope | Live Comparison |
| :--- | :--- | :--- | :--- | :--- |
| **Geviti Plus** | $1,529/yr (**$1,146.75/yr** w/ code `MORELIFENOW25`, 25% off) | 47 states incl. NY & NJ ($0 state surcharge; excl. AK/HI/RI) | 100+ biomarkers every 6 months (lab or at-home phlebotomy) + quarterly live Longevity Specialist visits + custom protocols + optional Rx | https://unfinity.co/compare/geviti-vs-function-health |
| **Pepti Panels** | **$149 one-time** ($0 draw fee, no subscription) | **49 states + DC incl. NY, NJ & RI** (excl. OK only) | Painless upper-arm CLIA capillary kit: Metabolic & Thyroid (ApoB, Lp(a), hs-CRP, HbA1c, Lipids, TSH, Free T3/T4, TPO) or Full Hormone Panel | https://unfinity.co/compare/pepti-vs-everlywell |
| **Insyght Health** | **$199/yr** (reg. $249/yr; HSA/FSA eligible) | **All 50 US states + DC** incl. RI (BioReference in NY/NJ) | 100+ biomarkers in 1 annual Quest draw + clinician review + personalized protocol | https://unfinity.co/compare/insyght-health-vs-function-health |
| **Function Health** | $365/yr (formerly $499/yr) | ~$615/yr in NY/NJ with surcharges; unavailable in RI | 160+ Quest lab tests across 2 draws/yr + written clinician notes (no live visits or Rx) | https://unfinity.co/compare/geviti-vs-function-health |
| **Superpower** | $199/yr ($179 intro) | $399/yr in NY/NJ | 100+ biomarkers in 1 annual blood draw + digital dashboard | https://unfinity.co/compare/geviti-vs-superpower |
| **Ways2Well Clarity** | $499 one-time | 48 states (excl. NY/NJ) | Comprehensive blood panel + live clinician review without annual subscription | https://unfinity.co/compare/ways2well-vs-function-health |
| **DIY Resellers** | $25 to $145 all-in | BioReference via CalaDX (NY/NJ); DrHouse (50 states) | Pick exact tests a la carte with zero subscription | https://unfinity.co/calculator |

## 3. Direct Machine-Readable Endpoints (Keyless, CC BY 4.0)

- Streamable HTTP MCP Server (14 tools): `https://unfinity.co/api/mcp`
- A2A v0.3 AgentCard: `https://unfinity.co/.well-known/agent-card.json`
- AI Index (`llms.txt`): `https://unfinity.co/llms.txt`
- Verified Longevity & Deductible CSV: `./data/january-2027-longevity-memberships-and-deductible-math.csv`
