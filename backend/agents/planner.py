from rag.retriever import retrieve
from services.llm import call_llm

def plan_trip(data):
    destination = data["destination"]
    days = data["days"]
    budget = data["budget"]

    context = retrieve(destination)

    prompt = f"""
    You are a travel planner AI.

    Return response STRICTLY in JSON format:
    {{
        "itinerary": [],
        "budget": "",
        "tips": []
    }}

    Plan a {days}-day trip to {destination} under {budget}

    Context:
    {context}
    """

    return call_llm(prompt)