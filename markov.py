import random

class MarkovBot:
    def __init__(self):
        self.chain = {}

    def learn(self, text):
        words = text.lower().split()

        for i in range(len(words) - 1):
            word = words[i]
            next_word = words[i + 1]

            if word not in self.chain:
                self.chain[word] = []

            self.chain[word].append(next_word)

    def reply(self, message, length=10):
        # If the bot knows nothing yet
        if not self.chain:
            return "Teach me something first!"

        words = message.lower().split()

        # Start from the user's last word if possible
        if words and words[-1] in self.chain:
            current = words[-1]
        else:
            current = random.choice(list(self.chain.keys()))

        result = [current]

        for _ in range(length - 1):
            if current not in self.chain:
                break

            current = random.choice(self.chain[current])
            result.append(current)

        return " ".join(result)


bot = MarkovBot()

print("Markov Chatbot")
print("Type 'quit' to exit.")

while True:
    user = input("You: ")

    if user.lower() == "quit":
        break

    print("Bot:", bot.reply(user))

    # Learn from what the user says
    bot.learn(user)
