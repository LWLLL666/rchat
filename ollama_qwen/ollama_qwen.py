from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_community.chat_message_histories import  ChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory
import os

#1.构建提示词模板
prompt_template = ChatPromptTemplate.from_messages([
  ("system","你是一个AI助手，帮助用户回答问题。"),
  ("human","{question}")
  ])

# prompt_template = ChatPromptTemplate.from_messages([
# ('system', '你是一个优秀的AI助手，能够根据用户的问题和历史记录回答问题'),
# MessagesPlaceholder(variable_name='chat_history'),
# ('human', '''用户问题：{question},请基于上述内容作答，不要编造信息。''')
# ])

#2.初始化模型
load_dotenv()
llm = ChatOllama(
  model=os.getenv("OLLAMA_MODEL_NAME")
  , temperature=0.5
  , top_p=0.9
  , num_predict=2048)

# 提示词模板传给模型
# 管道操作符 | （链）
chain = prompt_template | llm

#空字典存放会话session_id chathistory
session = {}

def get_history(session_id):
  if session_id not in session:
    session[session_id] = ChatMessageHistory()
  return session[session_id]

chatbot = RunnableWithMessageHistory(
  #链
  chain,
  # 传入会话session_id和历史记录
  get_session_history=get_history,
  # 指定用户输入key
  input_messages_key="question",
  # 输出结果key
  history_messages_key='chat_history',
  Verbose=True
)

def my_chat(question, session_id):
  for chunk in chatbot.stream(
  input={"question": question},
  config={"configurable": {"session_id": session_id}}):
    # content = chunk.content
    # print(content, end='', flush=True)
    if chunk.content:
      yield chunk.content


# def my_chat(question):
#   for chunk in chain.stream({"question": question}):
#     content = chunk.content
#     print(content, end="", flush=True)

if __name__ == '__main__':
  my_chat("机器学习的定义", 1)
  my_chat("我刚刚问的什么问题", 1)