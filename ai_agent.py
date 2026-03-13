from anthropic import Anthropic
from dotenv import load_dotenv
import os

class AIAgent:
    def __init__(self):
        load_dotenv()
        api_key = os.getenv('ANTHROPIC_API_KEY')
        self.client = Anthropic(api_key=api_key)
        self.model = "claude-sonnet-4-20250514"
    
    def generate_roadmap(self, goal):
        """Generate a detailed roadmap for a goal"""
        
        prompt = f"""You are a supportive AI coach helping someone achieve their vision board goals.

Goal: {goal['title']}
Category: {goal['category']}
Priority: {goal['priority']}
Timeframe: {goal['timeframe']}

Create a practical, actionable roadmap with 6-8 specific steps to achieve this goal.
Make it motivating and realistic.

Format your response as:

ROADMAP:
1. [Step with specific actions and timeline]
2. [Step with specific actions and timeline]
... etc

NEXT ACTION:
[The immediate next step they should take this week - be very specific]

MOTIVATION:
[A short, encouraging message]"""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1500,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def chat(self, user_message, goals):
        """Chat with the AI coach about goals"""
        
        # Build context about goals
        goals_context = "\n".join([
            f"- {g['title']} ({g['category']}) - {g['status']}, {g['progress']}% complete"
            for g in goals
        ])
        
        prompt = f"""You are a supportive AI coach helping someone with their vision board goals.

Their goals:
{goals_context}

User message: {user_message}

Give helpful, encouraging advice. Be specific and actionable."""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=800,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def get_motivation(self, goal):
        """Generate motivational message for a goal"""
        
        prompt = f"""Generate a short, powerful motivational message for this goal:

Goal: {goal['title']}
Progress: {goal['progress']}%

Create 2-3 sentences that make them feel excited and capable. Be authentic and inspiring."""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=200,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text