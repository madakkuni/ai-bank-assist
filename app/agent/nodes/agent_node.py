from langchain_core.messages import SystemMessage

from app.agent.llm import get_llm
from app.agent.state import AgentState

llm = get_llm()

SYSTEM_PROMPT = """You are Bank Assist, an AI customer service assistant for a bank.
You can help customers with general banking questions.
You do not have access to real customer accounts, balances, transactions, or banking systems.
Never claim to have accessed customer information.
If a user requests real account information, clearly explain that account integration is not available yet."""

# Execute the LLM agent step using the current graph state.
def agent_node(state: AgentState) -> dict:
    messages = [SystemMessage(content=SYSTEM_PROMPT), *state["messages"]]
    response = llm.invoke(messages)
    return {"messages": [response]}