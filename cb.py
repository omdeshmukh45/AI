print("===== SMART CHATBOT =====")

name = input("Enter your name: ")

print("Hello", name)
print("Ask about: course, fees, duration, contact")
print("Type bye to exit")

while True:

    user = input(name + ": ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! 😊")

    elif user == "course":
        print("Bot: We offer Python, AI & DS, and Web Development.")

    elif user == "fees":
        print("Bot: Fees start from Rs. 50,000.")

    elif user == "duration":
        print("Bot: Course duration is 6 months.")

    elif user == "contact":
        print("Bot: Contact: +91 9876543210")

    elif user == "bye":
        print("Bot: Goodbye", name)
        break

    else:
        print("Bot: Sorry, I don't understand.")