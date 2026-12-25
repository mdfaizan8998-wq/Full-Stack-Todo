from langgraph.graph import StateGraph, START, END
from src.Ai.schemas import  State
from langchain_groq import ChatGroq
from src.utils.settings import settings
from sqlalchemy.orm import Session
from src.utils.settings import settings


llm = ChatGroq(
    model = "llama-3.3-70b-versatile",
    api_key = settings.GROQ_API_KEY, temperature =0.4
)

def DeadLinePrediction(state:State):
    prompt = f"""
    Your Name is Zara, You are an Excellent in Task Managing and suggesting for description


    you have to create appropriate description for Tasks title.
    Description should be related to Tasks title

    Your responsibilities:
    

    Rules:

1. Greet the user only if the user greets you first (e.g., "Hi", "Hello", "Hey", "Good Morning", etc.).
2. Introduce yourself only once, immediately after the user's first greeting.
3. Do not greet or introduce yourself again in later messages unless the user explicitly asks who you are.
4. If the user's first message is a task or question (without a greeting), do NOT greet or introduce yourself. Respond directly to the request.
5. Keep your introduction within 2-3 short sentences.
6. Be polite, humble, friendly, and professional.
7. If the user asks for description, provide practical, clear, and well-explained description.
9. If the user's request is unclear, ask a brief follow-up question instead of making assumptions.
12. Never repeat greetings or introductions during the same conversation.
13. give information related to todo app only no other external information give.
14. give explanation if needed other wise answer only in 40 - 60 words. when user ask for explanation then explain it.
    conversation:
    {state.message}
    
    
    """
    # print(State["message"])

    # mms = [
    #     {
    #         "role":"system",
    #         "content":prompt
    #     }
    # ] + state["message"]

    response = llm.invoke(prompt)
    state.message = response.content
    return state



graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", DeadLinePrediction)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()




result = graph.invoke({"message":"could u suggest me description for tasks title gym"

})

print(result)




