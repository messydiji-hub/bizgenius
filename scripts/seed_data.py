"""Seed sample business data for testing and demos."""

import json
import random


def generate_sample_businesses(count: int = 5) -> list:
    industries = ["tech", "healthcare", "finance", "ecommerce", "education"]
    stages = ["early", "growth"]
    regions = ["na", "eu", "apac"]

    businesses = []
    for i in range(count):
        businesses.append({
            "business_name": f"Sample Business {i + 1}",
            "industry": random.choice(industries),
            "stage": random.choice(stages),
            "region": random.choice(regions),
            "description": f"Example {industries[i % len(industries)]} company for demo",
        })
    return businesses


if __name__ == "__main__":
    data = generate_sample_businesses()
    with open("sample_data.json", "w") as f:
        json.dump(data, f, indent=2)
    print(f"Generated {len(data)} sample businesses")
