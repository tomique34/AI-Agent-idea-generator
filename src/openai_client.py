import os
from typing import Dict, Any
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class OpenAIClient:
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        self.client = OpenAI(api_key=self.api_key)
    
    def generate_ai_agent_ideas(self, user_input: Dict[str, str]) -> str:
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": self._get_system_prompt()},
                    {"role": "user", "content": self._format_user_input(user_input)}
                ],
                max_tokens=2000,
                temperature=0.7
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            raise Exception(f"Error generating AI agent ideas: {str(e)}")
    
    def _get_system_prompt(self) -> str:
        return """You are an expert AI product strategist. Your task is to generate exactly three unique AI agent product ideas based on the user's skills, interests, and goals.

For each idea, provide:
1. **Name**: A catchy, descriptive name for the AI agent
2. **Problem it Solves**: A clear description of the specific problem or pain point
3. **Architecture Summary**: A brief technical overview of how it would work
4. **Recommended Tools/Stack**: Specific technologies, frameworks, or tools needed

Format your response as follows:

## AI Agent Idea #1

**Name**: [Agent Name]

**Problem it Solves**: [Problem description]

**Architecture Summary**: [Technical overview]

**Recommended Tools/Stack**: [List of tools/technologies]

---

## AI Agent Idea #2

[Same format as above]

---

## AI Agent Idea #3

[Same format as above]

Make sure each idea is:
- Feasible with current AI technology
- Aligned with the user's skills and interests
- Addresses a real market need
- Different from the other ideas"""
    
    def _format_user_input(self, user_input: Dict[str, str]) -> str:
        return f"""Generate three AI agent product ideas based on my profile:

**My Skills**: {user_input.get('skills', '')}

**My Interests**: {user_input.get('interests', '')}

**My Goals**: {user_input.get('goals', '')}

Please provide three unique AI agent ideas that leverage my skills, align with my interests, and help me achieve my goals."""