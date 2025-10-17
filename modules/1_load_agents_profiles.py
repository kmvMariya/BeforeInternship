"""
This script loads agent data from a JSON file input_agents.json into PostgreSQL.
If an agent already exists, it updates the status to 'Done'.
New agents are inserted via get_or_create without defaults.
"""
import os
import json
import random
from pprint import pprint

from load_django import *
from parser_app.models import Agent, AgentProfile

def load_agents_and_profiles():
    # Path to the JSON file
    json_path = os.path.join("json", "input_agents.json")
    
    if not os.path.exists(json_path):
        print(f"JSON file not found: {json_path}")
        return

    # Load JSON data
    with open(json_path, "r", encoding="utf-8") as file:
        agents_data = json.load(file)
        
    results = []

    # Iterate through records
    for record in agents_data:
        # Load or create agent
        agent, created = Agent.objects.get_or_create(
            unique_id=record["unique_id"],
            agent_id=record["agent_id"],
            name=record["name"],
            email=record["email"],
            country=record["country"],
            city=record["city"],
            status=record["status"],
            agent_is_active=record["agent_is_active"],
            agent_specialties=record["agent_specialties"],
            agent_languages=record["agent_languages"],
        )
        
        profile, prof_created = AgentProfile.objects.get_or_create(agent = agent)

        if agent.status == "Done":
            sale_all_time = random.randint(100, 400)
            sale_last_year = random.randint(50, 150)
            price_min = random.randint(100_000, 300_000)
            price_max = random.randint(300_000, 1_000_000)
        elif agent.status == "New":
            sale_all_time = random.randint(1, 50)
            sale_last_year = random.randint(0, 10)
            price_min = random.randint(10_000, 50_000)
            price_max = random.randint(50_000, 200_000)
        else:
            sale_all_time = sale_last_year = price_min = price_max = 0

        # Filling out profile
        profile.sale_count_all_time = sale_all_time
        profile.sale_count_last_year = sale_last_year
        profile.sale_price_range_three_year_min = price_min
        profile.sale_price_range_three_year_max = price_max
        profile.json_full = {"source": "JSON import", "status": agent.status}
        profile.save()

        results.append({
            "agent": agent.name,
            "status": agent.status,
            "profile_created": prof_created,
            "sales_last_year": sale_last_year,
            "price_range": f"{price_min} - {price_max}"
        })

    pprint(results)
    print("Agent and AgentProfile data load complete.")
    
load_agents_and_profiles()