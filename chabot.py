import random
import datetime

class EnhancedChatbot:
    def __init__(self):
        self.name = "ChatBot"
        self.responses = {
            'greeting': {
                'patterns': ['hello', 'hi', 'hey', 'greetings'],
                'responses': ['Hello!', 'Hi there!', 'Hey! How can I help you?']
            },
            'feeling': {
                'patterns': ['how are you', 'how do you feel'],
                'responses': ["I'm doing great! Thanks for asking!", "I'm functioning perfectly!"]
            },
            'name': {
                'patterns': ['what is your name', 'who are you'],
                'responses': ["I'm ChatBot, your virtual assistant!", "You can call me ChatBot!"]
            },
            'time': {
                'patterns': ['what time', 'current time'],
                'responses': [f"The current time is {datetime.datetime.now().strftime('%H:%M')}"]
            },
            'date': {
                'patterns': ['what date', 'today\'s date'],
                'responses': [f"Today's date is {datetime.datetime.now().strftime('%Y-%m-%d')}"]
            },
            'joke': {
                'patterns': ['tell me a joke', 'make me laugh'],
                'responses': [
                    "Why don't scientists trust atoms? Because they make up everything!",
                    "Why did the scarecrow win an award? He was outstanding in his field!",
                    "I told my computer I needed a break, and it said, 'I'll byte you later!'"
                ]
            },
            'weather': {
                'patterns': ['weather', 'temperature'],
                'responses': ["I'm sorry, I don't have access to real-time weather data."]
            },
            'goodbye': {
                'patterns': ['bye', 'exit', 'quit', 'goodbye'],
                'responses': ['Goodbye!', 'See you later!', 'Take care!']
            }
        }
    
    def find_intent(self, user_input):
        user_input = user_input.lower()
        
        for intent, data in self.responses.items():
            for pattern in data['patterns']:
                if pattern in user_input:
                    return intent
        return None
    
    def get_response(self, user_input):
        intent = self.find_intent(user_input)
        
        if intent:
            return random.choice(self.responses[intent]['responses'])
        else:
            return self.get_fallback_response()
    
    def get_fallback_response(self):
        fallback_responses = [
            "I'm not sure I understand. Could you rephrase that?",
            "That's interesting! Tell me more.",
            "I'm still learning. Could you try asking something else?",
            "I don't have an answer for that right now."
        ]
        return random.choice(fallback_responses)
    
    def chat(self):
        print(f"{self.name}: Hello! I'm your chatbot assistant. How can I help you today?")
        print(f"{self.name}: Type 'bye' at any time to exit.\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    print(f"{self.name}: Please type something!")
                    continue
                
                # Check for exit conditions
                if any(word in user_input.lower() for word in ['bye', 'exit', 'quit', 'goodbye']):
                    print(f"{self.name}: {random.choice(self.responses['goodbye']['responses'])}")
                    break
                
                response = self.get_response(user_input)
                print(f"{self.name}: {response}\n")
                
            except KeyboardInterrupt:
                print(f"\n{self.name}: Goodbye! Thanks for chatting!")
                break
            except Exception as e:
                print(f"{self.name}: Sorry, something went wrong. Let's try again.")
                continue

# Run the enhanced chatbot
if __name__ == "__main__":
    bot = EnhancedChatbot()
    bot.chat()