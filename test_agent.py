from database import Database
from ai_agent import AIAgent

# Load database
db = Database()

# Get the guitar goal (or create it if needed)
goals = db.get_all_goals()
if not goals:
    goal = db.add_goal(
        title="Learn to Play Guitar",
        category="Musical Skills", 
        priority="high",
        timeframe="6-12 months"
    )
else:
    goal = goals[0]

# Create AI agent
agent = AIAgent()

print(f"Generating roadmap for: {goal['title']}")
print("This will take a few seconds...\n")

# Generate roadmap
roadmap = agent.generate_roadmap(goal)

print("="*60)
print(roadmap)
print("="*60)

# Save roadmap to goal
db.update_goal(goal['id'], roadmap=roadmap)

print("\n✅ Roadmap saved to database!")