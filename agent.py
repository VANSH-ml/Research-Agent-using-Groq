from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

load_dotenv()


@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression."""
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid mathematical expression"


llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

tools = [calculator]

agent = create_react_agent(
    model=llm,
    tools=tools
)

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What is 125 * 24?"
            }
        ]
    }
)

print(response["messages"][-1].content)