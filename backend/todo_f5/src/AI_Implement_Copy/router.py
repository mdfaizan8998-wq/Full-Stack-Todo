from fastapi import APIRouter, status

from src.AI_Implement_Copy import controller
from src.AI_Implement_Copy.Schemas import AIResponseSchema, schema

ai = APIRouter(tags=["AI-Tasks Management (Copy)"])


@ai.post("/ai", status_code=status.HTTP_200_OK, response_model=AIResponseSchema)
def automate_tasks(body: schema):
    return controller.automate_tasks(body)
