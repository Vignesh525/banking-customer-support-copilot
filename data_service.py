"""Data service module - provides customer and transaction data context."""


def get_customer_profile(customer_id="CUST-001"):
    """Fetch customer profile data."""
    customers = {
        "CUST-001": {
            "customer_id": "CUST-001",
            "name": "Rajesh Kumar",
            "account_number": "ACC-10045678",
            "account_type": "Savings",
            "branch": "Mumbai - Andheri West",
            "phone": "+91-98765-XXXXX",
            "email": "rajesh.k***@gmail.com",
            "kyc_status": "Pending Renewal",
            "kyc_expiry": "2026-03-15",
            "account_status": "Active",
            "relationship_since": "2019-06-10",
            "risk_category": "Low"
        },
        "CUST-002": {
            "customer_id": "CUST-002",
            "name": "Priya Sharma",
            "account_number": "ACC-10098234",
            "account_type": "Current",
            "branch": "Delhi - Connaught Place",
            "phone": "+91-87654-XXXXX",
            "email": "priya.s***@outlook.com",
            "kyc_status": "Verified",
            "kyc_expiry": "2027-11-20",
            "account_status": "Active",
            "relationship_since": "2021-02-14",
            "risk_category": "Medium"
        }
    }
    return customers.get(customer_id, customers["CUST-001"])


def get_transaction_data(customer_id="CUST-001"):
    """Fetch recent transaction data for the customer."""
    transactions = {
        "CUST-001": {
            "recent_transactions": [
                {
                    "transaction_id": "TXN-78901",
                    "date": "2026-04-30",
                    "type": "UPI Transfer",
                    "amount": 5000,
                    "status": "FAILED",
                    "reason": "Insufficient balance",
                    "recipient": "Merchant - Flipkart",
                    "channel": "Mobile App"
                },
                {
                    "transaction_id": "TXN-78899",
                    "date": "2026-04-29",
                    "type": "ATM Withdrawal",
                    "amount": 10000,
                    "status": "SUCCESS",
                    "reason": None,
                    "recipient": None,
                    "channel": "ATM - Andheri"
                },
                {
                    "transaction_id": "TXN-78895",
                    "date": "2026-04-28",
                    "type": "NEFT Transfer",
                    "amount": 25000,
                    "status": "SUCCESS",
                    "reason": None,
                    "recipient": "Rent - Landlord",
                    "channel": "Net Banking"
                }
            ],
            "account_balance": 3250.50,
            "daily_limit": 50000,
            "monthly_spend": 78500
        },
        "CUST-002": {
            "recent_transactions": [
                {
                    "transaction_id": "TXN-89012",
                    "date": "2026-04-30",
                    "type": "POS Transaction",
                    "amount": 45000,
                    "status": "BLOCKED",
                    "reason": "Suspicious activity - unusual location",
                    "recipient": "Electronics Store - Jaipur",
                    "channel": "Card Swipe"
                },
                {
                    "transaction_id": "TXN-89010",
                    "date": "2026-04-30",
                    "type": "Online Purchase",
                    "amount": 12500,
                    "status": "BLOCKED",
                    "reason": "Multiple rapid transactions detected",
                    "recipient": "Amazon.in",
                    "channel": "Online"
                },
                {
                    "transaction_id": "TXN-89005",
                    "date": "2026-04-29",
                    "type": "UPI Transfer",
                    "amount": 2000,
                    "status": "SUCCESS",
                    "reason": None,
                    "recipient": "Grocery Store",
                    "channel": "Mobile App"
                }
            ],
            "account_balance": 125000.00,
            "daily_limit": 200000,
            "monthly_spend": 165000
        }
    }
    return transactions.get(customer_id, transactions["CUST-001"])


def get_fraud_alerts(customer_id="CUST-002"):
    """Fetch fraud alert details for a customer."""
    alerts = {
        "CUST-002": {
            "alert_id": "FRD-2026-04301",
            "alert_date": "2026-04-30",
            "alert_type": "Suspicious Transaction Pattern",
            "severity": "High",
            "triggers": [
                "Transaction attempted from Jaipur - customer's usual location is Delhi",
                "Two high-value transactions within 5 minutes",
                "Amount exceeds typical spending pattern by 300%"
            ],
            "actions_taken": [
                "Card temporarily blocked",
                "SMS and email alert sent to registered contact",
                "Transaction held for review"
            ],
            "card_last_four": "4532",
            "card_status": "Temporarily Blocked",
            "resolution_options": [
                "Verify identity via OTP and unblock card",
                "Visit nearest branch with photo ID",
                "Call customer care to confirm transactions"
            ]
        }
    }
    return alerts.get(customer_id, {"message": "No active fraud alerts"})


def get_dispute_data(customer_id="CUST-001"):
    """Fetch dispute-related data for a customer."""
    disputes = {
        "CUST-001": {
            "existing_disputes": [],
            "eligible_transactions": [
                {
                    "transaction_id": "TXN-78901",
                    "date": "2026-04-30",
                    "amount": 5000,
                    "merchant": "Flipkart",
                    "dispute_window_remaining": "28 days"
                }
            ],
            "dispute_policy": {
                "max_dispute_window": "30 days from transaction date",
                "required_documents": [
                    "Transaction receipt or screenshot",
                    "Government-issued photo ID",
                    "Written statement describing the dispute"
                ],
                "investigation_timeline": "7-10 business days",
                "provisional_credit": "Eligible for amounts over Rs. 5000",
                "contact_channels": ["Phone: 1800-XXX-XXXX", "Email: disputes@bank.com", "Branch visit"]
            }
        }
    }
    return disputes.get(customer_id, disputes["CUST-001"])


def get_compliance_data(customer_id="CUST-001"):
    """Fetch compliance and KYC-related data for a customer."""
    compliance = {
        "CUST-001": {
            "kyc_status": "Pending Renewal",
            "kyc_last_verified": "2023-03-15",
            "kyc_expiry": "2026-03-15",
            "days_overdue": 47,
            "documents_on_file": ["PAN Card", "Aadhaar Card", "Address Proof (2023)"],
            "documents_required": [
                {"document": "Updated Address Proof", "reason": "Older than 3 months"},
                {"document": "Recent Passport-size Photo", "reason": "Mandatory for renewal"},
                {"document": "PAN Card", "reason": "Already on file - no action needed"}
            ],
            "submission_channels": [
                "Upload via Mobile App (Settings > KYC Update)",
                "Upload via Net Banking (Profile > Documents)",
                "Visit branch with original documents"
            ],
            "account_restriction_warning": "Account may be restricted for high-value transactions if KYC not renewed by 2026-06-15",
            "processing_time": "2-3 business days after document submission"
        }
    }
    return compliance.get(customer_id, compliance["CUST-001"])


def get_context_for_skill(skill_name, customer_id="CUST-001"):
    """Get the appropriate data context based on the skill being used."""
    customer_profile = get_customer_profile(customer_id)

    if skill_name == "transaction-analysis":
        transaction_data = get_transaction_data(customer_id)
        return {
            "customer": customer_profile,
            "transactions": transaction_data
        }
    elif skill_name == "fraud-explanation":
        fraud_data = get_fraud_alerts(customer_id if customer_id == "CUST-002" else "CUST-002")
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