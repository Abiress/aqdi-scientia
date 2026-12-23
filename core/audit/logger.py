"""Audit logging for AQDI Scientia."""

from __future__ import annotations

from typing import Any

from core.database.models import AuditLogRecord, get_session


def record_audit_event(
    event_type: str,
    actor: str,
    action: str,
    status: str,
    details: dict[str, Any] | None = None,
    database_url: str | None = None,
) -> int:
    """Persist an immutable audit event in the database."""
    with get_session(database_url) as session:
        entry = AuditLogRecord(
            event_type=event_type,
            actor=actor,
            action=action,
            status=status,
            details=details or {},
        )
        session.add(entry)
        session.commit()
        session.refresh(entry)
        return entry.id


def list_audit_events(
    limit: int = 50,
    database_url: str | None = None,
) -> list[dict[str, Any]]:
    """Return recent audit events."""
    with get_session(database_url) as session:
        rows = (
            session.query(AuditLogRecord)
            .order_by(AuditLogRecord.id.desc())
            .limit(limit)
            .all()
        )
        return [
            {
                "id": r.id,
                "event_type": r.event_type,
                "actor": r.actor,
                "action": r.action,
                "status": r.status,
                "details": r.details,
                "timestamp": r.timestamp.isoformat() if r.timestamp else None,
            }
            for r in rows
        ]
