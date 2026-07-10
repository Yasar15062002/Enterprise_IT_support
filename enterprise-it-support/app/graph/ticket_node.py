from app.agents.ticket_agent import create_ticket

def ticket_node(state):

    ticket_id = create_ticket(
        state["question"]
    )

    state["ticket"] = {
        "ticket_id": ticket_id,
        "status": "OPEN"
    }

    state["answer"] = (
        "Your issue has been escalated.\n\n"
        f"Ticket ID : {ticket_id}"
    )

    return state

import sqlite3

DB = "data/support.db"

def close_ticket(ticket_id: str):

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE tickets
        SET status = ?
        WHERE ticket_id = ?
        """,
        (
            "CLOSED",
            ticket_id
        )
    )

    conn.commit()

    rows_updated = cursor.rowcount

    conn.close()

    if rows_updated == 0:
        return {
            "success": False,
            "message": "Ticket not found."
        }

    return {
        "success": True,
        "message": f"Ticket {ticket_id} closed successfully."
    }