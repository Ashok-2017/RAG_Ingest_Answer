from langchain.memory import ConversationSummaryBufferMemory

from langchain.chains import ConversationChain

from langchain_aws import ChatBedrockConverse

def demo_chatbot(messages):
    demo_llm=ChatBedrockConverse(
      credentials_profile_name='default',
      model='us.deepseek.r1-v1:0',
      temperature=0.1,
      max_tokens=1000)

    return demo_llm.invoke(messages)


def demo_memory():
    llm_data=demo_chatbot()
    memory=ConversationSummaryBufferMemory(llm=llm_data,max_token_limit=2000)
    return memory


def demo_conversation(input_text, memory):
    llm_chain_data=demo_chatbot(),
    llm_conversation=ConversationChain(llm=llm_chain_data, memory=memory, verbose=True)
    chat_reply=llm_conversation.invoke(input_text)

    return chat_reply['response']
    
    
   
   

   





