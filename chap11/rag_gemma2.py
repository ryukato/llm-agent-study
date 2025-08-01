
import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

import retriever_gemma2 as retriever

# llm = ChatOpenAI(model="gpt-4o")
llm = ChatOllama(model="gemma2:9b")


def get_ai_response(messages, docs):
    response = retriever.document_chain.stream({"messages": messages, "context": docs})

    for chunk in response:
        yield chunk


# stream app title
st.title("Gemma2-9B Langchain Chat")

# add messages to st session_state
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        SystemMessage("당신은 문서에 기반해 답변하는 도시 정책 전문가입니다.")
    ]

# print message on st
for msg in st.session_state.messages:
    if msg.content:
        if isinstance(msg, SystemMessage):
            st.chat_message("system").write(msg.content)
        elif isinstance(msg, AIMessage):
            st.chat_message("assistant").write(msg.content)
        elif isinstance(msg, HumanMessage):
            st.chat_message("user").write(msg.content)

# handle user's input
if prompt := st.chat_input():
    st.chat_message("user").write(prompt)  # print user's input message
    st.session_state.messages.append(HumanMessage(prompt))

    print("user\t:", prompt)
    augmented_query = retriever.query_augmentation_chain.invoke(
        {
            "messages": st.session_state.messages,
            "query": prompt,
        }
    )
    print("augmented_query\t", augmented_query)

    print("Searching documents")
    docs = retriever.retreiver.invoke(f"{prompt}\n{augmented_query}")

    for doc in docs:
        print("------------------")
        print(doc) 

        with st.expander(f"**문서:** {doc.metadata.get('source', '알수없음')}"):
            # display name and information of the file
            st.write(f"**page:**{doc.metadata.get('page', '')}")
            st.write(doc.page_content)

    with st.spinner(f"AI가 답변을 준비 중입니다... '{augmented_query}'"):
        response = get_ai_response(st.session_state.messages, docs)
        result = st.chat_message("assistant").write_stream(response)
    st.session_state.messages.append(AIMessage(result))
