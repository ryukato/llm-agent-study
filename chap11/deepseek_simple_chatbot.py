from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

llm = ChatOllama(model = "deepseek-r1:8b")

messages = [
    SystemMessage("You need to answer a question from a user in Korean")	
]

while True:
    user_input = input("You\t:").strip()

    if user_input in ["exit", "quit", "q"]:
        print("Goodbye")
        break

    messages.append(HumanMessage(user_input))

    response = llm.stream(messages)
    ai_message = None
    for chunk in response:
        print(chunk.content, end="")
        if ai_message is None:
            ai_message = chunk
        else:
            ai_message += chunk
    print("")
    message_only = ai_message.content.split("</think>")[1].strip()
    messages.append(AIMessage(message_only))
