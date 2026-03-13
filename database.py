import json
import os
from datetime import datetime

class Database:
    def __init__(self):
        self.file = 'goals.json'
        self.load_goals()
    
    def load_goals(self):
        """Load goals from file or create empty list"""
        if os.path.exists(self.file):
            with open(self.file, 'r') as f:
                self.goals = json.load(f)
        else:
            self.goals = []
    
    def save_goals(self):
        """Save goals to file"""
        with open(self.file, 'w') as f:
            json.dump(self.goals, f, indent=2)
    
    def add_goal(self, title, category, priority='medium', timeframe=''):
        """Add a new goal"""
        goal = {
            'id': len(self.goals) + 1,
            'title': title,
            'category': category,
            'priority': priority,
            'timeframe': timeframe,
            'status': 'not_started',
            'progress': 0,
            'roadmap': '',
            'next_action': '',
            'created': datetime.now().strftime('%Y-%m-%d')
        }
        self.goals.append(goal)
        self.save_goals()
        return goal
    
    def get_all_goals(self):
        """Get all goals"""
        return self.goals
    
    def get_goal(self, goal_id):
        """Get a specific goal by ID"""
        for goal in self.goals:
            if goal['id'] == goal_id:
                return goal
        return None
    
    def update_goal(self, goal_id, **updates):
        """Update a goal with new information"""
        for goal in self.goals:
            if goal['id'] == goal_id:
                goal.update(updates)
                self.save_goals()
                return goal
        return None
    
    def update_progress(self, goal_id, progress_text, progress_increase=5):
        """Update progress on a goal"""
        goal = self.get_goal(goal_id)
        if goal:
            goal['progress'] = min(100, goal['progress'] + progress_increase)
            if goal['progress'] >= 100:
                goal['status'] = 'completed'
            elif goal['status'] == 'not_started':
                goal['status'] = 'in_progress'
            
            # Log the update
            if 'progress_log' not in goal:
                goal['progress_log'] = []
            
            goal['progress_log'].append({
                'date': datetime.now().strftime('%Y-%m-%d'),
                'text': progress_text,
                'progress': goal['progress']
            })
            
            self.save_goals()
            return goal
        return None