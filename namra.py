def rice_dealer_chatbot():
    print("====================================")
    print("      Rice Dealer Career Chatbot    ")
    print("====================================")
    print("Type 'exit' to end the chat.\n")

    while True:
        user = input("You: ").lower()

        if user == "exit":
            print("Chatbot: Thank you for chatting. Goodbye!")
            break

        elif "profession" in user or "job" in user:
            print("Chatbot: My father works as a rice dealer in the grain market (galla mandi).")

        elif "rice dealer" in user:
            print("Chatbot: A rice dealer buys and sells rice in the market and to customers in different cities.")

        elif "work" in user or "do" in user:
            print("Chatbot: He buys rice from suppliers and sells it to customers in different cities.")

        elif "market" in user or "galla mandi" in user:
            print("Chatbot: Galla mandi is a grain market where rice and other food grains are traded.")

        elif "travel" in user or "cities" in user:
            print("Chatbot: He travels to different cities for buying rice and collecting payments.")

        elif "recovery" in user or "payment" in user:
            print("Chatbot: Recovery means collecting pending payments from customers in different cities.")

        elif "skills" in user:
            print("Chatbot: Important skills include honesty, communication, negotiation, and market knowledge.")

        elif "price" in user:
            print("Chatbot: Rice prices depend on market demand, supply, and the quality of rice.")

        elif "challenge" in user or "problem" in user:
            print("Chatbot: Challenges include price fluctuations, delayed payments, and market competition.")

        elif "success" in user:
            print("Chatbot: Success in this business comes from trust, experience, and good customer relationships.")

        elif "equipment" in user:
            print("Chatbot: Basic tools include weighing machines, storage bags, and transport vehicles.")

        elif "hello" in user or "hi" in user:
            print("Chatbot: Hello! I am a Rice Dealer Career Chatbot. Ask me about the profession, market, skills, travel, or payments.")

        else:
            print("Chatbot: I can answer questions about the rice dealer profession, market, skills, travel, prices, and payments.")


# Run the chatbot
if __name__ == "__main__":
    rice_dealer_chatbot()