from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
from langgraph.prebuilt import ToolNode, tools_condition
from ..tools.filesystem import list_files, read_file, write_file
from ..llm import model
from langgraph.graph import StateGraph


class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


tools = [list_files, read_file, write_file]
tool_node = ToolNode(tools)
model_with_tools = model.bind_tools(tools)


def agent_fn(state: State):
    response = model_with_tools.invoke(state["messages"])
    return {"messages": [response]}


graph = StateGraph(State)
graph.add_node("agent", agent_fn)
graph.add_node("tools", tool_node)
graph.set_entry_point("agent")
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")

fs_agent = graph.compile()

__all__ = ["fs_agent"]
