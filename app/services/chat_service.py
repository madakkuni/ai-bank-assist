from app.agent.graph import graph


class ChatService:

    # Invoke the LangGraph with the user's message and return the final response.
    def chat(self, message: str) -> str:
        result = graph.invoke({"messages": [{"role": "user", "content": message}]})
        return result["messages"][-1].content