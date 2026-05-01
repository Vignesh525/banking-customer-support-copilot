# Banking Customer Support AI Copilot

An AI-powered customer care copilot for banking support agents. The system intelligently routes customer queries to specialized skills and generates personalized responses using real customer data from a SQLite database.

## Architecture & Data Flow

```
+------------------+
|  Customer Query  |  "My payment of 5000 failed"
|  + Customer ID   |  CUST-001
+--------+---------+
         |
         v
+--------+---------+
|     ROUTER       |  LLM classifies intent
|   (router.py)    |  --> "transaction-analysis"
+--------+---------+
         |
         v
+--------+---------+     +---------------------+
|   SKILL LOADER   |---->|  skills/transaction- |
| (skill_loader.py)|     |  analysis/skill.md   |
+--------+---------+     +---------------------+
         |                  (Instructions &
         |                   Output Format)
         v
+--------+---------+     +---------------------+
|   DATA SERVICE   |---->|   SQLite Database    |
| (data_service.py)|     |  banking_copilot.db  |
+--------+---------+     +---------------------+
         |                  - customers
         |                  - transactions
         |                  - fraud_alerts
         |                  - compliance
         |                  - disputes
         v
+--------+---------+
|    LLM ENGINE    |  Prompt = Skill Instructions
|    (llm.py)      |         + DB Data Context
|                  |         + Customer Query
+--------+---------+
         |
         v
+--------+---------+
| Personalized     |  "Hello Rajesh, your UPI Transfer
|   Response       |   of Rs.5000 to Flipkart (TXN-78901)
|                  |   failed due to insufficient balance.
|                  |   Your balance was Rs.3250.50..."
+------------------+
```

## How Skills Connect to the Database

**Key Design Principle:** Skills are decoupled from the database. They contain only LLM instructions.

```
┌──────────────────────────────────────────────────────────────┐
│                    DATA FLOW ARCHITECTURE                      │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────┐         ┌──────────────────┐               │
│  │  skill.md   │         │  skill_registry  │               │
│  │ (Instructions│         │    .json         │               │
│  │  only - no  │         │  (maps skills    │               │
│  │  DB logic)  │         │   to paths)      │               │
│  └──────┬──────┘         └────────┬─────────┘               │
│         │                         │                           │
│         └────────────┬────────────┘                           │
│                      │                                        │
│                      v                                        │
│  ┌───────────────────────────────────────┐                   │
│  │            main.py (Orchestrator)      │                   │
│  │                                        │                   │
│  │  1. Receives query + customer_id       │                   │
│  │  2. Routes to skill via router.py      │                   │
│  │  3. Loads skill instructions           │                   │
│  │  4. Calls data_service for DB data     │                   │
│  │  5. Combines skill + data + query      │                   │
│  │  6. Sends to LLM for response          │                   │
│  └───────────────────┬───────────────────┘                   │
│                      │                                        │
│                      v                                        │
│  ┌───────────────────────────────────────┐                   │
│  │     data_service.py (Data Layer)       │                   │
│  │                                        │                   │
│  │  get_context_for_skill(skill, cust_id) │                   │
│  │                                        │                   │
│  │  Routes to skill-specific DB queries:  │                   │
│  │  - transaction-analysis → get_txns()   │                   │
│  │  - fraud-explanation → get_alerts()    │                   │
│  │  - compliance-response → get_kyc()     │                   │
│  │  - dispute-handling → get_disputes()   │                   │
│  └───────────────────┬───────────────────┘                   │
│                      │                                        │
│                      v                                        │
│  ┌───────────────────────────────────────┐                   │
│  │        db.py (Connection Manager)      │                   │
│  │                                        │                   │
│  │  - SQLite connection with context mgr  │                   │
│  │  - Schema initialization               │                   │
│  │  - Row factory for dict-style access   │                   │
│  └───────────────────┬───────────────────┘                   │
│                      │                                        │
│                      v                                        │
│  ┌───────────────────────────────────────┐                   │
│  │       banking_copilot.db (SQLite)      │                   │
│  │                                        │                   │
│  │  Tables:                               │                   │
│  │  - customers (profiles, balances)      │                   │
│  │  - transactions (history, status)      │                   │
│  │  - fraud_alerts (triggers, actions)    │                   │
│  │  - compliance (KYC docs, deadlines)    │                   │
│  │  - disputes (filed cases, status)      │                   │
│  └────────────────────────────────────────┘                   │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

## LLM Configuration

The system uses **Groq** (with Llama 3.3 70B) as the LLM provider via an OpenAI-compatible API.

| Setting | Value |
|---------|-------|
| Provider | Groq |
| Model | `llama-3.3-70b-versatile` |
| API Base | `https://api.groq.com/openai/v1` |
| SDK | OpenAI Python SDK (with custom base_url) |

## Skills

| Skill | Description | DB Tables Used |
|-------|-------------|----------------|
| **Transaction Analysis** | Analyzes transaction failures and spending | `customers`, `transactions` |
| **Fraud Explanation** | Explains fraud alerts and card blocks | `customers`, `fraud_alerts` |
| **Compliance Response** | Handles KYC and document queries | `customers`, `compliance` |
| **Dispute Handling** | Guides through raising disputes | `customers`, `transactions`, `disputes` |

## Database Schema

```sql
customers        → Profile, balance, KYC status, risk category
transactions     → Transaction history with status, amounts, channels
fraud_alerts     → Alert triggers, severity, actions taken, resolution
compliance       → KYC documents, deadlines, submission channels
disputes         → Filed disputes, status, linked transactions
```

## Project Structure

```
banking-ai-copilot/
├── .env                    # API keys and DB config (git-ignored)
├── .gitignore              # Excludes .env and .db files
├── main.py                 # Orchestrator - ties everything together
├── llm.py                  # LLM client (Groq/Llama 3.3)
├── router.py               # Intent classification & skill routing
├── skill_loader.py         # Loads skill registry and skill files
├── data_service.py         # DB-backed data layer for skills
├── db.py                   # Database connection manager
├── seed_data.py            # Populates DB with sample data
├── skill_registry.json     # Skill definitions and metadata
├── requirements.txt        # Python dependencies
├── test_e2e.py             # End-to-end test suite (5 tests)
├── README.md               # This file
└── skills/
    ├── transaction-analysis/
    │   └── skill.md        # Instructions for transaction queries
    ├── fraud-explanation/
    │   └── skill.md        # Instructions for fraud explanations
    ├── compliance-response/
    │   └── skill.md        # Instructions for KYC/compliance
    └── dispute-handling/
        └── skill.md        # Instructions for dispute handling
```

## Setup & Installation

```bash
# 1. Clone the repository
git clone https://github.com/Vignesh525/banking-customer-support-copilot.git
cd banking-customer-support-copilot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
# Create a .env file:
OPENAI_API_KEY=your-groq-api-key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
MODEL_NAME=llama-3.3-70b-versatile
DB_PATH=banking_copilot.db

# 4. Initialize and seed the database
python seed_data.py

# 5. Run end-to-end tests
python test_e2e.py

# 6. Run interactively
python main.py
```

## Running Tests

```bash
# First time: seed the database
python seed_data.py

# Run all tests
python test_e2e.py
```

**Test Results:**
```
============================================================
  BANKING AI COPILOT - END-TO-END TEST (DB-BACKED)
============================================================
  [PASS] Transaction Analysis (CUST-001 - Insufficient Balance)
  [PASS] Fraud Explanation (CUST-002 - Card Blocked)
  [PASS] Compliance Response (CUST-001 - KYC Pending)
  [PASS] Dispute Handling (CUST-003 - Wrong Amount)
  [PASS] Compliance Response (CUST-004 - KYC Expired/Restricted)

Total: 5 | Passed: 5 | Failed: 0 | Errors: 0
============================================================
```

## Test Customers

| ID | Name | Scenario |
|----|------|----------|
| CUST-001 | Rajesh Kumar | Savings, KYC pending, failed transaction |
| CUST-002 | Priya Sharma | Current, card blocked, fraud alert |
| CUST-003 | Amit Patel | Savings, wrong amount dispute |
| CUST-004 | Sneha Reddy | Current, KYC expired, account restricted |

## Interactive Usage

```bash
python main.py
```

```
============================================================
  Banking AI Copilot - Customer Care Assistant
============================================================

Customer: My payment of 5000 failed. Can you tell me why?

[Router] Matched skill: transaction-analysis