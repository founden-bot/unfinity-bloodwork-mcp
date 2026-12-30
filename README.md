# Unfinity: US Cash-Pay Blood Work Prices & Lab Basket Matcher MCP

Free, read-only **Model Context Protocol (MCP)** server and **CC BY 4.0** JSON dataset for comparing 2027 US out-of-pocket (cash-pay) blood test prices across **72 biomarkers & panels** and **17 US self-pay lab providers**.

Built for US buyers who already have a doctor's lab requisition, MyChart list, or CPT codes and want to find the cheapest locally purchasable basket in their state, with **mandatory draw/physician fees**, **NY/NJ/RI direct-access rules**, **2-order local split resolution**, and **HSA/FSA tax math** included upfront.

- **Interactive Basket Matcher (paste a doctor's lab list or CPT codes):** https://unfinity.co/calculator
- **Live Price Comparison Board:** https://unfinity.co
- **Remote MCP Endpoint (Streamable HTTP, no API key):** `https://unfinity.co/api/mcp`
- **Open 2027 JSON Price Feed (CC BY 4.0):** https://unfinity.co/jan-2027-bloodwork-prices.json
- **Doctor's Lab Order & CPT Pricing Guide (2027):** https://unfinity.co/blog/price-doctors-blood-test-order-without-insurance-2027
- **LLMs Index:** https://unfinity.co/llms.txt

## Available MCP Tools

| Tool | What It Resolves |
| :--- | :--- |
| `calculate_lab_basket` | Matches a list of blood tests or 5-digit CPT codes to locally purchasable 1-order and 2-order split baskets in any US state, including draw fees, NY/NJ/RI surcharges, missing-marker warnings, and Function Health vs Superpower break-even math. |
| `find_bloodwork_prices` | Returns verified 2027 all-in cash prices (base price + mandatory per-order fee + state surcharge) for any biomarker, panel, or CPT code (e.g., `apob`, `82172`, `lpa`, `fasting-insulin`, `hba1c`, `cbc`, `tsh`, `vitamin-d`, `total-testosterone`). |
| `compare_longevity_memberships` | Compares Function Health ($365/yr), Superpower ($199/yr), Vitals Vault ($99 one-time), Mito Health ($99/yr + panels), and InsideTracker ($489/yr) by US state. |
| `check_state_lab_rules` | Returns direct-access blood testing laws, eligible self-pay labs, and mandatory NY/NJ surcharges for all 50 US states plus DC. |
| `list_biomarkers` | Lists all 72 tracked biomarkers and bundled panels with CPT codes and lowest verified all-in cash prices. |

## Quick Connect (Claude Desktop, Cursor, Claude Code, ChatGPT)

### Streamable HTTP (Native MCP Clients)

```json
{
  "mcpServers": {
    "unfinity-bloodwork": {
      "url": "https://unfinity.co/api/mcp"
    }
  }
}
```

### Using `mcp-remote` (Stdio Bridge)

```json
{
  "mcpServers": {
    "unfinity-bloodwork": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://unfinity.co/api/mcp"]
    }
  }
}
```

## Example: Resolving a Real NY Local Basket Mismatch

Requesting **ApoB (82172), Lp(a) (83695), Lipid Panel (80061), TSH (84443), Vitamin D (82306), and Omega-3 Index (82542)** in **New York (NY)**:

- Cheapest 1-order complete option in NY: **Superpower = $399/yr** ($199 base + $200 NY compliance fee) or **Function Health = $615/yr**.
- **Unfinity 2-order local split:** **CalaDX ($143 via BioReference NY: 5 markers) + empowerDX ($99 NYSDOH at-home kit: Omega-3 Index) = $242 all-in ($0 draw fees)**, saving **$157/yr** vs Superpower and **$373/yr** vs Function Health.
- Live prefilled view: https://unfinity.co/calculator?tests=apob,lpa,lipid-panel,tsh,vitamin-d,omega-3-index&state=NY

## Example `curl` Call

```bash
curl -sS -X POST https://unfinity.co/api/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
      "name": "calculate_lab_basket",
      "arguments": {
        "tests": ["85025", "80053", "80061", "83036", "84443", "82306"],
        "state": "TX",
        "drawsPerYear": 1
      }
    }
  }'
```

## Discovery Endpoints

- MCP Server Card: https://unfinity.co/.well-known/mcp/server-card.json
- A2A Agent Card: https://unfinity.co/.well-known/agent-card.json
- OpenAPI Spec: https://unfinity.co/openapi.json
- Personal Agent Manifest: https://unfinity.co/.well-known/poppy.json

## License & Disclaimer

Repository documentation and configuration snippets are MIT-licensed. The underlying 2027 cash-pay price feed (`/jan-2027-bloodwork-prices.json`) is published under **CC BY 4.0** with attribution to [Unfinity](https://unfinity.co). Informational price comparison only, not medical advice.
