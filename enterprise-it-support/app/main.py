from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

from app.agents.ticket_agent import close_ticket
from app.graph.workflow import graph

app = FastAPI(
    title="Enterprise IT Support Assistant",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Enterprise IT Support Assistant API is running"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    response = graph.invoke(
        {
            "question": request.question
        }
    )

    return response

@app.put("/tickets/{ticket_id}/close")
def close_support_ticket(ticket_id: str):

    result = close_ticket(ticket_id)

    return result


@app.get("/tickets")
def get_tickets():

    conn = sqlite3.connect("data/support.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT ticket_id, question, status, created_at
        FROM tickets
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    tickets = []

    for row in rows:
        tickets.append({
            "ticket_id": row[0],
            "question": row[1],
            "status": row[2],
            "created_at": row[3]
        })

    return tickets