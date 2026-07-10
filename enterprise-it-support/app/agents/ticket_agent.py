import sqlite3
import uuid

DB = "data/support.db"


def create_ticket(question):

    ticket_id = f"INC-{uuid.uuid4().hex[:8].upper()}"

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tickets (ticket_id, question, status)
        VALUES (?, ?, ?)
        """,
        (ticket_id, question, "OPEN")
    )

    conn.commit()
    conn.close()

    return ticket_id


def close_ticket(ticket_id):

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE tickets
        SET status = ?
        WHERE ticket_id = ?
        """,
        ("CLOSED", ticket_id)
    )

    conn.commit()

    updated_rows = cursor.rowcount

    conn.close()

    if updated_rows == 0:
        return {
            "success": False,
            "message": "Ticket not found."
        }

    return {
        "success": True,
        "message": f"Ticket {ticket_id} closed successfully."
    }