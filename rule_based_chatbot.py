
import json
import random

class RuleBasedChatbot:
    def __init__(self, intents_file):
        with open(intents_file, 'r') as f:
            self.intents = json.load(f)

    def get_response(self, message):
        message = message.lower()
        for intent in self.intents['intents']:
            for pattern in intent['patterns']:
                if pattern.lower() in message:
                    return random.choice(intent['responses'])
        return "I am not sure how to respond to that."
