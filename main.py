from src.agents.fs_agent import fs_agent
from langchain_core.messages import HumanMessage

for step in fs_agent.stream(
    {
        "messages": [
            HumanMessage(
                content="Write a haiku about cats into a file called haiku.txt"
            )
        ]
    }
):
    print(step)
    print("---")
