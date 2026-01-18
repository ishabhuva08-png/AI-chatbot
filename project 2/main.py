#Rule Based AI python Chatbot

import datetime
import time

name = input("Welcome!,Enter your name:")
presentHour = datetime.datetime.now().hour

if 5<= presentHour <=11:
    print("Good morning",name)
elif 11<= presentHour <= 17:
    print("Good afternoon",name)
elif 17<= presentHour <=20:
    print("Good Evening",name)
else:
    print("Good night",name)

print("Namsate! Welcome to rule based Chatbot")
print("You can ask me basic question,Type 'bye' to Exit from the bot")

# chatbot memory creation [dictionary of responses]

responses = {
    "hello":"Hi, Welcome.How can I help you?",
    "how are you":"I am very fine.Thank you.",
    "who are you": "I am smart AI chatbot.",
    "motivate me":"keep going .Every bug of your project makes you a better developer.",
    "happy" :"Great to hear that.",
    "what is function":"function is named,reusable block of organized code that performs a specific task."
}

#mehod/function to get respinse of chatbot
def getresponseofbot(userquestion):
    userquestion = userquestion.lower()
    for eachkey in responses:
        if eachkey in userquestion:
            return responses[eachkey]
    return "I am not able to tell that yet. I Will learn quickly "
    
#Take user input
while True:
    userinput = input("Please ask your question:")
    if "bye" in userinput.lower():
        print("Bot response: Goodbye! 👋")
        break
    reply = getresponseofbot(userinput)  
    print("Bot Response :",reply)