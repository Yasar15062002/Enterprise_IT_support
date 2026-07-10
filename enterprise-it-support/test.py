from app.graph.workflow import graph

response = graph.invoke(
    {
        "question": "SAP Production Server crashed."
    }
)

print(response)