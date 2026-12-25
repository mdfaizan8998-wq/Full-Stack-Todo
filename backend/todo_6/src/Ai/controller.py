from src.Ai.schemas import AiSchema
from src.Ai.lang import graph
from src.users.controller import is_auth
from src.users.models import Users

from sqlalchemy.orm import Session

def chatbot(body:AiSchema,db:Session):


    # result = graph.invoke({"message":[msg.model_dump() for msg in body.message]
                           
    # })
    result = graph.invoke({"message":body.message})


    return (result["message"])
    