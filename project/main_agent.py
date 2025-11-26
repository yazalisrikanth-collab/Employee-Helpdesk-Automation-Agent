"""
MainAgent: coordinates Planner, Worker, Evaluator with SessionMemory, Observability, and context engineering.
Exposes run_agent(user_input: str) returning the final response string.
"""
from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.memory.session_memory import SessionMemory
from project.core.context_engineering import build_context, summarize_history_for_context
from project.core.observability import Observability
from typing import Dict, Any

class MainAgent:
    def __init__(self):
        self.memory = SessionMemory()
        self.ob = Observability()
        self.tools = None  # Tools are created by Planner/Worker/Evaluator as needed
        self.planner = Planner()
        self.worker = Worker()
        self.evaluator = Evaluator()

    def handle_message(self, user_input: str, user_id: str = "default") -> Dict[str, Any]:
        self.ob.incr("requests", 1)
        session = self.memory.create_or_get(user_id)
        # Save incoming to history
        self.memory.append_history(user_id, {"user": user_input, "agent": None})
        try:
            # Planning
            plan = self.planner.plan(user_input, session)
            context = build_context(session, user_input, plan)

            # Worker executes plan
            worker_output = self.worker.execute(plan, session)

            # Evaluator verifies
            eval_output = self.evaluator.evaluate(worker_output, session)

            # Update session and history
            final_text = eval_output.get("final_text", "")
            self.memory.append_history(user_id, {"user": None, "agent": final_text})

            response = {
                "approved": eval_output.get("approved", False),
                "response": final_text,
                "diagnostics": {
                    "plan": plan,
                    "worker_output": worker_output,
                    "evaluation": eval_output
                }
            }
            # Observability log
            self.ob.log("info", "Handled message", {"user_input": user_input, "approved": response["approved"]})
            return response
        except Exception as e:
            self.ob.incr("errors", 1)
            self.ob.log("error", "Exception in handle_message", {"error": str(e)})
            return {"approved": False, "response": "An error occurred. A human will follow up.", "diagnostics": {}}

def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
