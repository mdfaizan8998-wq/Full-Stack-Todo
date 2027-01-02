from src.AI_Implement_Copy.Schemas import schema
from src.AI_Implement_Copy.lang import graph


def automate_tasks(body: schema):
    config = {"configurable": {"thread_id": body.thread_id}}

    result = graph.invoke(
        {
            "message": body.message,
            "ai_reply": "",
            "action": None,
            "task_data": None,
        },
        config=config,
    )

    return {
        "message": body.message,
        "ai_response": result["ai_reply"],
        "action": result.get("action"),
        "task": result.get("task_data"),
        "thread_id": body.thread_id,
    }
