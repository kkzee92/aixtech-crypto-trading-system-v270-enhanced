"""Immutable HMAC-chained audit logger (v270)."""

import hashlib
import hmac
import json
import time
from typing import Any, Dict


class AuditLogger:
    """Simple chained audit log for paper mode. In production use a proper append-only store."""

    def __init__(self, secret: bytes = b"demo-secret-do-not-use-in-prod"):
        self.secret = secret
        self.prev_hash = "0" * 64

    def log_event(self, event_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
        entry = {
            "ts": time.time(),
            "event": event_type,
            "data": data,
            "prev_hash": self.prev_hash,
            "version": "v270",
            "correlation_id": data.get("correlation_id", "none"),
        }
        payload = json.dumps(entry, sort_keys=True).encode()
        entry_hash = hmac.new(self.secret, payload, hashlib.sha256).hexdigest()
        entry["hash"] = entry_hash
        self.prev_hash = entry_hash
        return entry
