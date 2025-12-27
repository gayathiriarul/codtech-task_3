import nltk
from nltk.chat.util import Chat, reflections

pairs = [
    [r"hi|hello|hey", ["Hello!", "Hi there!", "Hey!"]],
    [r"how are you ?", ["I am fine. How can I help you?"]],
    [r"what is your name ?", ["I am an AI Chatbot created for internship."]],
    [r"what is nlp ?", ["NLP stands for Natural Language Processing."]],
    [r"bye|exit", ["Goodbye! Have a nice day."]]
]

chatbot = Chat(pairs, reflections)

print("AI Chatbot is running. Type 'exit' to stop.")
chatbot.converse()