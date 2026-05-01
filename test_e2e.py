"""End-to-end test for the Banking AI Copilot with DB-based data context."""

import sys
import io

# Fix Windows console encoding for Unicode characters
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from main import handle_customer_query

test_queries = [
    {
        "description": "Transaction Analysis (CUST-001 - Insufficient Balance)",
        "query": "My payment of 5000 failed. Can you tell me why?",
        "customer_id": "CUST-001"
    },
    {
        "description": "Fraud Explanation (CUST-002 - Card Blocked)",
        "query": "Why was my card blocked? I got a fraud alert notification.",
        "customer_id": "CUST-002"
    },
    {
        "description": "Compliance Response (CUST-001 - KYC Pending)",
        "query": "What documents do I need for KYC verification?",
        "customer_id": "CUST-001"
    },
    {
        "description": "Dispute Handling (CUST-003 - Wrong Amount)",
        "query": "I want to dispute a transaction. The amount charged was wrong.",
        "customer_id": "CUST-003"
    },
    {
        "description": "Compliance Response (CUST-004 - KYC Expired/Restricted)",
        "query": "My account is restricted. What do I need to do to fix it?",
        "customer_id": "CUST-004"
    },
]


def run_tests():
    print("=" * 60)
    print("  BANKING AI COPILOT - END-TO-END TEST (DB-BACKED)")
    print("=" * 60)

    results = []

    for i, test in enumerate(test_queries, 1):
        print("\n" + "-" * 60)
        print(f"TEST {i}: {test['description']}")
        print(f"Customer: {test['customer_id']}")
        print(f"Query: {test['query']}")
        print("-" * 60)

        try:
            response = handle_customer_query(test["query"], test["customer_id"])
            print(f"\nResponse:\n{response}")

            if response and "Error" not in response:
                results.append(("PASS", test["description"]))
                print(f"\n>>> TEST {i} PASSED")
            else:
                results.append(("FAIL", test["description"]))
                print(f"\n>>> TEST {i} FAILED")
        except Exception as e:
            results.append(("ERROR", test["description"]))
            print(f"\n>>> TEST {i} ERROR: {str(e)}")

    # Summary
    print("\n" + "=" * 60)
    print("  TEST SUMMARY")
    print("=" * 60)

    passed = sum(1 for r in results if r[0] == "PASS")
    failed = sum(1 for r in results if r[0] == "FAIL")
    errors = sum(1 for r in results if r[0] == "ERROR")

    for status, desc in results:
        print(f"  [{status}] {desc}")

    print(f"\nTotal: {len(results)} | Passed: {passed} | Failed: {failed} | Errors: {errors}")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()