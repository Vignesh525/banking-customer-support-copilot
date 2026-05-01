# Banking Customer Support AI Copilot

An AI-powered customer care copilot for banking support agents. The system intelligently routes customer queries to specialized skills and generates personalized responses using real customer data context.

## Architecture

```
Customer Query
    |
    v
[Router] -- LLM classifies intent --> selects skill
    |
    v
[Skill Loader] -- loads skill instructions (skill.md)
    |
    v
[Data Service] -- fetches enriched customer/transaction context
    |
    v
[LLM] -- generates personalized response using skill + data + query
    |
    v
Final Response
```

## LLM Configuration

The system uses **Groq** (with Llama 3.3 70B) as the LLM provider via an OpenAI-compatible API.

| Setting | Value |
|---------|-------|
| Provider | Groq |
| Model | `llama-3.3-70b-versatile` |
| API Base | `https://api.groq.com/openai/v1` |
| SDK | OpenAI Python SDK (with custom base_url) |

Configuration is managed via the `.env` file:
```env
OPENAI_API_KEY=your-groq-api-key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
MODEL_NAME=llama-3.3-70b-versatile
```

## Skills

The copilot supports 4 specialized skills:

| Skill | Description | Triggers |
|-------|-------------|----------|
| **Transaction Analysis** | Analyzes transaction failures and spending patterns | payment failed, transfer, declined, balance |
| **Fraud Explanation** | Explains fraud alerts, card blocks, suspicious activity | card blocked, fraud, suspicious, unauthorized |
| **Compliance Response** | Handles KYC, document verification queries | KYC, documents, verification, compliance |
| **Dispute Handling** | Guides users through raising transaction disputes | dispute, chargeback, refund, wrong charge |

Each skill is defined in a markdown file under `skills/<skill-name>/skill.md` with instructions and output format.

## Enriched Data Context

The `data_service.py` provides skill-specific, enriched customer data:

- **Customer Profiles** - Name, account number, branch, KYC status, risk category
- **Transaction History** - Recent transactions with IDs, dates, amounts, status, reasons, channels
- **Fraud Alerts** - Alert details, triggers, severity, actions taken, resolution options
- **Compliance Data** - KYC status, required documents, submission channels, deadlines
- **Dispute Data** - Eligible transactions, dispute policy, timelines, required documents

## Project Structure

```
banking-ai-copilot/
├── .env                    # API keys and configuration
├── main.py                 # Main entry point and query handler
├── llm.py                  # LLM client configuration (Groq)
├── router.py               # Intent classification and skill routing
├── skill_loader.py         # Loads skill registry and skill files
├── data_service.py         # Enriched customer data provider
├── skill_registry.json     # Skill definitions and metadata
├── requirements.txt        # Python dependencies
├── test_e2e.py             # End-to-end test suite
├── README.md               # This file
└── skills/
    ├── transaction-analysis/
    │   └── skill.md
    ├── fraud-explanation/
    │   └── skill.md
    ├── compliance-response/
    │   └── skill.md
    └── dispute-handling/
        └── skill.md
```

## Setup & Installation

```bash
# 1. Clone the repository
git clone https://github.com/Vignesh525/banking-customer-support-copilot.git
cd banking-customer-support-copilot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
# Create a .env file with your Groq API key:
# OPENAI_API_KEY=your-groq-api-key
# OPENAI_BASE_URL=https://api.groq.com/openai/v1
# MODEL_NAME=llama-3.3-70b-versatile

# 4. Run the copilot interactively
python main.py

# 5. Run end-to-end tests
python test_e2e.py
```

## Running End-to-End Tests

```bash
python test_e2e.py
```

The test suite sends 4 queries (one per skill) through the full pipeline and validates the responses:

```
============================================================
  BANKING AI COPILOT - END-TO-END TEST
============================================================
  [PASS] Transaction Analysis
  [PASS] Fraud Explanation
  [PASS] Compliance Response
  [PASS] Dispute Handling

Total: 4 | Passed: 4 | Failed: 0 | Errors: 0
============================================================
```

## Interactive Mode

```bash
python main.py
```

Type customer queries and get AI-generated responses:
```
Customer: My payment of 5000 failed. Can you tell me why?

[Router] Matched skill: transaction-analysis