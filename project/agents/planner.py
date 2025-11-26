"""
Planner agent: routes queries to appropriate domain worker(s) and orchestrates task breakdown.
"""
from typing import Dict, Any, List
from project.tools.tools import Tools
from project.core.a2a_protocol import A2AProtocol

class Planner:
    def __init__(self, tools: Tools = None):
        self.tools = tools or Tools()
        self.protocol = A2AProtocol()

    def plan(self, user_input: str, session: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simple routing logic:
        - If input contains 'leave','vacation' -> HR
        - If input contains 'computer','wifi','email' -> IT
        - Else -> general
        Returns a plan dict with target domain and subtasks.
        """
        text = user_input.lower()
        domain = "general"
        if any(k in text for k in ["leave", "vacation", "pto", "time off", "sick"]):
            domain = "hr"
        elif any(k in text for k in ["computer", "wifi", "email", "vpn", "printer", "it", "laptop"]):
            domain = "it"
        elif any(k in text for k in ["onboard", "onboarding", "new hire", "orientation"]):
            domain = "hr"

        subtasks = [
            {"type": "retrieve", "domain": domain, "query": user_input},
            {"type": "format", "domain": domain, "style": session.get("preferred_format", "short")},
        ]
        plan = {"domain": domain, "subtasks": subtasks}
        return plan
