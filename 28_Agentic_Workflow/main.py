from dotenv import load_dotenv
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model


load_dotenv()

llm = init_chat_model(
    model="gpt-4.1-mini",
    model_provider="openai"
)

class State(TypedDict):
    # Message have the type "list". The `add_message` function
    # in the annotation defines how the state key should be updated
    #(in the case, it appends messages to the list, rather than overwriting them)
    messages:Annotated[list, add_messages]

def chatbot(state:State):
    # print(f"Inside chatbot node\n\n: {state}")
    response = llm.invoke(state.get("messages"))
    return {"messages":[response]}

def samplenode(state: State):
    print(f"Inside sample node\n\n: {state}")
    return {"messages":["Sample node message"]}

graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("samplenode", samplenode)

# start edge
graph_builder.add_edge(START,"chatbot")
graph_builder.add_edge("chatbot","samplenode")
graph_builder.add_edge("samplenode",END)

graph = graph_builder.compile()
updated_state=graph.invoke(State({"messages":["Hi, My name is Jeet"]}))
# print("\n\nupdated",updated_start)
print("\n\n Final Message: ")
for message in updated_state["messages"]:
    print("-",message)
# state = {messages: ["Hey There"]}
# node runs: chatbot(state:["Hey There"]) -> ["Hi, This is a message from chatBot Node"]
# state: {messages: ["Hey There","Hi, This is a message from chatBot Node"]}
