"""
Session memory: stores per-user session data (in-memory for demo).
In production, replace with persistent DB (Redis, DynamoDB, etc.).
"""
from typing import Dict, Any
import time

class SessionMemory:
    def __init__(self):
        self._store = {}

    def create_or_get(self, user_id: str = "default") -> Dict[str, Any]:
        if user_id not in self._store:
            self._store[user_id] = {
                "user_id": user_id,
                "created_at": time.time(),
                "department": None,
                "preferred_format": "short",
                "tone": "professional",
                "history": []
            }
        return self._store[user_id]

    def update(self, user_id: str, patch: Dict[str, Any]):
        session = self.create_or_get(user_id)
        session.update(patch)

    def append_history(self, user_id: str, entry: Dict[str, Any]):
        session = self.create_or_get(user_id)
        session["history"].append(entry)
