from transformers import pipeline

# Load transformer model
chatbot = pipeline("question-answering")

# Simple FAQ knowledge base
CONTEXT = """
Welcome to XYZ Support. We offer cloud storage, email hosting, and online collaboration tools.
Support hours are 9 AM to 6 PM, Monday to Saturday. Contact billing@xyz.com for billing-related queries.
"""

# Chat loop
print("XYZ Chatbot: Ask your question (type 'exit' to quit)\n")
while True:
    question = input("You: ")
    if question.lower() in ['exit', 'quit']:
        print("XYZ Chatbot: Goodbye!")
        break

    result = chatbot(question=question, context=CONTEXT)
    print("XYZ Chatbot:", result['answer'], "\n")
