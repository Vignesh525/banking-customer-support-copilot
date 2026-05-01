"""Database connection manager for the Banking AI Copilot."""

import os
import sqlite3
from contextlib import contextmanager
from dotenv import load_dotenv

load_dotenv(override=True)

DATABASE = os.getenv("DB_PATH", "banking_copilot.db")


@contextmanager
def get_connection():
    """Context manager for database connections."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    """Initialize database schema."""
    with get_connection() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                account_number TEXT UNIQUE,
                account_type TEXT,
                branch TEXT,
                phone TEXT,
                email TEXT,
                kyc_status TEXT,
                kyc_expiry TEXT,
                account_status TEXT DEFAULT 'Active',
                account_balance REAL DEFAULT 0,
                daily_limit REAL DEFAULT 50000,
                monthly_spend REAL DEFAULT 0,
                relationship_since TEXT,
                risk_category TEXT DEFAULT 'Low'
            );

            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id TEXT PRIMARY KEY,
                customer_id TEXT NOT NULL,
                date TEXT NOT NULL,
                type TEXT NOT NULL,
                amount REAL NOT NULL,
                status TEXT NOT NULL,
                reason TEXT,
                recipient TEXT,
                channel TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            );

            CREATE TABLE IF NOT EXISTS fraud_alerts (
                alert_id TEXT PRIMARY KEY,
                customer_id TEXT NOT NULL,
                alert_date TEXT NOT NULL,
                alert_type TEXT,
                severity TEXT,
                triggers TEXT,
                actions_taken TEXT,
                card_last_four TEXT,
                card_status TEXT,
                resolution_options TEXT,
                resolved INTEGER DEFAULT 0,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            );

            CREATE TABLE IF NOT EXISTS disputes (
                dispute_id TEXT PRIMARY KEY,
                customer_id TEXT NOT NULL,
                transaction_id TEXT,
                status TEXT DEFAULT 'Open',
                filed_date TEXT,
                resolution_date TEXT,
                reason TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
                FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id)
            );

            CREATE TABLE IF NOT EXISTS compliance (
                customer_id TEXT PRIMARY KEY,
                kyc_last_verified TEXT,
                kyc_expiry TEXT,
                days_overdue INTEGER DEFAULT 0,
                documents_on_file TEXT,
                documents_required TEXT,
                submission_channels TEXT,
                restriction_warning TEXT,
                processing_time TEXT DEFAULT '2-3 business days',
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            );

            CREATE INDEX IF NOT EXISTS idx_transactions_customer ON transactions(customer_id);
            CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(date DESC);
            CREATE INDEX IF NOT EXISTS idx_fraud_alerts_customer ON fraud_alerts(customer_id);
            CREATE INDEX IF NOT EXISTS idx_disputes_customer ON disputes(customer_id);
        """)
    print("[DB] Database schema initialized successfully.")