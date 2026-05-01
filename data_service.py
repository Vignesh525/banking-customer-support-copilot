"""Data service module - fetches customer and transaction data from the database."""

import json
from db import get_connection


def get_customer_profile(customer_id):
    """Fetch customer profile from the database."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM customers WHERE customer_id = ?", (customer_id,)
        ).fetchone()
        if row:
            return dict(row)
        return None


def get_transaction_data(customer_id):
    """Fetch recent transactions and account info from the database."""
    with get_connection() as conn:
        # Get recent transactions (last 5)
        rows = conn.execute(
            """SELECT transaction_id, date, type, amount, status, reason, recipient, channel
               FROM transactions 
               WHERE customer_id = ? 
               ORDER BY date DESC LIMIT 5""",
            (customer_id,)
        ).fetchall()
        
        # Get account balance info
        customer = conn.execute(
            "SELECT account_balance, daily_limit, monthly_spend FROM customers WHERE customer_id = ?",
            (customer_id,)
        ).fetchone()
        
        return {
            "recent_transactions": [dict(r) for r in rows],
            "account_balance": customer["account_balance"] if customer else 0,
            "daily_limit": customer["daily_limit"] if customer else 0,
            "monthly_spend": customer["monthly_spend"] if customer else 0
        }


def get_fraud_alerts(customer_id):
    """Fetch active fraud alerts from the database."""
    with get_connection() as conn:
        row = conn.execute(
            """SELECT * FROM fraud_alerts 
               WHERE customer_id = ? AND resolved = 0
               ORDER BY alert_date DESC LIMIT 1""",
            (customer_id,)
        ).fetchone()
        
        if row:
            result = dict(row)
            # Parse JSON fields
            result["triggers"] = json.loads(result["triggers"]) if result["triggers"] else []
            result["actions_taken"] = json.loads(result["actions_taken"]) if result["actions_taken"] else []
            result["resolution_options"] = json.loads(result["resolution_options"]) if result["resolution_options"] else []
            return result
        return {"message": "No active fraud alerts for this customer"}


def get_compliance_data(customer_id):
    """Fetch compliance/KYC data from the database."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM compliance WHERE customer_id = ?", (customer_id,)
        ).fetchone()
        
        if row:
            result = dict(row)
            # Parse JSON fields
            result["documents_on_file"] = json.loads(result["documents_on_file"]) if result["documents_on_file"] else []
            result["documents_required"] = json.loads(result["documents_required"]) if result["documents_required"] else []
            result["submission_channels"] = json.loads(result["submission_channels"]) if result["submission_channels"] else []
            return result
        return {"message": "No compliance data found for this customer"}


def get_dispute_data(customer_id):
    """Fetch dispute-related data from the database."""
    with get_connection() as conn:
        # Get existing disputes
        disputes = conn.execute(
            """SELECT dispute_id, transaction_id, status, filed_date, resolution_date, reason
               FROM disputes WHERE customer_id = ?
               ORDER BY filed_date DESC""",
            (customer_id,)
        ).fetchall()
        
        # Get transactions eligible for dispute (failed/blocked in last 30 days)
        eligible = conn.execute(
            """SELECT transaction_id, date, amount, recipient as merchant, 
                      '30 days from ' || date as dispute_window
               FROM transactions 
               WHERE customer_id = ? AND status IN ('FAILED', 'BLOCKED', 'HELD')
               ORDER BY date DESC LIMIT 5""",
            (customer_id,)
        ).fetchall()
        
        return {
            "existing_disputes": [dict(d) for d in disputes],
            "eligible_transactions": [dict(e) for e in eligible],
            "dispute_policy": {
                "max_dispute_window": "30 days from transaction date",
                "required_documents": [
                    "Transaction receipt or screenshot",
                    "Government-issued photo ID",
                    "Written statement describing the dispute"
                ],
                "investigation_timeline": "7-10 business days",
                "provisional_credit": "Eligible for amounts over Rs. 5000",
                "contact_channels": [
                    "Phone: 1800-XXX-XXXX",
                    "Email: disputes@bank.com",
                    "Branch visit"
                ]
            }
        }


def get_context_for_skill(skill_name, customer_id="CUST-001"):
    """Get the appropriate data context based on the skill being used.
    
    This is the main interface that connects skills to the database.
    Skills remain decoupled - they only receive data as context.
    """
    customer_profile = get_customer_profile(customer_id)
    
    if not customer_profile:
        return {"error": f"Customer {customer_id} not found"}

    if skill_name == "transaction-analysis":
        transaction_data = get_transaction_data(customer_id)
        return {
            "customer": customer_profile,
            "transactions": transaction_data
        }
    elif skill_name == "fraud-explanation":
        fraud_data = get_fraud_alerts(customer_id)
        return {
            "customer": customer_profile,
            "fraud_alerts": fraud_data
        }
    elif skill_name == "compliance-response":
        compliance_data = get_compliance_data(customer_id)
        return {
            "customer": customer_profile,
            "compliance": compliance_data
        }
    elif skill_name == "dispute-handling":
        dispute_data = get_dispute_data(customer_id)
        transaction_data = get_transaction_data(customer_id)
        return {
            "customer": customer_profile,
            "disputes": dispute_data,
            "recent_transactions": transaction_data["recent_transactions"]
        }
    else:
        return {"customer": customer_profile}