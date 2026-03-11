from typing import Annotated, Literal, TypedDict, cast
from langgraph.graph.message import add_messages
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, ToolMessage
from .llm import model
from langgraph.graph import END, StateGraph
from .agents.fs_agent import fs_agent
from .agents.search_agent import search_agent
from langchain_core.tools import tool


class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    next: str


@tool
def invoke(next: Literal["fs_agent", "search_agent", "FINISH"], task: str):
    """
    Route to the next agent with a specific task.
    Use 'fs_agent' for file operations, 'search_agent' for web searches, and 'FINISH' when done.
    task: the specific instruction to give the agent
    """
    return


def route(state: State):
    return END if state["next"] == "FINISH" else state["next"]


tools = [invoke]
model_with_tools = model.bind_tools(tools)


def supervisor(state: State):
    response = model_with_tools.invoke(state["messages"])
    if not response.tool_calls:
        return {"messages": [response], "next": "FINISH"}
    next_agent = response.tool_calls[0]["args"]["next"]
    return {"messages": [response], "next": next_agent}


def run_fs_agent(state: State):
    last = cast(AIMessage, state["messages"][-1])
    tool_call = last.tool_calls[0]
    task = tool_call["args"]["task"]

    response = fs_agent.invoke({"messages": [HumanMessage(content=task)]})
    final = cast(AIMessage, response["messages"][-1])

    return {
        "messages": [ToolMessage(content=final.content, tool_call_id=tool_call["id"])]
    }


def run_search_agent(state: State):
    last = cast(AIMessage, state["messages"][-1])
    tool_call = last.tool_calls[0]
    task = tool_call["args"]["task"]

    response = search_agent.invoke({"messages": [HumanMessage(content=task)]})
    final = cast(AIMessage, response["messages"][-1])

    return {
        "messages": [ToolMessage(content=final.content, tool_call_id=tool_call["id"])]
    }


graph = StateGraph(State)
graph.add_node("supervisor", supervisor)
graph.add_node("fs_agent", run_fs_agent)
graph.add_node("search_agent", run_search_agent)
graph.set_entry_point("supervisor")
graph.add_conditional_edges("supervisor", route)
graph.add_edge("fs_agent", "supervisor")
graph.add_edge("search_agent", "supervisor")

supervisor_graph = graph.compile()

__all__ = ["supervisor_graph"]
