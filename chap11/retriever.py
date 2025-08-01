from langchain_openai import OpenAIEmbeddings
from langchain_ollama import ChatOllama
from langchain_chroma import Chroma
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser # string output parser
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
embedding = OpenAIEmbeddings(model="text-embedding-3-large", api_key=api_key)
# llm = ChatOpenAI(model="gpt-4o")
llm = ChatOllama(model="deepseek-r1:8b")

# load Chroma store
print("Loading existing Chroma store")
persist_directory = "/Users/yoonyoulyoo/DEV/study/llm-agent/llm-agent/chap09/data/chroma_store"

vectorstore = Chroma(
    persist_directory=persist_directory,
    embedding_function=embedding
)

# create retreiver, k is amount of documents to return (Default: 4)
retreiver = vectorstore.as_retriever(k=3)

# create document chain
question_answering_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "사용자의 질문에 대해 아래의 context에 기반하여 답변해주세요.:\n\n{context}",
        ),
        MessagesPlaceholder(variable_name="messages")
    ]
)

document_chain = create_stuff_documents_chain(llm=llm, prompt=question_answering_prompt) | StrOutputParser()

# query augmentation chain
query_augmentation_prompt = ChatPromptTemplate.from_messages(
    [
        MessagesPlaceholder(variable_name="messages"), # previous chat history
        (
            "system",
            "기존의 대화 내용을 활용하여 사용자가 질문한 의도를 파악해서 한 문장의 명료한 질문으로 변환해주세요. 대명사나, 이, 저, 그와 같은 표현을 명확한 명사로 표현해주세요. :\n\n{query}"
        ),
    ]
)

query_augmentation_chain = query_augmentation_prompt | llm | StrOutputParser()
