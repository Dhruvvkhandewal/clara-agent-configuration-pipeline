import json

agent_v1 = {
    "version": "v1",
    "source": "demo_call",

    "business_hours": None,
    "time_zone": None,

    "emergency_types": [
        "sprinkler emergency"
    ],

    "routing_rules": {
        "emergency": "transfer_to_technician",
        "inspection": "collect_details"
    },

    "transfer_timeout_seconds": None,

    "integration_rules": [],

    "questions_or_unknowns": [
        "Business hours not specified",
        "Transfer timeout not specified",
        "Time zone not specified"
    ]
}

with open("output/agent_v1.json", "w") as f:
    json.dump(agent_v1, f, indent=4)

print("Agent v1 generated successfully")