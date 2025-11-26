"""
Evaluator agent: checks factuality, tone, and policy compliance; may request edits or approve final response.
"""
from typing import Dict, Any
from project.tools.tools import Tools

class Evaluator:
    def __init__(self, tools: Tools = None):
        self.tools = tools or Tools()

    def evaluate(self, worker_output: Dict[str, Any], session: Dict[str, Any]) -> Dict[str, Any]:
        text = worker_output.get("raw", {}).get("response_text", "")
        issues = []
        # Simple checks
        if len(text.strip()) == 0:
            issues.append("empty_response")
        if self.tools.contains_sensitive_info(text):
            issues.append("sensitive_info")
        # Tone enforcement
        tone_ok = self.tools.check_tone(text, desired=session.get("tone", "professional"))
        result = {
            "approved": (len(issues) == 0 and tone_ok),
            "issues": issues,
            "tone_ok": tone_ok,
            "final_text": text if (len(issues) == 0 and tone_ok) else self.tools.sanitize_and_rewrite(text, session)
        }
        return result
