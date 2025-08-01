from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4o")

messages = [SystemMessage("You are assistant to help people.")]

while True:
    user_input = input("User: ")

    if user_input.lower() == "exit":
        break

    messages.append(HumanMessage(user_input))

    ai_response = llm.invoke(messages)

    messages.append(ai_response)

    print("AI: " + ai_response.content)
