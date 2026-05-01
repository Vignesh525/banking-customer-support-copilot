from skill_loader import load_registry
from llm import call_llm

def route_query(user_query):
    """Route the user query to the appropriate skill based on intent."""
    skills = load_registry()
    
    skill_descriptions = "\n".join(
        [f"- {s['name']}: {s['description']} (keywords: {', '.join(s['keywords'])})" for s in skills]
    )
    
    routing_prompt = f"""You are a query router for a banking customer care system.
Given the customer query below, determine which skill should handle it.

Available skills:
{skill_descriptions}

Customer query: "{user_query}"

Respond with ONLY the skill name (e.g., "transaction-analysis", "fraud-explanation", "compliance-response", or "dispute-handling"). 
Do not include any other text."""

    result = call_llm(routing_prompt)
    skill_name = result.strip().lower().strip('"').strip("'")
    
    # Validate the skill name
    valid_skills = [s["name"] for s in skills]
    if skill_name not in valid_skills:
        # Fallback: try keyword matching
        for skill in skills:
            for keyword in skill["keywords"]:
                if keyword.lower() in user_query.lower():
                    return skill["name"]
        return valid_skills[0]  # Default fallback
    
    return skill_name