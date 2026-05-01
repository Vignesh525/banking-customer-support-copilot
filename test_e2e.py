"""End-to-end test for the Banking AI Copilot."""

import sys
import io

# Fix Windows console encoding for Unicode characters
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from main import handle_customer_query

test_queries = [
    {
        "description": "Transaction Analysis",
        "query": "My payment of 5000 failed. Can you tell me why?"
    },
    {
        "description": "Fraud Explanation",
        "query": "Why was my card blocked? I got a fraud alert notification."
    },
    {
        "description": "Compliance Response",
        "query": "What documents do I need for KYC verification?"
    },
    {
        "description": "Dispute Handling",
        "query": "I want to dispute an unauthorized charge on my account."
    },
]


def run_tests():
    print("=" * 60)
    print("  BANKING AI COPILOT - END-TO-END TEST")
    print("=" * 60)

    results = []

    for i, test in enumerate(test_queries, 1):
        print("\n" + "-" * 60)
        print(f"TEST {i}: {test['description']}")
        print(f"Query: {test['query']}")
        print("-" * 60)

        try:
            response = handle_customer_query(test["query"])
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