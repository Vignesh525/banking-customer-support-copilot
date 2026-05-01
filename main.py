import json
from router import route_query
from skill_loader import load_registry, load_skill
from data_service import get_context_for_skill
from llm import call_llm


def format_context(context_data, indent=0):
    """Format nested context data into readable string for the LLM."""
    return json.dumps(context_data, indent=2, default=str)


def handle_customer_query(user_query, customer_id="CUST-001"):
    """Main handler: routes query, loads skill, fetches data, and generates response."""

    # Step 1: Route the query to the appropriate skill
    skill_name = route_query(user_query)
    print(f"[Router] Matched skill: {skill_name}")

    # Step 2: Load the skill instructions
    skills = load_registry()
    skill_path = None
    for skill in skills:
        if skill["name"] == skill_name:
            skill_path = skill["path"]
            break

    if not skill_path:
        return "Sorry, I couldn't find the right skill to handle your query."

    skill_instructions = load_skill(skill_path)

    # Step 3: Fetch enriched data context based on the skill
    context_data = get_context_for_skill(skill_name, customer_id)
    context_str = format_context(context_data)

    # Step 4: Build prompt and call LLM
    full_prompt = f"""You are a banking customer care AI assistant. Use the customer data provided to give a personalized, accurate response.

## Skill Instructions:
{skill_instructions}

## Customer Data Context:
{context_str}

## Customer Query:
{user_query}

Please respond helpfully following the skill instructions and output format above. Reference specific data from the customer context (transaction IDs, amounts, dates, etc.) to make the response personalized and accurate."""

    response = call_llm(full_prompt)
    return response


if __name__ == "__main__":
    print("=" * 60)
    print("  Banking AI Copilot - Customer Care Assistant")
    print("=" * 60)
    print("\nType your query (or 'quit' to exit):\n")

    while True:
        user_input = input("Customer: ").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break
        if not user_input:
            continue

        print("\n[Processing...]")
        response = handle_customer_query(user_input)
        print(f"\nAssistant: {response}\n")
        print("-" * 60)