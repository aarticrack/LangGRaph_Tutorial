from langgraph.graph import StateGraph,START,END
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import MemorySaver

from dotenv import load_dotenv

from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph.message import add_messages
load_dotenv()

class ChatState(TypedDict):
    messages:Annotated[list[BaseMessage],add_messages]

llm=ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite-preview")


def chat_node(state:ChatState)->ChatState:
    messages=state['messages']

    response=llm.invoke(messages)

    return{'messages':[response]}
checkpointer=MemorySaver()
graph = StateGraph(ChatState)
graph.add_node("Chat_node",chat_node)

graph.add_edge(START, 'Chat_node')
graph.add_edge('Chat_node',END)

chatbot = graph.compile(checkpointer=checkpointer)

#initial_state={'messages':[HumanMessage(content='What is the Capital of India')]}

#result=chatbot.invoke(initial_state)['messages'][-1].content
thread_id='1'
while True:
    user_message=input("Type Here : ")
    

    if user_message.strip().lower() in ['exit','quit','bye']:
        break
    #print('You:',user_message)
    config={'configurable':{'thread_id':thread_id}}
    response=chatbot.invoke({'messages':[HumanMessage(content=user_message)]},config=config )
    print('AI : ',response['messages'][-1].content[0]['text'])

    #to check the chat history
    chatbot.get_state(config=config)








