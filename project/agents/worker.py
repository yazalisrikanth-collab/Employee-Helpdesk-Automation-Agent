"""
Worker agent: executes subtasks — performs retrieval, applies tools, prepares the draft reply.
"""
from typing import Dict, Any
from project.tools.tools import Tools

class Worker:
    def __init__(self, tools: Tools = None):
        self.tools = tools or Tools()

    def execute(self, plan: Dict[str, Any], session: Dict[str, Any]) -> Dict[str, Any]:
        domain = plan.get("domain", "general")
        results = {"domain": domain, "sections": [], "raw": {}}
        for task in plan.get("subtasks", []):
            if task["type"] == "retrieve":
                # Use retriever tool (vector DB or simple FAQ map)
                res = self.tools.retriever(domain, task["query"], session)
                results["sections"].append({"kind": "retrieval", "text": res})
            elif task["type"] == "format":
                # Format message
                last = results["sections"][-1]["text"] if results["sections"] else ""
                formatted = self.tools.format_message(last, style=task.get("style", "short"))
                results["sections"].append({"kind": "formatted", "text": formatted})
        # Draft combined response
        response_text = "\n\n".join(s["text"] for s in results["sections"] if "text" in s)
        results["raw"]["response_text"] = response_text
        return results
