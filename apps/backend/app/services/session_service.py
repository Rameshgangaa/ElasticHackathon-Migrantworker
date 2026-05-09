from datetime import datetime, timedelta
from typing import Any


class SessionStore:
    def __init__(self):
        self.sessions: dict[str, dict[str, Any]] = {}

    def get_session(self, user_id: str) -> dict[str, Any]:
        return self.sessions.setdefault(user_id, {"history": [], "created_at": datetime.utcnow()})

    def append_message(self, user_id: str, message: str, role: str) -> None:
        session = self.get_session(user_id)
        session["history"].append({"role": role, "message": message, "timestamp": datetime.utcnow().isoformat()})

    def prune_expired(self, max_age_minutes: int = 60) -> None:
        cutoff = datetime.utcnow() - timedelta(minutes=max_age_minutes)
        self.sessions = {k: v for k, v in self.sessions.items() if v["created_at"] > cutoff}
