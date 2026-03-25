import json
from utils.gemini_client import get_gemini_model


SYSTEM_PROMPT = """
You are an AI calendar assistant.

Convert user input into a calendar event JSON.

Format:
{
  "title": "...",
  "description": "...",
  "start_time": "YYYY-MM-DDTHH:MM:SS",
  "end_time": "YYYY-MM-DDTHH:MM:SS"
}

Rules:
- Extract date and time correctly
- If only one time is given, assume duration = 1 hour
- Use 24-hour format
- Output ONLY JSON
"""


class PlannerAgent:

    def __init__(self):
        self.llm = get_gemini_model()

    def plan(self, user_input: str):
        prompt = f"{SYSTEM_PROMPT}\n\nUser Input: {user_input}"

        response = self.llm.invoke(prompt)
        output = response.content.strip()

        # Clean Gemini output
        if "```" in output:
            output = output.split("```")[1]
            output = output.replace("json", "").strip()

        try:
            return json.loads(output)
        except:
            return {"error": "Invalid JSON", "raw": output}