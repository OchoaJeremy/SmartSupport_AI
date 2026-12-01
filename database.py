import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / "data" / "smartsupport.db"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            customer TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            summary TEXT NOT NULL,
            suggested_reply TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'En proceso',
            source TEXT NOT NULL DEFAULT 'demo'
        )
        """)

def create_ticket(customer, subject, message, analysis):
    with get_connection() as conn:
        cur = conn.execute("""
        INSERT INTO tickets (created_at, customer, subject, message, category, priority, summary, suggested_reply, source)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (datetime.now().strftime("%Y-%m-%d %H:%M"), customer, subject, message,
              analysis["category"], analysis["priority"], analysis["summary"],
              analysis["suggested_reply"], analysis.get("source", "demo")))
        return cur.lastrowid

def list_tickets(limit=100):
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM tickets ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]

def update_ticket_status(ticket_id, status):
    if status not in ("En proceso", "Resuelta"):
        raise ValueError("Estado no permitido")
    with get_connection() as conn:
        conn.execute("UPDATE tickets SET status=? WHERE id=?", (status, ticket_id))

def get_stats():
    with get_connection() as conn:
        total = conn.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        resolved = conn.execute("SELECT COUNT(*) FROM tickets WHERE status='Resuelta'").fetchone()[0]
        high = conn.execute("SELECT COUNT(*) FROM tickets WHERE priority='Alta'").fetchone()[0]
        by_category = conn.execute("SELECT category, COUNT(*) FROM tickets GROUP BY category ORDER BY COUNT(*) DESC").fetchall()
    return {"total": total, "resolved": resolved, "open": total-resolved, "high": high,
            "by_category": [(r[0], r[1]) for r in by_category]}
