from database import Database

# Create database
db = Database()

# Add a test goal
goal = db.add_goal(
    title="Learn to Play Guitar",
    category="Musical Skills",
    priority="high",
    timeframe="6-12 months"
)

print("Goal added!")
print(f"ID: {goal['id']}")
print(f"Title: {goal['title']}")
print(f"Status: {goal['status']}")
print(f"Progress: {goal['progress']}%")

# Get all goals
print("\nAll goals:")
for g in db.get_all_goals():
    print(f"  - {g['title']} ({g['status']})")