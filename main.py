from database import Database
from ai_agent import AIAgent
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_banner():
    print("="*60)
    print("✨ VISION BOARD AI AGENT ✨")
    print("Your Personal AI Coach for Goal Achievement")
    print("="*60)

def view_goals(db):
    """Display all goals"""
    goals = db.get_all_goals()
    
    if not goals:
        print("\n📋 No goals yet! Add your first goal.\n")
        return
    
    print("\n" + "="*60)
    print("YOUR GOALS")
    print("="*60)
    
    for goal in goals:
        status_emoji = {
            'not_started': '⭕',
            'in_progress': '🔄', 
            'completed': '✅'
        }
        
        print(f"\n[{goal['id']}] {goal['title']}")
        print(f"    Category: {goal['category']}")
        print(f"    Status: {status_emoji[goal['status']]} {goal['status']}")
        print(f"    Progress: {goal['progress']}%")
        print(f"    Priority: {goal['priority']}")
        if goal.get('next_action'):
            print(f"    Next: {goal['next_action'][:60]}...")
    
    print("\n" + "="*60)

def add_goal(db):
    """Add a new goal"""
    print("\n➕ ADD NEW GOAL\n")
    
    title = input("Goal title: ")
    category = input("Category (e.g., Music, Travel, Skills): ")
    priority = input("Priority (high/medium/low) [medium]: ") or "medium"
    timeframe = input("Timeframe (e.g., '6 months', '2026'): ")
    
    goal = db.add_goal(title, category, priority, timeframe)
    print(f"\n✅ Goal added! (ID: {goal['id']})")
    
    generate = input("\nGenerate roadmap now? (y/n): ")
    if generate.lower() == 'y':
        return goal['id']
    return None

def generate_roadmap(db, agent, goal_id):
    """Generate roadmap for a goal"""
    goal = db.get_goal(goal_id)
    
    if not goal:
        print("❌ Goal not found!")
        return
    
    print(f"\n🧠 Generating roadmap for: {goal['title']}")
    print("This may take a few seconds...\n")
    
    roadmap = agent.generate_roadmap(goal)
    
    print("="*60)
    print(roadmap)
    print("="*60)
    
    # Extract next action from roadmap
    lines = roadmap.split('\n')
    next_action = ""
    for i, line in enumerate(lines):
        if 'NEXT ACTION' in line.upper() and i + 1 < len(lines):
            next_action = lines[i + 1].strip()
            break
    
    # Save roadmap
    db.update_goal(goal_id, roadmap=roadmap, next_action=next_action)
    print("\n✅ Roadmap saved!")

def update_progress(db):
    """Update progress on a goal"""
    view_goals(db)
    
    goal_id = int(input("\nEnter goal ID to update: "))
    goal = db.get_goal(goal_id)
    
    if not goal:
        print("❌ Goal not found!")
        return
    
    print(f"\n📊 Updating: {goal['title']}")
    print(f"Current progress: {goal['progress']}%")
    
    update_text = input("\nWhat did you accomplish? ")
    progress_increase = int(input("Progress increase (%) [5]: ") or "5")
    
    db.update_progress(goal_id, update_text, progress_increase)
    
    updated_goal = db.get_goal(goal_id)
    print(f"\n✅ Progress updated! Now at {updated_goal['progress']}%")
    
    if updated_goal['status'] == 'completed':
        print("\n🎉🎉🎉 CONGRATULATIONS! Goal completed! 🎉🎉🎉")

def chat_mode(db, agent):
    """Chat with AI coach"""
    print("\n💬 CHAT WITH YOUR AI COACH")
    print("Type 'exit' to return to menu\n")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() in ['exit', 'quit']:
            break
        
        goals = db.get_all_goals()
        response = agent.chat(user_input, goals)
        
        print(f"\n🤖 AI Coach: {response}\n")

def get_motivation(db, agent):
    """Get motivational message"""
    view_goals(db)
    
    goal_id = int(input("\nEnter goal ID for motivation: "))
    goal = db.get_goal(goal_id)
    
    if not goal:
        print("❌ Goal not found!")
        return
    
    print("\n⚡ Generating motivation...\n")
    motivation = agent.get_motivation(goal)
    
    print("="*60)
    print(f"⚡ {goal['title']}")
    print("="*60)
    print(motivation)
    print("="*60)

def setup_initial_goals(db):
    """Load ALL your vision board goals"""
    goals = [
        # Music & Concerts
        ("Attend Tame Impala Concert", "🎵 Music & Concerts", "high", "2026"),
        ("See The Neighbourhood Live", "🎵 Music & Concerts", "high", "2026"),
        ("Attend Arctic Monkeys Concert", "🎵 Music & Concerts", "high", "2026"),
        ("Experience Klangkuenstler Show", "🎵 Music & Concerts", "high", "2026"),
        ("Go to Fantasm Concert", "🎵 Music & Concerts", "high", "2026"),
        ("Attend Awakenings Festival", "🎵 Music & Concerts", "high", "2026"),
        ("Attend Weekend Concert", "🎵 Music & Concerts", "high", "2026"),
        
        # Musical Skills
        ("Learn Electric Guitar", "🎸 Musical Skills", "high", "6-12 months"),
        ("Get Singing Gigs", "🎸 Musical Skills", "high", "12-18 months"),
        
        # Travel & Adventure
        ("Live in Sicily for 1-2 Weeks", "✈️ Travel & Adventure", "high", "2026"),
        ("Via Ferrata Hiking in Austria", "✈️ Travel & Adventure", "medium", "Summer 2026"),
        ("See Bioluminescence", "✈️ Travel & Adventure", "medium", "2026-2027"),
        ("Move to Germany by September", "✈️ Travel & Adventure", "high", "September 2026"),
        
        # Content Creation & Journalism
        ("Create Instagram Content for Journalism", "📱 Content & Journalism", "high", "Ongoing"),
        ("Learn Journalism", "📱 Content & Journalism", "high", "6-12 months"),
        ("Learn Video Editing", "📱 Content & Journalism", "high", "3-6 months"),
        ("Learn Photography", "📱 Content & Journalism", "high", "6-12 months"),
        ("Learn Editing Software", "📱 Content & Journalism", "high", "3-6 months"),
        ("Become a Journalist", "📱 Content & Journalism", "high", "12-24 months"),
        
        # Red Bull Racing
        ("Attend Red Bull Racing Events", "🏎️ Red Bull Racing", "high", "2026"),
        ("Work at Red Bull Racing Event", "🏎️ Red Bull Racing", "high", "12-18 months"),
        
        # Education & Career
        ("Become a Computer Science Engineer", "🎓 Education & Career", "high", "3-4 years"),
        ("Land a Job in Germany", "🎓 Education & Career", "high", "12-18 months"),
        ("Attend Tech Conferences", "🎓 Education & Career", "medium", "Ongoing"),
        ("Talk at Conferences or Shows", "🎓 Education & Career", "medium", "18-24 months"),
        
        # Transportation Skills
        ("Get Driver's License", "🚗 Transportation", "high", "3-6 months"),
        ("Learn to Drive a Bike (Motorcycle)", "🚗 Transportation", "high", "6-12 months"),
        
        # Sports & Recreation
        ("Learn Roller Skating", "⛸️ Sports & Recreation", "medium", "6-12 months"),
        
        # Finance & Personal Development
        ("Invest in Stocks/Crypto", "💰 Finance", "medium", "Ongoing"),
        ("Join Book Clubs", "📚 Personal Growth", "low", "Ongoing"),
    ]
    
    print(f"\nLoading {len(goals)} goals...")
    for title, category, priority, timeframe in goals:
        db.add_goal(title, category, priority, timeframe)
    print("✅ All goals loaded!\n")

def main_menu():
    """Main menu loop"""
    db = Database()
    agent = AIAgent()
    
    # Load initial goals if first time
    if not db.get_all_goals():
        print("\n👋 Welcome! Let's set up your vision board goals.")
        setup = input("Load your 31 pre-defined goals? (y/n): ")
        
        if setup.lower() == 'y':
            setup_initial_goals(db)
    
    while True:
        show_banner()
        print("\nMAIN MENU:")
        print("1. 📋 View All Goals")
        print("2. ➕ Add New Goal")
        print("3. 🗺️  Generate Roadmap")
        print("4. 📊 Update Progress")
        print("5. 💬 Chat with AI Coach")
        print("6. ⚡ Get Motivation")
        print("7. ❌ Exit")
        
        choice = input("\nSelect option: ")
        
        clear_screen()
        
        if choice == '1':
            view_goals(db)
            input("\nPress Enter to continue...")
            
        elif choice == '2':
            goal_id = add_goal(db)
            if goal_id:
                generate_roadmap(db, agent, goal_id)
            input("\nPress Enter to continue...")
            
        elif choice == '3':
            view_goals(db)
            goal_id = int(input("\nEnter goal ID: "))
            generate_roadmap(db, agent, goal_id)
            input("\nPress Enter to continue...")
            
        elif choice == '4':
            update_progress(db)
            input("\nPress Enter to continue...")
            
        elif choice == '5':
            chat_mode(db, agent)
            
        elif choice == '6':
            get_motivation(db, agent)
            input("\nPress Enter to continue...")
            
        elif choice == '7':
            print("\n👋 Keep crushing those goals! Goodbye!\n")
            break
        
        clear_screen()

if __name__ == "__main__":
    main_menu()