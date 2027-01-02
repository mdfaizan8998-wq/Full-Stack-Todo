from src.AI_Implement.Schemas import schema
from src.AI_Implement.lang import graph
from sqlalchemy.orm import Session
from src.users.models import Users


def automate_tasks(body:schema,):
    
    result = graph.invoke({
        "message": body.message,
        "ai_reply":""

    })

    return{
        "message": body.message,
        "ai_response": result["ai_reply"]
    }