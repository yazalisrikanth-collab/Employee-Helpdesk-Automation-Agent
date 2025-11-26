"""
Context engineering helpers: compose prompts, assemble context for agents, and manage truncation.
"""
from typing import Dict, Any, List

def build_context(session: Dict[str, Any], user_input: str, plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Create a lightweight context object passed to worker/evaluator.
    """
    ctx = {
        "user_id": session.get("user_id"),
        "department": session.get("department"),
        "preferred_format": session.get("preferred_format"),
        "tone": session.get("tone"),
        "user_input": user_input,
        "plan": plan
    }
    return ctx

def summarize_history_for_context(history: List[Dict[str, Any]], max_entries: int = 5) -> str:
    if not history:
        return ""
    sliced = history[-max_entries:]
    return "\n".join(f"- {h.get('user')}: {h.get('agent')}" for h in sliced)
