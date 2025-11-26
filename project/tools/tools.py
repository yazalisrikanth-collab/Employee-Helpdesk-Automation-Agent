"""
Utility tools: retriever (FAQ map), formatter, sanitizers, simple checks.
This is a minimal, self-contained implementation suitable for a demo and unit testing.
"""
from typing import Dict, Any
import re

class Tools:
    def __init__(self):
        # Example FAQ knowledge base (in-memory). Replaceable with vector DB in full version.
        self.faq = {
            "hr": {
                "how do i apply for leave": "To apply for leave, go to HR portal → Time Off → New Request. Enter dates and reason.",
                "what is the pto policy": "Employees get 18 days paid leave per year. See the HR handbook for details.",
                "onboarding": "Onboarding includes equipment provisioning, HR orientation, and security training."
            },
            "it": {
                "wifi not working": "Try restarting your laptop and the office router. If that fails, open an IT ticket with screenshots.",
                "email setup": "We use Exchange. Use company SSO to configure email on your device; see IT portal > Email setup."
            },
            "general": {
                "office hours": "Core hours are 10:00–16:00; flexible hours around core time are allowed.",
            }
        }

    def retriever(self, domain: str, query: str, session: Dict[str, Any]) -> str:
        # naive keyword matching
        domain_kb = self.faq.get(domain, {})
        q = query.lower()
        best = None
        for k, v in domain_kb.items():
            if k in q or any(word in q for word in k.split()):
                best = v
                break
        if not best:
            # fallback general search across all
            for d_kb in self.faq.values():
                for k, v in d_kb.items():
                    if k in q:
                        best = v
                        break
                if best:
                    break
        return best or "I couldn't find a direct answer — I can create a ticket or forward to HR/IT."

    def format_message(self, text: str, style: str = "short") -> str:
        if style == "short":
            # keep first sentence
            s = text.split(".")[0].strip()
            if not s.endswith("."):
                s = s + "."
            return s
        elif style == "detailed":
            return text
        else:
            return text

    def contains_sensitive_info(self, text: str) -> bool:
        # minimal check: look for patterns like SSN-ish or card numbers
        if re.search(r"\b\d{3}-\d{2}-\d{4}\b", text):
            return True
        if re.search(r"\b\d{12,19}\b", text):
            return True
        return False

    def check_tone(self, text: str, desired: str = "professional") -> bool:
        # Very simple tone check: avoid slang words for 'professional'
        slang = ["omg", "lol", "u", "thx"]
        for s in slang:
            if s in text.lower():
                return False
        return True

    def sanitize_and_rewrite(self, text: str, session: Dict[str, Any]) -> str:
        # Minimal sanitizer: remove suspicious patterns, and add a professional prefix if tone failed.
        clean = re.sub(r"\b(?:omg|lol|u|thx)\b", "", text, flags=re.IGNORECASE).strip()
        if not clean:
            clean = "I'm sorry — I couldn't prepare a response. I'll escalate this to a human agent."
        else:
            clean = "Professional response:\n\n" + clean
        return clean
