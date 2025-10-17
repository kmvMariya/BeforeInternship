"""
This script reads all Agent and AgentProfile data from the PostgreSQL database,
combines their information, prints a formatted summary using pprint.
"""
import json
from pprint import pprint

from load_django import *
from parser_app.models import Agent, AgentProfile

def get_agents_and_profiles():
    # Get all agents
    agents = Agent.objects.all().prefetch_related("profile")

    if not agents.exists():
        print("No agents found in database.")
        return

    results = []

    #Collecting data into a list of dictionaries
    for agent in agents:
        profile = agent.profile.first()
        results.append({
            "agent_name": agent.name,
            "email": agent.email,
            "country": agent.country,
            "city": agent.city,
            "status": agent.status,
            "is_active": agent.agent_is_active,
            "specialties": ", ".join(agent.agent_specialties or []),
            "languages": ", ".join(agent.agent_languages or []),
            "sales_all_time": profile.sale_count_all_time if profile else None,
            "sales_last_year": profile.sale_count_last_year if profile else None,
            "min_price_3y": profile.sale_price_range_three_year_min if profile else None,
            "max_price_3y": profile.sale_price_range_three_year_max if profile else None,
        })

    # Print results
    print("\nAgents and profiles summary:")
    pprint(results)
    
    # Save data to JSON
    json_path = os.path.join("results\dump", "dump.json")
    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

    print(f"\nData saved to {json_path}")
    
get_agents_and_profiles()
