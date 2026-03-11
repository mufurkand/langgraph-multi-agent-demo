from src.supervisor import supervisor_graph
from langchain_core.messages import HumanMessage

for step in supervisor_graph.stream(
    {
        "messages": [
            HumanMessage(
                content="Search for the latest Python release and save the version number to python_release.txt"
            )
        ],
        "next": "",
    }
):
    for node, update in step.items():
        print(f"\n[{node}]")
        for message in update["messages"]:
            message.pretty_print()
    print("---")
