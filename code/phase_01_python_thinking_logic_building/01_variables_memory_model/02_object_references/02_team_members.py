"""
Topic: Object References
Concept:Both variables point to the same list.
"""

team_members = ["Alice", "Bob"]
development_team = team_members
development_team.append("Charlie")

print("Team Members:",team_members)
print("Development Team:",development_team)