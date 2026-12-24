from ..database import connection


def status():
    with connection() as db:
        count = db.execute(
            "SELECT COUNT(*) FROM attendance WHERE sync_status='Pending'"
        ).fetchone()[0]
    # No cloud endpoint is configured. Internet reachability is unknown.
    return {"online": None, "pending_count": count, "last_synced": None,
            "sync_configured": False}
