from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from typing import Annotated
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from IPython.display import Image, TextDisplayObject, display


load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

model = ChatOpenAI(model="gpt-4o", api_key=api_key)


class State(TypedDict):
    """
    State 클래스는 TypeDict를 상속 받습니다.
    속성:
        messages (Annoated[list[str], add_messages]): 메세지들은 "list" 타입을 가집니다.
        'add_messages' 함수는 이 상태 키가 어떻게 업데이트되어야 하는지를 정의합니다.
        (이 경우, 메세지를 덮어쓰는 대신 리스트에 추가합니다.)
    """

    messages: Annotated[list[str], add_messages]


def generate(state: State):
    """
    주어진 상태를 기반으로 챗봇의 응답 메세지를 생성합니다.

    매개변수:
    sate (State): 현재 대화 상태를 나타내는 객체로, 이전 메세지들이 포함되어 있습니다.

    반환값:
    dict: 모델이 생성한 응답 메세지를 포함하는 딕셔너리. 형식은 {"messages": [응답 메세지]} 입니다.
    """
    return {"messages": [model.invoke(state["messages"])]}


graph_builder = StateGraph(State)
graph_builder.add_node("generate", generate)
graph_builder.add_edge(START, "generate")
graph_builder.add_edge("generate", END)

graph = graph_builder.compile()

# try:
#     print("display graph")
#     print(TextDisplayObject(graph.get_graph().draw_ascii() ).data)
# except Exception:
#    pass
inputs = {"messages": [("human", "Hello, I am yooyoul")]}
# response = graph.invoke( {"messages": ["Hello, I am yooyoul"]} )
# print(type(response))
# print(response)
# response["messages"].append("Do you know my name?")
# response = graph.invoke(response)
# print(response)

for chunk, _ in graph.stream(inputs, stream_mode="messages"):
   print(chunk.content, end="") 

inputs = {"messages": [("human", "한국과 일본의 관계에 대해 알려줘")]}

for chunk, _ in graph.stream(inputs, stream_mode="messages"):
   print(chunk.content, end="") 