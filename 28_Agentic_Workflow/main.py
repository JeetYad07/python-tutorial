from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


class State(TypedDict):
    # Message have the type "list". The `add_message` function
    # in the annotation defines how the state key should be updated
    #(in the case, it appends messages to the list, rather than overwriting them)
    message=Annotated[list, add_messages]

def chatbot(state:State):
    print(f"Inside chatbot node\n\n: {state}")
    return {"messages:[Hi, This is a message from chatBot Node]"}

def samplenode(state: State):
    print(f"Inside sample node\n\n: {state}")
    return {"messages:[Sample node message]"}

graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("samplenode", samplenode)

# start edge
graph_builder.add_edge(START,"chatbot")
graph_builder.add_edge("chatbot","samplenode")
graph_builder.add_edge("samplenode",END)

graph = graph_builder.compile()
updated_start=graph.invoke(State({"messages":["Hi, My name is Jeet"]}))
print("\n\nupdated",updated_start)
# state = {messages: ["Hey There"]}
# node runs: chatbot(state:["Hey There"]) -> ["Hi, This is a message from chatBot Node"]
# state: {messages: ["Hey There","Hi, This is a message from chatBot Node"]}
