"""
Lightweight CLI demo wrapper for the agent. In production this would be an API (FastAPI/Flask).
"""
from project.main_agent import run_agent

def cli():
    print("Employee Helpdesk Agent (demo). Type 'quit' to exit.")
    while True:
        inp = input("You: ")
        if inp.lower() in {"quit", "exit"}:
            break
        resp = run_agent(inp)
        print("Agent:", resp)

if __name__ == "__main__":
    cli()
