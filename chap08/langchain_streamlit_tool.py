import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from datetime import datetime
import pytz

llm = ChatOpenAI(model="gpt-4o")


@tool
def get_current_time(timezone: str, location: str) -> str:
    """현재 시각을 반환하는 함수
    Args:
        timezone (str): 타임존(예: "Asia/Seoul"). 실제 존재해야 함.
        location (str): 지역명. 타임존은 모든 지명에 대응되지 않으므로 이후 llm 답변 생성에 사용됨

    """
    try:
        tz = pytz.timezone(timezone)
        now = datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
        location_and_local_time = f"{timezone} ({location}) current-time is {now}"
        print(location_and_local_time)
        return location_and_local_time
    except pytz.UnknownTimeZoneError:
        return f"Unknown timezone: {timezone}"


tools = [
    get_current_time,
]
tool_dict = {
    "get_current_time": get_current_time,
}

llm_with_tools = llm.bind_tools(tools)

def get_ai_response(messages):
    response = llm_with_tools.stream(messages)

    gathered = None
    
    for chunk in response:
        yield chunk

        if  gathered is None:
            gathered =  chunk
        else:
            gathered += chunk
    
    if gathered.tool_calls:
        st.session_state.messages.append(gathered)

        for tool_call in gathered.tool_calls:
            selected_tool = tool_dict[tool_call["name"]]
            tool_msg = selected_tool.invoke(tool_call)
            print(tool_msg, type(tool_msg))
            st.session_state.messages.append(tool_msg)
        
        for chunk in get_ai_response(st.session_state.messages):
            yield chunk


st.title("GPT-4o Lanchain Chat")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        SystemMessage("너는 사용자를 돕기 위해 최선을 다하는 인공지능 봇이야."),
        AIMessage("How can I help you?"),
    ]

for msg in st.session_state.messages:
    if msg.content:
        if isinstance(msg, SystemMessage):
            st.chat_message("system").write(msg.content)
        elif isinstance(msg, AIMessage):
            st.chat_message("assistant").write(msg.content)
        elif isinstance(msg, HumanMessage):
            st.chat_message("user").write(msg.content)
        elif isinstance(msg, ToolMessage):
            st.chat_message("tool").write(msg.content)

if prompt := st.chat_input():
    st.chat_message("user").write(prompt)

    st.session_state.messages.append(HumanMessage(prompt))

    response = get_ai_response(st.session_state["messages"])
    result = st.chat_message("assistant").write_stream(response)
    st.session_state["messages"].append(AIMessage(result))
