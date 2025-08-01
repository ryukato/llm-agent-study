from langchain_openai import ChatOpenAI
from langchain_core.chat_history import (
    InMemoryChatMessageHistory,
    BaseChatMessageHistory,
)
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatOpenAI(model="gpt-4o")

store = {}


def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]


with_message_history = RunnableWithMessageHistory(model, get_session_history)

config = {"configurable": {"session_id": "abc2"}}

response = with_message_history.invoke(
    [HumanMessage(content="Hi, I am Yoonyoul")], config=config
)

print(response.content)

response = with_message_history.invoke(
    [HumanMessage(content="Do you know my name?")], config=config
)

print(response.content)

# with stream message

for r in with_message_history.stream(
   [
       HumanMessage(content="Please guess my nationality, and tell me the my country")
   ],
   config=config
):
    print(r.content, end="|")
