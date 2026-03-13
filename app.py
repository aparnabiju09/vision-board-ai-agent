from flask import Flask, render_template, request, jsonify
from database import Database
from ai_agent import AIAgent

app = Flask(__name__)
db = Database()
agent = AIAgent()

@app.route('/')
def index():
    goals = db.get_all_goals()
    
    total = len(goals)
    completed = len([g for g in goals if g['status'] == 'completed'])
    in_progress = len([g for g in goals if g['status'] == 'in_progress'])
    not_started = len([g for g in goals if g['status'] == 'not_started'])
    
    stats = {
        'total': total,
        'completed': completed,
        'in_progress': in_progress,
        'not_started': not_started
    }
    
    return render_template('index.html', goals=goals, stats=stats)

@app.route('/generate-roadmap/<int:goal_id>', methods=['POST'])
def generate_roadmap(goal_id):
    goal = db.get_goal(goal_id)
    if not goal:
        return jsonify({'error': 'Goal not found'}), 404
    
    roadmap = agent.generate_roadmap(goal)
    
    lines = roadmap.split('\n')
    next_action = ""
    for i, line in enumerate(lines):
        if 'NEXT ACTION' in line.upper() and i + 1 < len(lines):
            next_action = lines[i + 1].strip()
            break
    
    db.update_goal(goal_id, roadmap=roadmap, next_action=next_action)
    
    return jsonify({'roadmap': roadmap, 'next_action': next_action})

@app.route('/update-progress/<int:goal_id>', methods=['POST'])
def update_progress(goal_id):
    data = request.json
    update_text = data.get('update_text', '')
    progress_increase = int(data.get('progress_increase', 5))
    
    goal = db.update_progress(goal_id, update_text, progress_increase)
    
    if not goal:
        return jsonify({'error': 'Goal not found'}), 404
    
    return jsonify(goal)

@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if request.method == 'POST':
        user_message = request.json.get('message', '')
        goals = db.get_all_goals()
        response = agent.chat(user_message, goals)
        return jsonify({'response': response})
    
    return render_template('chat.html')

@app.route('/motivation/<int:goal_id>', methods=['POST'])
def get_motivation(goal_id):
    goal = db.get_goal(goal_id)
    if not goal:
        return jsonify({'error': 'Goal not found'}), 404
    
    motivation = agent.get_motivation(goal)
    return jsonify({'motivation': motivation})

if __name__ == '__main__':
    # Auto-load goals if database is empty
    if not db.get_all_goals():
        from main import setup_initial_goals
        setup_initial_goals(db)
        print("✅ Initial goals loaded!")
    
    print("\n" + "="*60)
    print("🌟 Vision Board AI Agent Web App")
    print("="*60)
    print("\n🚀 Server starting...")
    print("="*60 + "\n")
    
    # Use environment variable for port (Render sets this)
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)