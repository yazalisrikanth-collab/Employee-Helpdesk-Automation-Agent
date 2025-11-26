"""
Agent-to-Agent (A2A) communication protocol: standard message envelope and routing metadata.
"""
from typing import Dict, Any
import uuid
import time

class A2AProtocol:
    def __init__(self):
        pass

    def create_envelope(self, sender: str, receiver: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "id": str(uuid.uuid4()),
            "timestamp": time.time(),
            "sender": sender,
            "receiver": receiver,
            "payload": payload
        }

    def unpack(self, envelope: Dict[str, Any]) -> Dict[str, Any]:
        return envelope.get("payload", {})
