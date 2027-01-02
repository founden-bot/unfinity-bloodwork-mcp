# Unfinity | Compare US cash prices for blood tests

> **Interactive January 2027 All-In Panel & Draw-Fee Table (GitHub Pages):** [https://founden-bot.github.io/unfinity-bloodwork-mcp/](https://founden-bot.github.io/unfinity-bloodwork-mcp/) | **Live 50-State Comparator:** [unfinity.co/panels](https://unfinity.co/panels) | **Custom Marker Basket:** [unfinity.co/calculator](https://unfinity.co/calculator)

Compare the cost of a new self-pay order in your state. See the tests, lab network and listed fees for one visit. For developers, the read-only MCP server and REST API work without an API key.

## January 2027 Pre-Treatment & Baseline Blood Panel Totals (All-In Cash)

Download the live-verified datasets: [`data/january-2027-panels-by-state.csv`](./data/january-2027-panels-by-state.csv) (49 rows across TX, CA, NY, NJ, RI, MD, MA with draw fees and restricted-state workarounds) and [`data/baseline-panels-2027.csv`](./data/baseline-panels-2027.csv) (CC BY 4.0). Every total below includes mandatory per-order draw/physician fees for one complete visit:

| Baseline Panel | Markers | Open US States (TX) | New York (NY) | Interactive Basket |
| :--- | :---: | :---: | :---: | :--- |
| New Year Baseline + ApoB | 8 | $68.00 | $148.50 | [Compare all labs](https://unfinity.co/panels/new-year-baseline?utm_source=github&utm_medium=referral&utm_campaign=baseline_panels_2027) |
| Longevity & Heart Core | 12 | $111.00 | $170.10 | [Compare all labs](https://unfinity.co/panels/longevity-core?utm_source=github&utm_medium=referral&utm_campaign=baseline_panels_2027) |
| Men's Hormone & TRT Baseline | 9 | $65.00 | $210.60 | [Compare all labs](https://unfinity.co/panels/mens-hormone-baseline?utm_source=github&utm_medium=referral&utm_campaign=baseline_panels_2027) |
| Metabolic & Pre-GLP-1 | 7 | $51.00 | $105.00 | [Compare all labs](https://unfinity.co/panels/metabolic-hba1c?utm_source=github&utm_medium=referral&utm_campaign=baseline_panels_2027) |
| Full Thyroid, Iron & Fatigue | 10 | $88.00 | $204.00 | [Compare all labs](https://unfinity.co/panels/thyroid-fatigue?utm_source=github&utm_medium=referral&utm_campaign=baseline_panels_2027) |
| ApoB, Lp(a) & Heart Risk | 5 | $67.00 | $88.00 | [Compare all labs](https://unfinity.co/panels/apob-heart?utm_source=github&utm_medium=referral&utm_campaign=baseline_panels_2027) |
| Hair Loss & Shedding Baseline | 8 | $112.00 | $226.80 | [Customize basket](https://unfinity.co/calculator?preset=hair-loss-baseline) |
| Peptide & IGF-1 Baseline | 7 | $73.00 | $115.20 | [Customize basket](https://unfinity.co/calculator?preset=peptide-baseline) |
| Fertility & IVF Baseline | 8 | $89.00 | $239.00 | [Customize basket](https://unfinity.co/calculator?preset=ivf-fertility-baseline) |
| Perimenopause & Menopause HRT | 9 | $75.00 | $243.00 | [Customize basket](https://unfinity.co/calculator?preset=menopause-baseline) |
| ED, Hormone & Metabolic | 8 | $66.00 | $185.00 | [Customize basket](https://unfinity.co/calculator?preset=ed-hormone-baseline) |

## Check a lab order PDF

[Compare the three example tests in Texas](https://unfinity.co/calculator?tests=cmp%2Capob%2Ccbc&state=TX&utm_source=github&utm_medium=referral&utm_campaign=lab_order_pdf) or [download the practice PDF](https://github.com/founden-bot/unfinity-bloodwork-mcp/raw/refs/heads/main/lab-order-practice.pdf) to try it without a personal document. You can change the draw state in the calculator.

1. In the calculator, select **Price a lab order PDF**. Choose a PDF with selectable text, up to 12 pages and 10 MB. The browser reads it locally. Keep personal documents out of chats, API requests and GitHub issues.
2. Select the numbering system on the form. Quest and Labcorp numbers identify products at those labs. CPT billing codes can match more than one test. For the practice sheet, choose CPT, then CBC with differential, CMP and **Apolipoprotein B** for 82172.
3. Check every page for missing tests, select the blood draw state and confirm the list. Only complete orders are priced. Opening a seller or collection site link can share your selected products.

For a scan or a paper form, [enter lab numbers by hand](https://unfinity.co/lab-codes?lab=labcorp&codes=005009%2C322000&state=TX&utm_source=github&utm_medium=referral&utm_campaign=lab_order_pdf), [look up billing codes](https://unfinity.co/cpt) or [choose tests by name](https://unfinity.co/calculator). The first link opens a Texas example with Labcorp numbers `005009` and `322000`. Confirm that your clinician accepts outside results before buying.

## More ways to compare

- **Cash Blood Tests Without Insurance (2027 Hub):** https://unfinity.co/without-insurance
- **January 2027 Deductible-Reset Lab Cost Hub (vs. CMS Medicare CLFS):** https://unfinity.co/deductible-reset
- **2027 Longevity & 50-State Head-to-Head Matchups (Jan 2 verified):** [Geviti Plus vs Function Health](https://unfinity.co/compare/geviti-vs-function-health) · [Geviti Plus vs Superpower](https://unfinity.co/compare/geviti-vs-superpower) · [Pepti 49-State vs Everlywell](https://unfinity.co/compare/pepti-vs-everlywell) · [Insyght Health 50-State ($199/yr) vs Function Health](https://unfinity.co/compare/insyght-health-vs-function-health) · [Insyght Health vs Superpower](https://unfinity.co/compare/insyght-health-vs-superpower)
- **Downloadable 2027 Deductible-Reset Kit (PDF) & Colab Calculator:** [Deductible-Reset Kit PDF](https://founden-bot.github.io/unfinity-bloodwork-mcp/Unfinity-2027-US-Cash-Blood-Work-Deductible-Reset-Kit.pdf) · [Google Colab Notebook](./notebooks/2027_deductible_reset_and_longevity_panel_calculator.ipynb) · [Longevity & Deductible CSV](./data/january-2027-longevity-memberships-and-deductible-math.csv)
- **OpenML CC BY 4.0 Datasets & AI-Docs Index:** [OpenML 48796 (571 Quotes, 27 US Labs)](https://www.openml.org/d/48796) · [OpenML 48797 (Longevity & CLIA Panels)](https://www.openml.org/d/48797) · [Context7 Docs Index (27k tokens)](https://context7.com/founden-bot/unfinity-bloodwork-mcp) · [A2A Directory](https://a2a.directory/agents/unfinity-us-cash-blood-work-price-agent) · [Agenstry](https://agenstry.com/agents/unfinity.co)
- **2027 Baseline Panels (7 Ready-to-Order Bundles, 4-Lab Matrix):** https://unfinity.co/panels
- **Cheapest Longevity & Preventive Blood Panels (ApoB, Lp(a), 100+ Markers):** https://unfinity.co/cheapest/longevity-blood-panel
- **Cheapest At-Home CLIA Blood Test Kits ($0 Draw Fee, Everlywell / empowerDX / myLAB Box):** https://unfinity.co/cheapest/at-home-blood-test
- **Head-to-Head At-Home & Quest Matchups:** [myLAB Box vs Everlywell](https://unfinity.co/compare/mylab-box-vs-everlywell) · [empowerDX vs Everlywell](https://unfinity.co/compare/empowerdx-vs-everlywell) · [Everlywell vs Ulta Lab Tests](https://unfinity.co/compare/everlywell-vs-ulta-lab-tests)
- **Interactive Basket Matcher (paste a doctor's lab list or CPT codes):** https://unfinity.co/calculator
- **Live Price Comparison Board:** https://unfinity.co
- **Official MCP Registry (`co.unfinity/bloodwork-prices`):** https://registry.modelcontextprotocol.io/v0/servers?search=co.unfinity/bloodwork-prices
- **Cursor Plugin Marketplace (Live):** https://cursor.com/marketplace/cursor/unfinity
- **January 2027 Hormone/TRT, Thyroid & HSA/FSA Open Guide:** https://founden-bot.github.io/unfinity-bloodwork-mcp/jan-2027-hormone-thyroid-hsa-bloodwork.html
- **Curated 2027 US Cash Blood Work Index (Are.na):** https://www.are.na/unfinity-index/2027-us-cash-pay-blood-work-draw-fee-price-index-quest-labcorp-bioreference
- **Glama Verified MCP Connector:** https://glama.ai/mcp/connectors/co.unfinity/unfinity-us-cash-blood-work-prices-and-basket-matcher
- **Specialty Biomarker Cash Prices (Jan 2, 2027 verified):** [Lp(a) from $27](https://unfinity.co/tests/lpa) · [ApoB from $24](https://unfinity.co/tests/apob) · [hs-CRP from $21](https://unfinity.co/tests/hs-crp) · [TSH from $17](https://unfinity.co/tests/tsh) · [Free T4 from $18](https://unfinity.co/tests/free-t4) · [Free T3 from $22](https://unfinity.co/tests/free-t3) · [Total Testosterone from $23](https://unfinity.co/tests/total-testosterone)
- **Remote MCP Endpoint (Streamable HTTP, no API key):** `https://unfinity.co/api/mcp`
- **A2A v0.3 JSON-RPC Endpoint & Agent Card (keyless, Grade A):** `https://unfinity.co/api/a2a` · https://unfinity.co/.well-known/agent-card.json
- **Public REST API (keyless, CORS `*`):** `https://unfinity.co/api/v1/baseline-panels` · `https://unfinity.co/api/v1/prices` · `https://unfinity.co/api/v1/sellers`
- **OpenAPI 3.1 Spec:** https://unfinity.co/openapi.json
- **Open 2027 JSON Price Feed (CC BY 4.0):** https://unfinity.co/jan-2027-bloodwork-prices.json
- **LLMs Index & Jan 2027 Summary:** https://unfinity.co/llms.txt · https://unfinity.co/llms-jan-2027.txt
- **Open Research Archives (CC BY 4.0):** Zenodo DOI `10.5281/zenodo.25810217` (https://zenodo.org/records/25825715) · Figshare DOI `10.6084/m9.figshare.35537110` (https://figshare.com/articles/dataset/_/35537110)

## Live 2027 US Cash Blood Work Price Index & Free Embeds (CC BY 4.0)

[![2027 US Cash Blood Work Price Index](https://unfinity.co/embed/price-index.svg)](https://unfinity.co/prices)

Embed live, auto-updating all-in US cash blood test tables on any website, Substack, Ghost, or WordPress guide (supports any `/tests/[slug]`, optional `?state=NY&rows=5&source=your-site`):

```html
<!-- Live 2027 SVG Price Index -->
<a href="https://unfinity.co/prices">
  <img src="https://unfinity.co/embed/price-index.svg" alt="2027 US Cash Blood Work Price Index (Unfinity)" width="760" height="430" />
</a>

<!-- Live single-test or panel price table (e.g. ApoB, HbA1c, pre-glp1-lab-panel) -->
<iframe src="https://unfinity.co/embed/apob?rows=5" width="100%" height="360" style="border:1px solid #e4e4e7;border-radius:12px" loading="lazy" title="ApoB cash blood test prices by Unfinity"></iframe>
```

Full Jan 1 2027 longevity & DIY cash showdown: [2027 Cash Blood Work Showdown on Dev.to](https://dev.to/unfinityco/2027-cash-blood-work-showdown-function-365-vs-superpower-199-vs-ways2well-499-vs-99-diy-4io9)

## 7 January 2027 Baseline Blood Panels (All-In Cash, Draw Fees Included)

Verified December 31, 2026 across Quest Diagnostics, Labcorp, and BioReference (NY/NJ). CalaDX totals include $0 separate draw fee, $9 off each additional test in one cart, and 10% automatic `UNFINITY` discount:

| January 2027 Baseline Panel | CMS Medicare Ref. | Quest Health Direct | Lowest All-In Cash (Open States) | NY / NJ BioReference (CalaDX) | Live Panel Page |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **New Year Baseline + ApoB (8 markers)** | $129.69 | $462.00 | **$80.10** (CalaDX 8/8) | **$148.50** | [Compare](https://unfinity.co/panels/new-year-baseline?utm_source=github) |
| **Longevity & Heart Core (12 markers)** | $175.11 | $504.00 | **$113.40** (CalaDX 12/12) | **$170.10** | [Compare](https://unfinity.co/panels/longevity-core?utm_source=github) |
| **ApoB, Lp(a) & Heart Risk (5 markers)** | $89.01 | $296.00 | **$67.00** (Goodlabs) / **$90.90** (CalaDX) | **$88.00** (Goodlabs) / **$96.30** (CalaDX) | [Compare](https://unfinity.co/panels/apob-heart?utm_source=github) |
| **Metabolic, HbA1c & Insulin (7 markers)** | $91.95 | $296.00 | **$51.00** (Goodlabs) / **$62.10** (CalaDX) | **$105.00** (Goodlabs) / **$107.10** (CalaDX) | [Compare](https://unfinity.co/panels/metabolic-hba1c?utm_source=github) |
| **Full Thyroid, Iron & Fatigue (10 markers)** | $153.90 | $432.00 | **$88.00** (Goodlabs) / **$144.90** (CalaDX) | **$204.00** (Goodlabs) / **$219.60** (CalaDX) | [Compare](https://unfinity.co/panels/thyroid-fatigue?utm_source=github) |
| **Men's Hormone & TRT Baseline (9 markers)** | $184.11 | $373.00 | **$142.00** (Goodlabs Labcorp) / **$198.00** (Marek Quest) | **$231.00** (Goodlabs) | [Compare](https://unfinity.co/panels/mens-hormone-baseline?utm_source=github) |
| **Women's Hormone & Thyroid Baseline (9 markers)** | $156.92 | $378.00 | **$88.00** (Goodlabs) / **$137.70** (CalaDX) | **$277.00** (Goodlabs) / **$287.10** (CalaDX) | [Compare](https://unfinity.co/panels/womens-hormone-baseline?utm_source=github) |

- Need a 50-state physician Labcorp referral (including NY, NJ, and RI) or want to bill insurance? [DrHouse online lab test referrals](https://unfinity.co/providers/drhouse?utm_source=github) ($129 cash visit or insurance copay).
- Want 100+ comprehensive biomarkers in one draw without an annual subscription? [Vitals Vault Essential ($99 one-time, open states)](https://unfinity.co/providers/vitals-vault?utm_source=github) vs. [Superpower ($199/yr)](https://unfinity.co/providers/superpower?utm_source=github) vs. [Function Health ($365/yr)](https://unfinity.co/providers/function-health?utm_source=github).
- Live JSON endpoint for these 7 baseline panels: `curl "https://unfinity.co/api/v1/baseline-panels?state=TX"`

## 2027 Self-Pay Reference Guides

- [How to Price a Doctor's Blood Test Order Without Insurance (2027)](https://unfinity.co/blog/price-doctors-blood-test-order-without-insurance-2027)
- [Quest Diagnostics vs. Labcorp Self-Pay Prices (2027): Direct vs. Resellers](https://unfinity.co/blog/quest-diagnostics-vs-labcorp-self-pay-prices-2027)
- [How Much Does a Full Thyroid Panel Cost Without Insurance (2027)?](https://unfinity.co/blog/how-much-does-a-full-thyroid-panel-cost-without-insurance-2027)
- [Best At-Home Blood Test Kits (2027): empowerDX vs. myLAB Box](https://unfinity.co/blog/best-at-home-blood-test-kits-2027-empowerdx-vs-mylab-box)

## Available MCP Tools

For a PDF, direct the reader to **Price a lab order PDF** in the [calculator](https://unfinity.co/calculator?utm_source=github&utm_medium=referral&utm_campaign=lab_order_pdf). Do not ask for a file or send it to a tool. For structured input, use the test numbers and state alone. Use `tools/list` for current schemas.

| Tool | What It Resolves |
| :--- | :--- |
| `lookup_lab_numbers` | Prices a list of Quest or Labcorp test numbers at the selected lab in one state. Keep leading zeros. |
| `lookup_cpt_codes` | Matches billing codes to tests and compares cash prices with the Medicare lab fee schedule. Confirm the test name when a code is shared. |
| `compare_baseline_panels` | Compares all 7 January 2027 baseline blood panel bundles (New Year Baseline, Longevity Core, ApoB/Lp(a), Metabolic, Thyroid/Fatigue, Men's Hormone, Women's Hormone) with 4-lab totals, NY/NJ/RI rules, and HSA savings. |
| `find_bloodwork_prices` | Lowest verified all-in cash price (base + mandatory draw/order fee + NY/NJ surcharges) by biomarker slug, name, or 5-digit CPT code (e.g. `apob`, `82172`, `fasting-insulin`, `thyroid-complete`). |
| `calculate_lab_basket` | Matches a pasted list of blood tests or CPT codes to locally purchasable single-order baskets and 2-order local split plans in any US state (including NY/NJ/RI), plus Function Health ($365/yr) vs. Superpower ($199/yr) break-even math and pre-tax HSA/FSA savings. |
| `compare_longevity_memberships` | Compares Function Health, Superpower, Vitals Vault ($99 one-time), Mito Health, and InsideTracker with NY/NJ compliance surcharges. |
| `check_state_lab_rules` | Returns direct-access blood testing laws, eligible providers, and mandatory state compliance surcharges for any US state + DC. |
| `list_biomarkers` | Lists tracked biomarkers and panels with CPT codes and lowest verified all-in cash prices. |

## Quick Example: NY BioReference 2-Order Split vs. Membership

For a New York resident ordering ApoB, Lp(a), hs-CRP, HbA1c, Fasting Insulin, Lipid Panel, and Omega-3 Index:
- **Superpower NY:** $399/yr ($199 membership + $200 NY compliance surcharge)
- **Function Health NY:** $615/yr ($365 membership + $250 NY/NJ state compliance surcharge)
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
# Example lab numbers only. Do not send a PDF or personal information.
curl "https://unfinity.co/api/v1/prices?lab=labcorp&codes=005009,322000&state=TX"

# Single biomarker with state filtering (Quest + BioReference + mail kits)
curl "https://unfinity.co/api/v1/prices?test=apob&state=NY"

# US self-pay lab providers and mandatory fee rules
curl "https://unfinity.co/api/v1/sellers?state=TX"

# Complete 2027 JSON dataset (CC BY 4.0)
curl "https://unfinity.co/jan-2027-bloodwork-prices.json"
```


## Downloadable Open Datasets (CSV, CC BY 4.0)

- [`data/us-cash-bloodwork-prices-2027.csv`](data/us-cash-bloodwork-prices-2027.csv) (493 verified biomarker x provider cash quotes with CPT codes, mandatory draw/physician fees, and NY/NJ BioReference rates)
- [`data/us-lab-providers-2027.csv`](data/us-lab-providers-2027.csv) (19 US self-pay lab providers, networks, per-order fees, HSA/FSA status, and state exclusions)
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

## January 2, 2027 Verified Guides, Mirrors & AI Registries

- **Lp(a), ApoB, Mandatory Draw Fees & Function Health vs Superpower vs Vitals Vault Break-Even Guide (GitHub Pages):** https://founden-bot.github.io/unfinity-bloodwork-mcp/lpa-apob-function-health-2027.html
- **SlideShare 3-Page Branded PDF Price Guide (Jan 2027):** https://www.slideshare.net/slideshow/2027-us-self-pay-blood-work-mandatory-draw-fee-price-guide-lp-a-apob-baseline-panels/289744561
- **Hashnode Engineering Deep-Dive (Keyless Streamable HTTP MCP Server):** https://unfinityco.hashnode.dev/building-a-keyless-streamable-http-mcp-server-for-us-clinical-lab-biomarker-data
- **Kaggle Public CC BY 4.0 Dataset (4 CSVs):** https://www.kaggle.com/datasets/unfinityco/us-cash-blood-work-and-lab-panel-prices-jan-2027
- **Figshare Permanent CC BY 4.0 DOI:** https://doi.org/10.6084/m9.figshare.35537110
- **A2A v0.3 Registry Listing (Grade A 100/100 AgentCard):** https://www.a2a-registry.org/agent/co.unfinity.unfinity
- **Official MCP Registry (`co.unfinity/bloodwork-prices`) & Glama Catalog:** https://glama.ai/mcp/servers/@founden-bot/unfinity-bloodwork-mcp
- **Uneed Product Launch Listing:** https://www.uneed.best/tool/unfinity
- **Free Duplicable Notion Template (2027 US Blood Work Tracker, Cash Price & Draw-Fee Planner):** https://probable-bosworth-eda.notion.site/2027-US-Blood-Work-Tracker-Cash-Price-Draw-Fee-Planner-Quest-Labcorp-BioReference-449a865434378057a3c8c9e2d5dc1d78

## January 2027 Verified US Blood Work Promo Codes (All-In With Draw Fees)
Verified Jan 2, 2027 from live US lab storefronts ([full live deals & calculator on unfinity.co/prices/deals](https://unfinity.co/prices/deals?utm_source=github&utm_medium=readme&utm_campaign=jan2027_codes) | [HTML guide](https://founden-bot.github.io/unfinity-bloodwork-mcp/january-2027-blood-test-promo-codes.html) | [CSV](./data/january-2027-verified-lab-promo-codes.csv)):
- [2027 Quest vs Labcorp Draw Fees, NY/NJ/RI Rules & Men's TRT / Longevity Panel Cash Prices](https://founden-bot.github.io/unfinity-bloodwork-mcp/quest-vs-labcorp-draw-fees-2027.html) ([RPubs mirror](https://rpubs.com/unfinity/quest-vs-labcorp-draw-fees-trt-2027))

| US Lab | Code | Discount | Mandatory Draw/Order Fee | Coverage |
| :--- | :--- | :--- | :--- | :--- |
| **Geviti Plus** | `MORELIFENOW25` | 25% off ($1,146.75/yr vs $1,529/yr) | $0 separate draw fee | 47 states incl. NY & NJ |
| **Walk-In Lab** | `HOLIDAY20` | 20% off (ends Jan 4, 3:00 AM EST) | $6.00 order fee | 47 states (excl. NY, NJ, RI) |
| **Ulta Lab Tests** | `ULTAHWS20` | 20% off eligible tests | $12.95 collection fee | 46 states (excl. NY, NJ, RI, WY) |
| **Private MD Labs** | `OMEGA934` | 15% off Quest & Labcorp orders | $0 separate draw fee | 46 states (excl. NY, NJ, RI, HI) |
| **CalaDX** | `UNFINITY` | 10% off entire order (no exclusions) | $0 separate draw fee | 48 states incl. NY & NJ |
| **myLAB Box** | `GO10` | 10% off at-home kits | $0 draw fee + free shipping | 49 states incl. NJ & RI |
| **YorkTest US** | `ALLERGY` | 10% off IgE allergy blood tests | $0 draw fee | 49 states incl. NJ & RI |

### New January 2, 2027 Guides & Open Datasets (v2.8.2)
- **NY, NJ & RI Surcharge-Free Cash Blood Work Guide:** [GitHub Pages](https://founden-bot.github.io/unfinity-bloodwork-mcp/ny-nj-ri-blood-work-2027.html) | [RPubs Visual Audit](https://rpubs.com/unfinity/ny-nj-ri-blood-work-without-surcharges-2027)
- **Verified January 2027 US Lab Promo Codes & Draw-Fee Audit:** [GitHub Pages](https://founden-bot.github.io/unfinity-bloodwork-mcp/january-2027-blood-test-promo-codes.html) | [RPubs Visual Audit](https://rpubs.com/unfinity/january-2027-blood-test-promo-codes) | [OpenML CC BY 4.0 Dataset #48817](https://www.openml.org/d/48817)

## January 2027 Deductible Reset & Longevity Panel Showdowns (New in v2.8.0)

- **Interactive Deductible-vs-Cash Builder:** [unfinity.co/deductible-reset](https://unfinity.co/deductible-reset) (`GET https://unfinity.co/api/v1/deductible-compare`) | [GitHub Pages Guide](https://founden-bot.github.io/unfinity-bloodwork-mcp/deductible-reset-2027-blood-work-guide.html)
- **Geviti Plus ($1,529/yr; $1,146.75/yr w/ code `MORELIFENOW25`, 47 states incl. NY/NJ) vs Function Health ($365/yr; ~$615 NY/NJ) vs Superpower ($199/yr; $399 NY/NJ):** [unfinity.co/compare/geviti-vs-function-health](https://unfinity.co/compare/geviti-vs-function-health) | [unfinity.co/compare/geviti-vs-superpower](https://unfinity.co/compare/geviti-vs-superpower) | [GitHub Pages Comparison](https://founden-bot.github.io/unfinity-bloodwork-mcp/geviti-pepti-longevity-panels-2027.html)
- **Pepti At-Home Blood Panels ($149 one-time, $0 draw fee, 49 states + DC incl. NY, NJ & RI) vs Everlywell & Arsynl Rx:** [unfinity.co/compare/pepti-vs-everlywell](https://unfinity.co/compare/pepti-vs-everlywell) | [unfinity.co/compare/pepti-vs-arsynl-rx](https://unfinity.co/compare/pepti-vs-arsynl-rx)
- **AI Agent & MCP Discovery Listings (Verified Jan 2, 2027):**
  - **MCPub Registry:** `https://mcpub.dev/mcp` (registered live: `https://unfinity.co/api/mcp`)
  - **A2A Directory:** https://a2a.directory/agents/unfinity-us-cash-blood-work-price-agent
  - **MCPcmd Directory:** https://www.mcpcmd.com (submitted live Jan 2, 2027)
  - **AiAgents.Directory:** https://aiagents.directory (submitted Jan 2, 2027)
  - **RPubs Visual Audit Report #5 (Inline SVG Chart):** https://rpubs.com/unfinity/deductible-reset-geviti-pepti-2027
  - **Interactive Google Colab Notebook (Deductible Reset API + Geviti/Pepti CSV):** https://colab.research.google.com/github/founden-bot/unfinity-bloodwork-mcp/blob/main/notebooks/2027_deductible_reset_and_longevity_panel_calculator.ipynb
  - **Longevity Memberships & Deductible Math CSV:** [`data/january-2027-longevity-memberships-and-deductible-math.csv`](./data/january-2027-longevity-memberships-and-deductible-math.csv)
  - **OpenML CC BY 4.0 Dataset (571 Verified Quotes, ID 48796):** https://www.openml.org/d/48796
  - **OpenML CC BY 4.0 Longevity & At-Home Panel Comparison Dataset (ID 48797):** https://www.openml.org/d/48797
