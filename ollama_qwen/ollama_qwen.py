from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory
import os

load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个AI助手，帮助用户进行连续对话。"),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])

llm = ChatOllama(
    model=os.getenv("OLLAMA_MODEL_NAME"),
    temperature=0.5,
    top_p=0.9,
    num_predict=2048
)

chain = prompt | llm

chatbot = RunnableWithMessageHistory(
    chain,
    get_session_history=lambda session_id: ChatMessageHistory(),
    input_messages_key="question",
    history_messages_key="chat_history",
)

def my_chat(question, session_id):
    for chunk in chatbot.stream(
        {"question": question},
        config={"configurable": {"session_id": session_id}}
    ):
        if chunk.content:
            yield chunk.content
