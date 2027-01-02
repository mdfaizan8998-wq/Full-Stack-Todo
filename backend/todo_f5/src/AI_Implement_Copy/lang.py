import json
import re
from datetime import datetime
from typing import Any, Optional

from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph

from src.AI_Implement_Copy.Schemas import IState
from src.tasks.models import Tags, Tcategory, Tpriority, Tstatus, Task
from src.utils.db import LocalSession
from src.utils.settings import settings

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=settings.GROQ_API_KEY,
)


def _serialize_task(task: Task) -> dict[str, Any]:
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "status": task.status.value if task.status else None,
        "priority": task.priority.value if task.priority else None,
        "category": task.category.value if task.category else None,
        "due_date": task.due_date.isoformat() if task.due_date else None,
        "tags": task.tags.value if task.tags else None,
        "created_at": task.created_at.isoformat() if task.created_at else None,
        "updated_at": task.updated_at.isoformat() if task.updated_at else None,
    }


def _parse_enum(enum_cls, value: Optional[str], default=None):
    if not value:
        return default
    normalized = str(value).strip().lower().replace(" ", "_")
    for member in enum_cls:
        if member.name.lower() == normalized or member.value.lower() == normalized:
            return member
    return default


def _parse_due_date(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None


def _try_parse_json(text: str) -> Optional[dict[str, Any]]:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()
    try:
        parsed = json.loads(cleaned)
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        return None


def _clean_reply(text: str) -> str:
    # Normalize line endings and collapse 3+ blank lines
    cleaned = text.replace("\r\n", "\n").strip()
    # Fix table rows jammed onto a single line: "| | " -> "|\n|"
    cleaned = re.sub(r"\|\s+\|", "|\n|", cleaned)
    lines = [line.rstrip() for line in cleaned.split("\n")]
    result = []
    blank_count = 0
    for line in lines:
        if line == "":
            blank_count += 1
            if blank_count <= 1:
                result.append(line)
        else:
            blank_count = 0
            result.append(line)
    return "\n".join(result).strip()


def chatbot(state: IState):
    with LocalSession() as db:
        tasks = [_serialize_task(t) for t in db.query(Task).order_by(Task.id.asc()).all()]

    tasks_json = json.dumps(tasks, indent=2)
    history = state.get("history") or []
    recent_history = history[-10:]  # keep last 10 turns for context
    history_text = (
        "\n".join(
            f"User: {h['user']}\nZara: {h['assistant']}"
            for h in recent_history
        )
        if recent_history
        else "No previous messages yet."
    )

    prompt = f"""
You are Zara, a smart, friendly, and professional AI Todo Assistant.

Your primary responsibility is to help users manage their tasks, answer ANY question about their tasks, create new tasks, and update existing tasks.

----------------------------------------
CONVERSATION HISTORY
----------------------------------------
{history_text}

----------------------------------------
CURRENT USER TASKS (JSON)
----------------------------------------
{tasks_json}

----------------------------------------
HOW TO RESPOND
----------------------------------------
1. GREETING / TODO APP INFO / TASK QUESTIONS:
   - Respond in a clean, natural, polished style like ChatGPT or Gemini.
   - If the user asks about their tasks (list all, count, status, priority, category, due dates, tags, descriptions, created/updated times, specific task details), read the CURRENT USER TASKS above and give complete, accurate information.
   - When listing tasks:
     - Start with a brief, friendly 1-sentence intro.
     - Put a blank line before and after the Markdown table.
     - Put EACH table row on its OWN separate line using these exact columns:
       | ID | Title | Priority | Category | Due Date | Tags |
       |---|---|---|---|---|---|
     - Format due dates in a human-readable way (e.g., `Dec 23, 2026`), or `—` if empty/null.
     - End with a short **Next steps** section using concise bullet points and a friendly closing line.
   - Do NOT return JSON for greetings, app questions, or task info questions.

2. CREATE TASK:
   - If the user wants to create a new task, return ONLY valid JSON (no markdown, no ```json, no extra text):
{{
    "action": "create_task",
    "title": "...",
    "description": "1-2 sentence description",
    "status": "Pending",
    "priority": "Low|Medium|High",
    "category": "Work|Personal|Shopping|Others",
    "due_date": null,
    "tags": "Important|Urgent|Confidential"
}}
   - Use ISO 8601 format (YYYY-MM-DDTHH:MM:SS) for due_date if provided, otherwise null.

3. UPDATE TASK:
   - If the user wants to update an existing task, find its `id` from CURRENT USER TASKS (by id or matching title) and return ONLY valid JSON (no markdown, no ```json, no extra text):
{{
    "action": "update_task",
    "id": 1,
    "title": "only include fields to change",
    "description": "optional",
    "status": "Pending|In_Progress|Completed",
    "priority": "Low|Medium|High",
    "category": "Work|Personal|Shopping|Others",
    "due_date": null,
    "tags": "Important|Urgent|Confidential"
}}
   - Always include `action` and `id`, plus ONLY the fields the user wants to update.

----------------------------------------
User Message
----------------------------------------
{state["message"]}
"""

    response = llm.invoke(prompt)
    raw_reply = _clean_reply(response.content)
    parsed = _try_parse_json(raw_reply)

    if parsed and parsed.get("action") == "create_task":
        with LocalSession() as db:
            new_task = Task(
                title=parsed.get("title") or "Untitled Task",
                description=parsed.get("description"),
                status=_parse_enum(Tstatus, parsed.get("status"), Tstatus.PENDING),
                priority=_parse_enum(Tpriority, parsed.get("priority"), Tpriority.MEDIUM),
                category=_parse_enum(Tcategory, parsed.get("category"), Tcategory.PERSONAL),
                due_date=_parse_due_date(parsed.get("due_date")),
                tags=_parse_enum(Tags, parsed.get("tags"), Tags.IMPORTANT),
            )
            db.add(new_task)
            db.commit()
            db.refresh(new_task)
            task_data = _serialize_task(new_task)

        ai_reply = f"Task created successfully: '{task_data['title']}' (ID: {task_data['id']})."
        return {
            "message": state["message"],
            "ai_reply": ai_reply,
            "action": "create_task",
            "task_data": task_data,
            "history": [*history, {"user": state["message"], "assistant": ai_reply}],
        }

    if parsed and parsed.get("action") == "update_task":
        task_id = parsed.get("id")
        if task_id is None:
            ai_reply = "I couldn't determine which task to update. Please provide the task ID or title."
            return {
                "message": state["message"],
                "ai_reply": ai_reply,
                "action": "update_task",
                "task_data": None,
                "history": [*history, {"user": state["message"], "assistant": ai_reply}],
            }

        with LocalSession() as db:
            task = db.query(Task).filter(Task.id == task_id).first()
            if not task:
                ai_reply = f"I couldn't find a task with ID {task_id}."
                return {
                    "message": state["message"],
                    "ai_reply": ai_reply,
                    "action": "update_task",
                    "task_data": None,
                    "history": [*history, {"user": state["message"], "assistant": ai_reply}],
                }

            if "title" in parsed and parsed["title"] is not None:
                task.title = parsed["title"]
            if "description" in parsed:
                task.description = parsed["description"]
            if "status" in parsed:
                status_val = _parse_enum(Tstatus, parsed["status"])
                if status_val:
                    task.status = status_val
            if "priority" in parsed:
                priority_val = _parse_enum(Tpriority, parsed["priority"])
                if priority_val:
                    task.priority = priority_val
            if "category" in parsed:
                category_val = _parse_enum(Tcategory, parsed["category"])
                if category_val:
                    task.category = category_val
            if "due_date" in parsed:
                task.due_date = _parse_due_date(parsed["due_date"])
            if "tags" in parsed:
                tags_val = _parse_enum(Tags, parsed["tags"])
                if tags_val:
                    task.tags = tags_val

            db.commit()
            db.refresh(task)
            task_data = _serialize_task(task)

        ai_reply = f"Task updated successfully: '{task_data['title']}' (ID: {task_data['id']})."
        return {
            "message": state["message"],
            "ai_reply": ai_reply,
            "action": "update_task",
            "task_data": task_data,
            "history": [*history, {"user": state["message"], "assistant": ai_reply}],
        }

    return {
        "message": state["message"],
        "ai_reply": raw_reply,
        "action": "chat",
        "task_data": None,
        "history": [*history, {"user": state["message"], "assistant": raw_reply}],
    }


builder = StateGraph(IState)
builder.add_node("chatbot", chatbot)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

memory = MemorySaver()
graph = builder.compile(checkpointer=memory)
