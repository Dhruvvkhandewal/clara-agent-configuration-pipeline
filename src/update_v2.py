import json


with open("output/agent_v1.json") as f:
    agent = json.load(f)


agent["version"] = "v2"
agent["source"] = "onboarding_call"

agent["business_hours"] = "08:00-17:00"
agent["time_zone"] = "EST"

agent["routing_rules"]["sprinkler_emergency"] = "transfer_phone_tree"

agent["transfer_timeout_seconds"] = 60

agent["integration_rules"].append(
    "never_create_sprinkler_jobs_in_servicetrade"
)

agent["change_log"] = [
    "Added business hours",
    "Added time zone",
    "Updated emergency routing to phone tree",
    "Added transfer timeout",
    "Added ServiceTrade constraint"
]

agent["questions_or_unknowns"] = []

with open("output/agent_v2.json", "w") as f:
    json.dump(agent, f, indent=4)

print("Agent v2 generated successfully")