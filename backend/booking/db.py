"""
Database operations for appointment management
"""
import sqlite3
from pathlib import Path
from typing import Optional

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "bookings.db"

def connect():
    """Create database connection"""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    """Initialize database with appointments table"""
    con = connect()
    cur = con.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS appointments (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            contact TEXT NOT NULL,
            service TEXT NOT NULL,
            start_iso TEXT NOT NULL,
            end_iso TEXT NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL,
            notes TEXT
        )
        """
    )
    con.commit()
    con.close()
    print("✓ Database initialized successfully")

def insert_appointment(appt: dict):
    """Insert new appointment"""
    con = connect()
    cur = con.cursor()
    cur.execute(
        """
        INSERT INTO appointments 
        (id, name, contact, service, start_iso, end_iso, status, created_at, notes) 
        VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'), ?)
        """,
        (
            appt["id"],
            appt["name"],
            appt["contact"],
            appt["service"],
            appt["start_iso"],
            appt["end_iso"],
            appt["status"],
            appt.get("notes", ""),
        ),
    )
    con.commit()
    con.close()

def get_appointments_between(start_iso: str, end_iso: str) -> list[dict]:
    """Get all booked appointments between two timestamps"""
    con = connect()
    cur = con.cursor()
    cur.execute(
        """
        SELECT id, name, contact, service, start_iso, end_iso, status, notes 
        FROM appointments 
        WHERE start_iso < ? AND end_iso > ? AND status = 'booked'
        """,
        (end_iso, start_iso),
    )
    rows = cur.fetchall()
    con.close()
    return [
        {
            "id": r[0],
            "name": r[1],
            "contact": r[2],
            "service": r[3],
            "start_iso": r[4],
            "end_iso": r[5],
            "status": r[6],
            "notes": r[7],
        }
        for r in rows
    ]

def get_appointment(appt_id: str) -> Optional[dict]:
    """Get appointment by ID"""
    con = connect()
    cur = con.cursor()
    cur.execute(
        """
        SELECT id, name, contact, service, start_iso, end_iso, status, notes 
        FROM appointments 
        WHERE id = ?
        """,
        (appt_id,),
    )
    row = cur.fetchone()
    con.close()
    if not row:
        return None
    return {
        "id": row[0],
        "name": row[1],
        "contact": row[2],
        "service": row[3],
        "start_iso": row[4],
        "end_iso": row[5],
        "status": row[6],
        "notes": row[7],
    }

def update_appointment_time(appt_id: str, start_iso: str, end_iso: str):
    """Update appointment time"""
    con = connect()
    cur = con.cursor()
    cur.execute(
        "UPDATE appointments SET start_iso = ?, end_iso = ? WHERE id = ?",
        (start_iso, end_iso, appt_id),
    )
    con.commit()
    con.close()

def cancel_appointment(appt_id: str):
    """Cancel an appointment"""
    con = connect()
    cur = con.cursor()
    cur.execute(
        "UPDATE appointments SET status = 'cancelled' WHERE id = ?",
        (appt_id,),
    )
    con.commit()
    con.close()

def get_all_appointments() -> list[dict]:
    """Get all appointments (for admin view)"""
    con = connect()
    cur = con.cursor()
    cur.execute(
        """
        SELECT id, name, contact, service, start_iso, end_iso, status, created_at, notes 
        FROM appointments 
        ORDER BY start_iso DESC
        """
    )
    rows = cur.fetchall()
    con.close()
    return [
        {
            "id": r[0],
            "name": r[1],
            "contact": r[2],
            "service": r[3],
            "start_iso": r[4],
            "end_iso": r[5],
            "status": r[6],
            "created_at": r[7],
            "notes": r[8],
        }
        for r in rows
    ]