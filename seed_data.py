"""Seed the database with sample banking data."""

import json
from db import init_db, get_connection


def seed_database():
    """Populate the database with sample customer and transaction data."""
    
    # Initialize schema
    init_db()
    
    with get_connection() as conn:
        # Clear existing data
        conn.executescript("""
            DELETE FROM disputes;
            DELETE FROM compliance;
            DELETE FROM fraud_alerts;
            DELETE FROM transactions;
            DELETE FROM customers;
        """)
        
        # --- CUSTOMERS ---
        customers = [
            ("CUST-001", "Rajesh Kumar", "ACC-10045678", "Savings", 
             "Mumbai - Andheri West", "+91-98765-43210", "rajesh.kumar@gmail.com",
             "Pending Renewal", "2026-03-15", "Active", 3250.50, 50000, 78500,
             "2019-06-10", "Low"),
            ("CUST-002", "Priya Sharma", "ACC-10098234", "Current",
             "Delhi - Connaught Place", "+91-87654-32109", "priya.sharma@outlook.com",
             "Verified", "2027-11-20", "Active", 125000.00, 200000, 165000,
             "2021-02-14", "Medium"),
            ("CUST-003", "Amit Patel", "ACC-10067890", "Savings",
             "Bangalore - Koramangala", "+91-76543-21098", "amit.patel@yahoo.com",
             "Verified", "2027-08-10", "Active", 45000.00, 100000, 32000,
             "2020-11-25", "Low"),
            ("CUST-004", "Sneha Reddy", "ACC-10034567", "Current",
             "Hyderabad - Banjara Hills", "+91-65432-10987", "sneha.reddy@gmail.com",
             "Expired", "2025-12-01", "Restricted", 250000.00, 500000, 420000,
             "2018-03-15", "High"),
        ]
        
        conn.executemany("""
            INSERT INTO customers (customer_id, name, account_number, account_type,
                branch, phone, email, kyc_status, kyc_expiry, account_status,
                account_balance, daily_limit, monthly_spend, relationship_since, risk_category)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, customers)
        print(f"[Seed] Inserted {len(customers)} customers")
        
        # --- TRANSACTIONS ---
        transactions = [
            # CUST-001 transactions
            ("TXN-78901", "CUST-001", "2026-04-30 14:30:00", "UPI Transfer",
             5000, "FAILED", "Insufficient balance", "Merchant - Flipkart", "Mobile App"),
            ("TXN-78899", "CUST-001", "2026-04-29 10:15:00", "ATM Withdrawal",
             10000, "SUCCESS", None, None, "ATM - Andheri"),
            ("TXN-78895", "CUST-001", "2026-04-28 09:00:00", "NEFT Transfer",
             25000, "SUCCESS", None, "Rent - Landlord", "Net Banking"),
            ("TXN-78890", "CUST-001", "2026-04-25 18:45:00", "UPI Transfer",
             1500, "SUCCESS", None, "Swiggy Food Order", "Mobile App"),
            ("TXN-78885", "CUST-001", "2026-04-22 11:30:00", "POS Transaction",
             3200, "SUCCESS", None, "DMart Grocery", "Card Swipe"),
            
            # CUST-002 transactions
            ("TXN-89012", "CUST-002", "2026-04-30 16:45:00", "POS Transaction",
             45000, "BLOCKED", "Suspicious activity - unusual location",
             "Electronics Store - Jaipur", "Card Swipe"),
            ("TXN-89010", "CUST-002", "2026-04-30 16:42:00", "Online Purchase",
             12500, "BLOCKED", "Multiple rapid transactions detected",
             "Amazon.in", "Online"),
            ("TXN-89005", "CUST-002", "2026-04-29 08:20:00", "UPI Transfer",
             2000, "SUCCESS", None, "Grocery Store", "Mobile App"),
            ("TXN-89001", "CUST-002", "2026-04-27 19:00:00", "NEFT Transfer",
             50000, "SUCCESS", None, "Investment - Mutual Fund", "Net Banking"),
            ("TXN-88995", "CUST-002", "2026-04-25 12:00:00", "UPI Transfer",
             5500, "SUCCESS", None, "Uber Rides", "Mobile App"),
            
            # CUST-003 transactions
            ("TXN-95001", "CUST-003", "2026-04-30 20:00:00", "Online Purchase",
             8999, "SUCCESS", None, "Myntra - Clothing", "Online"),
            ("TXN-95002", "CUST-003", "2026-04-28 15:30:00", "UPI Transfer",
             15000, "FAILED", "Daily limit exceeded", "Friend - Personal", "Mobile App"),
            ("TXN-95003", "CUST-003", "2026-04-26 09:45:00", "NEFT Transfer",
             12000, "SUCCESS", None, "Electricity Bill", "Net Banking"),
            
            # CUST-004 transactions
            ("TXN-10201", "CUST-004", "2026-04-30 11:00:00", "RTGS Transfer",
             200000, "HELD", "KYC expired - high value transaction restricted",
             "Business Payment - Vendor", "Net Banking"),
            ("TXN-10202", "CUST-004", "2026-04-29 14:30:00", "UPI Transfer",
             5000, "SUCCESS", None, "Office Supplies", "Mobile App"),
            ("TXN-10203", "CUST-004", "2026-04-27 10:00:00", "Wire Transfer",
             500000, "REJECTED", "Account restricted - KYC compliance required",
             "International - Business Partner", "Net Banking"),
        ]
        
        conn.executemany("""
            INSERT INTO transactions (transaction_id, customer_id, date, type,
                amount, status, reason, recipient, channel)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, transactions)
        print(f"[Seed] Inserted {len(transactions)} transactions")
        
        # --- FRAUD ALERTS ---
        fraud_alerts = [
            ("FRD-2026-04301", "CUST-002", "2026-04-30 16:46:00",
             "Suspicious Transaction Pattern", "High",
             json.dumps([
                 "Transaction attempted from Jaipur - customer usual location is Delhi",
                 "Two high-value transactions within 5 minutes",
                 "Amount exceeds typical spending pattern by 300%"
             ]),
             json.dumps([
                 "Card temporarily blocked",
                 "SMS and email alert sent to registered contact",
                 "Transaction held for review"
             ]),
             "4532", "Temporarily Blocked",
             json.dumps([
                 "Verify identity via OTP and unblock card",
                 "Visit nearest branch with photo ID",
                 "Call customer care to confirm transactions"
             ]),
             0),
            ("FRD-2026-04150", "CUST-004", "2026-04-15 09:00:00",
             "High-Value International Transfer", "Medium",
             json.dumps([
                 "International wire transfer of Rs. 5,00,000 attempted",
                 "Account KYC status is expired",
                 "Transaction pattern unusual for this account"
             ]),
             json.dumps([
                 "Transaction rejected automatically",
                 "Account flagged for compliance review",
                 "Email notification sent"
             ]),
             "8876", "Active",
             json.dumps([
                 "Complete KYC renewal first",
                 "Visit branch with valid documents",
                 "Contact relationship manager"
             ]),
             0),
        ]
        
        conn.executemany("""
            INSERT INTO fraud_alerts (alert_id, customer_id, alert_date, alert_type,
                severity, triggers, actions_taken, card_last_four, card_status,
                resolution_options, resolved)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, fraud_alerts)
        print(f"[Seed] Inserted {len(fraud_alerts)} fraud alerts")
        
        # --- COMPLIANCE DATA ---
        compliance_data = [
            ("CUST-001", "2023-03-15", "2026-03-15", 47,
             json.dumps(["PAN Card", "Aadhaar Card", "Address Proof (2023)"]),
             json.dumps([
                 {"document": "Updated Address Proof", "reason": "Current one older than 3 months"},
                 {"document": "Recent Passport-size Photo", "reason": "Mandatory for renewal"},
                 {"document": "PAN Card", "reason": "Already on file - no action needed"}
             ]),
             json.dumps([
                 "Upload via Mobile App (Settings > KYC Update)",
                 "Upload via Net Banking (Profile > Documents)",
                 "Visit branch with original documents"
             ]),
             "Account may be restricted for high-value transactions if KYC not renewed by 2026-06-15",
             "2-3 business days"),
            ("CUST-002", "2024-11-20", "2027-11-20", 0,
             json.dumps(["PAN Card", "Passport", "Aadhaar Card", "Address Proof (2024)"]),
             json.dumps([]),
             json.dumps([
                 "Upload via Mobile App (Settings > KYC Update)",
                 "Upload via Net Banking (Profile > Documents)",
                 "Visit branch with original documents"
             ]),
             None,
             "2-3 business days"),
            ("CUST-003", "2024-08-10", "2027-08-10", 0,
             json.dumps(["PAN Card", "Driving License", "Address Proof (2024)"]),
             json.dumps([]),
             json.dumps([
                 "Upload via Mobile App (Settings > KYC Update)",
                 "Upload via Net Banking (Profile > Documents)",
                 "Visit branch with original documents"
             ]),
             None,
             "2-3 business days"),
            ("CUST-004", "2022-12-01", "2025-12-01", 152,
             json.dumps(["PAN Card", "Aadhaar Card (expired photo)", "Address Proof (2022)"]),
             json.dumps([
                 {"document": "Updated Aadhaar Card", "reason": "Photo on file is outdated"},
                 {"document": "Updated Address Proof", "reason": "Current one is over 3 years old"},
                 {"document": "Business Registration Certificate", "reason": "Required for Current Account renewal"},
                 {"document": "Recent Passport-size Photo", "reason": "Mandatory for renewal"}
             ]),
             json.dumps([
                 "Upload via Mobile App (Settings > KYC Update)",
                 "Upload via Net Banking (Profile > Documents)",
                 "Visit branch with original documents",
                 "Schedule appointment with Relationship Manager"
             ]),
             "URGENT: Account is RESTRICTED. High-value transactions blocked until KYC is renewed. Deadline passed on 2025-12-01.",
             "3-5 business days (priority processing available at branch)"),
        ]
        
        conn.executemany("""
            INSERT INTO compliance (customer_id, kyc_last_verified, kyc_expiry,
                days_overdue, documents_on_file, documents_required, submission_channels,
                restriction_warning, processing_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, compliance_data)
        print(f"[Seed] Inserted {len(compliance_data)} compliance records")
        
        # --- DISPUTES ---
        disputes = [
            ("DSP-001", "CUST-003", "TXN-95002", "Open", "2026-04-29", None,
             "Transaction amount was supposed to be 1500, not 15000"),
        ]
        
        conn.executemany("""
            INSERT INTO disputes (dispute_id, customer_id, transaction_id, status,
                filed_date, resolution_date, reason)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, disputes)
        print(f"[Seed] Inserted {len(disputes)} disputes")
    
    print("\n[Seed] Database seeded successfully!")
    print("[Seed] Available test customers: CUST-001, CUST-002, CUST-003, CUST-004")


if __name__ == "__main__":
    seed_database()