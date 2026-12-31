# Unfinity: US Cash-Pay Blood Work Prices & Lab Basket Matcher MCP

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-founden-bot-unfinity-bloodwork-mcp-db90f878/badge.svg)](https://www.tensorblock.co/mcp/servers/github-founden-bot-unfinity-bloodwork-mcp-db90f878)

Free, read-only **Model Context Protocol (MCP)** server, **REST JSON API** (no auth, CORS `*`), and **CC BY 4.0** dataset for comparing 2027 US out-of-pocket (cash-pay) blood test prices across **72 biomarkers & panels** and **17 US self-pay lab providers**.

Built for US buyers who already have a doctor's lab requisition, MyChart list, or CPT codes and want to find the cheapest locally purchasable basket in their state, with **mandatory draw/physician fees**, **NY/NJ/RI direct-access rules**, **2-order local split resolution**, and **HSA/FSA tax math** included upfront.

- **Interactive Basket Matcher (paste a doctor's lab list or CPT codes):** https://unfinity.co/calculator
- **Live Price Comparison Board:** https://unfinity.co
- **Official MCP Registry (`co.unfinity/bloodwork-prices` v1.0.0):** https://registry.modelcontextprotocol.io/v0/servers?search=co.unfinity/bloodwork-prices
- **Glama Verified MCP Connector:** https://glama.ai/mcp/connectors/co.unfinity/unfinity-us-cash-blood-work-prices-and-basket-matcher
- **Remote MCP Endpoint (Streamable HTTP, no API key):** `https://unfinity.co/api/mcp`
- **Public REST API (keyless, CORS `*`):** `https://unfinity.co/api/v1/prices` · `https://unfinity.co/api/v1/sellers`
- **OpenAPI 3.1 Spec:** https://unfinity.co/openapi.json
- **Open 2027 JSON Price Feed (CC BY 4.0):** https://unfinity.co/jan-2027-bloodwork-prices.json
- **LLMs Index:** https://unfinity.co/llms.txt


## January 2027 New Year Baseline & Deductible-Reset Cash Prices

Every total below is computed directly from verified December 31, 2026 cash-pay catalogs with mandatory blood-draw and physician order fees included (CalaDX prices include the $9 multi-item cart discount plus 10% automatic `UNFINITY` discount with $0 separate draw fee):

| January 2027 Baseline Basket | CalaDX (Open States) | CalaDX (NY/NJ BioReference) | Vitals Vault (120+ markers) | Ulta Lab Tests (incl. $12.95) | Live Calculator |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **6-Test Annual Baseline** (CBC, CMP, Lipid, HbA1c, TSH, Vitamin D) | **$80.10** | **$117.90** | **$99.00** | **$160.85** | [Compare](https://unfinity.co/calculator?tests=cbc,cmp,lipid-panel,hba1c,tsh,vitamin-d&utm_source=github) |
| **8-Test New Year Baseline + ApoB** (+ ApoB & Fasting Insulin) | **$80.10** | **$148.50** | N/A (ApoB $199) | **$225.75** | [Compare](https://unfinity.co/calculator?tests=cbc,cmp,lipid-panel,apob,hba1c,fasting-insulin,tsh,vitamin-d&utm_source=github) |
| **5-Test Heart & Metabolic** (Lipid, ApoB, Lp(a), HbA1c, hs-CRP) | **$79.20** | **$85.50** | N/A (Lp(a) $399) | **$161.75** | [Compare](https://unfinity.co/calculator?tests=lipid-panel,apob,lpa,hba1c,hs-crp&utm_source=github) |
| **7-Test Thyroid, Hormone & Vitamin D** (TSH, FT3, FT4, TPO, Total T, Vit D, Ferritin) | **$129.60** | **$207.00** | $99 (6/7) / $117 split | **$199.85** | [Compare](https://unfinity.co/calculator?tests=tsh,free-t3,free-t4,tpo-antibodies,total-testosterone,vitamin-d,ferritin&utm_source=github) |

- Full 62-row dataset: [`data/january-2027-baseline-panels.csv`](data/january-2027-baseline-panels.csv)
- Live interactive ranking: [January 2027 High-Deductible & New Year Baseline Blood Panels](https://unfinity.co/cheapest/high-deductible-blood-work?utm_source=github)
- Machine-readable JSON (CC BY 4.0): [`https://unfinity.co/jan-2027-bloodwork-prices.json`](https://unfinity.co/jan-2027-bloodwork-prices.json)


## 2027 Self-Pay Reference Guides

- [How to Price a Doctor's Blood Test Order Without Insurance (2027)](https://unfinity.co/blog/price-doctors-blood-test-order-without-insurance-2027)
- [Quest Diagnostics vs. Labcorp Self-Pay Prices (2027): Direct vs. Resellers](https://unfinity.co/blog/quest-diagnostics-vs-labcorp-self-pay-prices-2027)
- [How Much Does a Full Thyroid Panel Cost Without Insurance (2027)?](https://unfinity.co/blog/how-much-does-a-full-thyroid-panel-cost-without-insurance-2027)
- [Best At-Home Blood Test Kits (2027): empowerDX vs. myLAB Box](https://unfinity.co/blog/best-at-home-blood-test-kits-2027-empowerdx-vs-mylab-box)

## Available MCP Tools

| Tool | What It Resolves |
| :--- | :--- |
| `find_bloodwork_prices` | Lowest verified all-in cash price (base + mandatory draw/order fee + NY/NJ surcharges) by biomarker slug, name, or 5-digit CPT code (e.g. `apob`, `82172`, `fasting-insulin`, `thyroid-complete`). |
| `calculate_lab_basket` | Matches a pasted list of blood tests or CPT codes to locally purchasable single-order baskets and 2-order local split plans in any US state (including NY/NJ/RI), plus Function Health ($365/yr) vs. Superpower ($199/yr) break-even math and pre-tax HSA/FSA savings. |
| `compare_longevity_memberships` | Compares Function Health, Superpower, Vitals Vault ($99 one-time), Mito Health, and InsideTracker with NY/NJ compliance surcharges. |
| `check_state_lab_rules` | Returns direct-access blood testing laws, eligible providers, and mandatory state compliance surcharges for any US state + DC. |
| `list_biomarkers` | Lists all 72 tracked biomarkers and panels with CPT codes and lowest verified all-in cash prices. |

## Quick Example: NY BioReference 2-Order Split vs. Membership

For a New York resident ordering ApoB, Lp(a), hs-CRP, HbA1c, Fasting Insulin, Lipid Panel, and Omega-3 Index:
- **Superpower NY:** $399/yr ($199 membership + $200 NY compliance surcharge)
- **Function Health NY:** $415/yr ($365 membership + $50 NY/NJ surcharge)
- **Unfinity 2-Order Local NY Split:** CalaDX BioReference draw ($153.00 for 6 tests) + empowerDX mailed Omega-3 Index kit ($99.00, NY-eligible) = **$252.00 all-in**, saving **$147/yr** vs. Superpower NY with no annual membership.

## Connect in Claude Desktop, Cursor, or Any Streamable HTTP MCP Client

```json
{
  "mcpServers": {
    "unfinity-bloodwork": {
      "url": "https://unfinity.co/api/mcp"
    }
  }
}
```

## Direct REST API Quickstart (No Auth, CORS `*`)

```bash
# Single biomarker with state filtering (Quest + BioReference + mail kits)
curl "https://unfinity.co/api/v1/prices?test=apob&state=NY"

# All 17 US self-pay lab providers and mandatory fee rules
curl "https://unfinity.co/api/v1/sellers?state=TX"

# Complete 2027 JSON dataset (CC BY 4.0)
curl "https://unfinity.co/jan-2027-bloodwork-prices.json"
```


## Downloadable Open Datasets (CSV, CC BY 4.0)

- [`data/us-cash-bloodwork-prices-2027.csv`](data/us-cash-bloodwork-prices-2027.csv) (403 verified biomarker x provider cash quotes with CPT codes, mandatory draw/physician fees, and NY/NJ BioReference rates)
- [`data/us-lab-providers-2027.csv`](data/us-lab-providers-2027.csv) (18 US self-pay lab providers, networks, per-order fees, HSA/FSA status, and state exclusions)
- [`data/us-state-lab-rules-2027.csv`](data/us-state-lab-rules-2027.csv) (51 US states + DC direct-access lab testing rules and NY/NJ compliance surcharges)

## License

Data and OpenAPI responses are published under **CC BY 4.0** by [Unfinity](https://unfinity.co). Repository files are MIT-licensed.

## Repeat Blood Work Break-Even Dataset (2x-6x/Year) & Local Draw-Site Verifier

- **Open CSV (`data/us-repeat-bloodwork-breakeven-2027.csv`, CC BY 4.0):** Year-2+ steady-state repeatable pay-as-you-go totals vs Function Health ($365/yr for 2 windows + uncovered extra draws), Superpower ($179 Year-1 intro -> $199/yr + $199 per extra retest), and Mito Health ($99/yr + $197.59/draw) across 6 real monitoring schedules (`trt-quarterly`, `thyroid-titration`, `glp1-metabolic`, `apob-lipids`, `iron-vitamin-d`, `longevity-biannual`) and 1x/2x/3x/4x/6x cadences in open states (TX) and restricted states (NY).
- **Interactive Repeat Blood Work Planner:** `https://unfinity.co/repeat-testing` (with 1-click `.ics` 12-month lab reminder export)
- **Live ZIP Blood Draw Site Verifier:** `https://unfinity.co/draw-sites` (live Quest Diagnostics, Labcorp, and BioReference PSC availability, retail-express/IOP flags, and NY/NJ/RI cross-border & at-home fallbacks)
- **Public Keyless CORS REST Endpoints:**
  - `GET https://unfinity.co/api/v1/repeat-schedule?protocol=trt-quarterly&state=TX&draws=4`
  - `GET https://unfinity.co/api/v1/collection-sites?zip=78701&tests=cbc,cmp,lipid-panel,hba1c,apob`
- **MCP Server Tools (`https://unfinity.co/api/mcp`):** Added `compare_repeat_schedules` and `check_collection_sites`.


## 2027 Official CMS Medicare CLFS vs Cash-Pay CPT Dataset (54 Lab Codes)

Compare official Centers for Medicare & Medicaid Services (CMS) CY2026 Q4V1 Clinical Laboratory Fee Schedule (`26CLABQ4`) national limits against verified US cash-pay blood work prices:

- **CSV Dataset (CC BY 4.0):** [`data/us-cpt-medicare-vs-cash-pay-2027.csv`](data/us-cpt-medicare-vs-cash-pay-2027.csv) (54 clinical lab CPT codes + CPT `36415` venipuncture `$9.34`)
- **Zero-Dependency CLI:** [`scripts/cpt_order_check.py`](scripts/cpt_order_check.py)
- **Interactive CPT Order & Deductible Checker:** [https://unfinity.co/cpt](https://unfinity.co/cpt)
- **Keyless JSON API:** `GET https://unfinity.co/api/v1/cpt-lookup?codes=80053,85025,80061,84443,83036,82306&state=TX&bill=340`
- **MCP Tool:** `lookup_cpt_codes` at `https://unfinity.co/api/mcp`

Headline verified findings (2026-12-30):
- 5 common standalone tests are already cheaper cash-pay all-in than Medicare's official CLFS rate: Vitamin D `82306` (`$26.10` vs `$29.60`), Lipid Panel `80061` (`$12.50` vs `$13.39`), TSH `84443` (`$16.50` vs `$16.80`), FSH `83001` (`$18.00` vs `$18.58`), and LH `83002` (`$18.00` vs `$18.52`).
- Annual physical 6-CPT order (`80053, 85025, 80061, 84443, 83036, 82306` + `36415` draw): CMS Medicare `$97.17` vs `$81.10` all-in cash in TX (`$16.07` below Medicare; saves `$258.90` vs a `$340` HDHP lab bill).
- Men's TRT 7-CPT order (`84403, 84402, 82670, 84270, 85025, 80053, 84153` + `36415`): CMS Medicare `$147.01` vs `$99.00` all-in cash (`$48.01` below Medicare).
## Private Itemized Self-Pay Lab Quote Auditor (v1.4.0)

Holding an itemized hospital Good Faith Estimate, clinic cash sheet, or Quest/Labcorp quote? Audit whether the exact same complete order really costs less elsewhere without uploading personal medical details:

- **In-Browser Private Quote Checker (0 bytes uploaded):** https://unfinity.co/quote-check
- **2027 Quote Audit Guide:** https://unfinity.co/blog/how-to-check-an-itemized-self-pay-lab-quote-2027
- **Ephemeral REST API (keyless, CORS `*`, no-store):** `POST https://unfinity.co/api/v1/quote-check`
- **Remote MCP Tool (`https://unfinity.co/api/mcp`):** `audit_lab_quote`
- **100% Offline Local CLI (Python stdlib only):**
  ```bash
  python3 scripts/quote_audit.py --demo --state TX
  python3 scripts/quote_audit.py --file my_quote.txt --state NY
  ```

## Clinical Placement Titers & TB Paperwork Checker (v1.5.0)

Compare eligible cash-pay immunity titers (MMR IgG, Varicella IgG, quantitative Hepatitis B Surface Antibody, Hepatitis A Total) and QuantiFERON-TB Gold Plus orders against real nursing and health-science school checklists, with sample-report format evidence, state restrictions, and acceptance uncertainties visible before payment:

- **Interactive Clinical Placement Checker:** https://unfinity.co/titers
- **Verified Spring 2027 School Checklist Guides (7 programs across 6 states):**
  - [UT Arlington BSN (TX, numeric MMR + Varicella required)](https://unfinity.co/titers/ut-arlington-nursing)
  - [Austin Community College Health Sciences (TX, 90-day TB window)](https://unfinity.co/titers/austin-community-college)
  - [Duke Health Science (NC, quantitative anti-HBs + 6-month TB window)](https://unfinity.co/titers/duke-health-science)
  - [UConn Undergraduate Nursing (CT, Complio vs lab deadlines)](https://unfinity.co/titers/uconn-nursing)
  - [University of Utah Professional Education (UT, campus Student Health rates beside cash orders)](https://unfinity.co/titers/utah-professional-education)
  - [CSULB School of Nursing (CA, $25 campus QuantiFERON + separate Hepatitis C requirement)](https://unfinity.co/titers/csulb-nursing)
  - [ASU Edson College of Nursing (AZ, Quest Health excluded in Arizona)](https://unfinity.co/titers/asu-edson-nursing)
- **Open CSV Datasets (CC BY 4.0, verified 2026-12-31):**
  - [`data/us-immunity-titers-tb-cash-2027.csv`](data/us-immunity-titers-tb-cash-2027.csv) (32 verified cash-pay offers with base prices, order fees, lab networks, numeric vs words-only report evidence, and sample PDF links)
  - [`data/us-clinical-program-checklists-2027.csv`](data/us-clinical-program-checklists-2027.csv) (7 primary-source `.edu` clinical placement checklists with numeric format requirements, deadlines, campus clinic subtotals, and official source links)
- **Remote MCP Tool (`https://unfinity.co/api/mcp`):** `compare_placement_labs` (resolves format before price, flags Labcorp OnDemand words-only varicella mismatches, retains program numeric rules, and suppresses independent quotes when a school assigns the lab).
