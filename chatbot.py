#with no history

# from dotenv import load_dotenv

# load_dotenv()

# from langchain.chat_models import init_chat_model

# model_mis = init_chat_model("mistral-small-2506")
# print("------------------Type 'exit' to quit.--------------")
# while True:
  
#   prompt= input("You : ")
#   if prompt.lower() == "exit":
#     print("Exiting the chatbot. Goodbye!")
#     break

#   response_mis = model_mis.invoke(prompt)
#   print("Bot: " +response_mis.content)






#basic history with roles--- problem with history is that it will keep on increasing and the model will have to process the entire history every time which can lead to increased latency and cost. To mitigate this, we can implement a sliding window approach where we only keep the most recent N messages in the history.
#this is short term memory
# from dotenv import load_dotenv

# load_dotenv()

# from langchain.chat_models import init_chat_model

# model_mis = init_chat_model("mistral-small-2506")
# messages=[]
# print("------------------Type 'exit' to quit.--------------")
# while True:
  
#   prompt= input("You : ")
#   messages.append({"role": "user", "content": prompt})
#   if prompt.lower() == "exit":
#     print("Exiting the chatbot. Goodbye!")
#     break

#   response_mis = model_mis.invoke(messages)
#   print("Bot: " +response_mis.content)
#   messages.append({"role": "assistant", "content": response_mis.content})




#system+user prompts with history
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

model_mis = init_chat_model("mistral-small-2506")


print("Choose ai personality:")
print("1. Funny")
print("2. Angry")
print("3. Sad")

choice = input("Enter your choice (1-3): ")

if choice == "1":
    system_message = SystemMessage(content="You are a funny ai agent. You respond with humor and jokes.")
elif choice == "2":
    system_message = SystemMessage(content="You are an angry ai agent. You respond aggressively and impatiently.")
else:
    system_message = SystemMessage(content="You are a sad ai agent. You respond in a depressed and emotional tone.")

messages=[
  system_message,
]
print("------------------Type 'exit' to quit.--------------")
while True:
  
  prompt= input("You : ")
  messages.append(HumanMessage(content=prompt))
  if prompt.lower() == "exit":
    print("Exiting the chatbot. Goodbye!")
    break

  response_mis = model_mis.invoke(messages)
  print("Bot: " +response_mis.content)
  messages.append(AIMessage(content=response_mis.content))