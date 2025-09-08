import random
import json
from datetime import datetime

class SimpleAgent:
    def __init__(self, name="AI Assistant"):
        self.name = name
        self.memory = []
        self.responses = {
            "greeting": [
                "Hello! How can I help you today?",
                "Hi there! What would you like to know?",
                "Greetings! I'm here to assist you."
            ],
            "weather": [
                "I don't have access to real-time weather data, but I can help you with other questions!",
                "For weather information, I'd recommend checking a weather app or website.",
                "I'm not connected to weather services, but I'm happy to help with other topics!"
            ],
            "time": [
                f"The current time is {datetime.now().strftime('%H:%M:%S')}",
                f"It's {datetime.now().strftime('%I:%M %p')} right now",
                f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            ],
            "help": [
                "I can help you with basic questions, tell you the time, or just chat!",
                "Try asking me about the time, or just have a conversation with me.",
                "I'm a simple AI agent. Ask me anything and I'll do my best to respond!"
            ],
            "default": [
                "That's interesting! Tell me more.",
                "I see. Can you elaborate on that?",
                "That's a good point. What else would you like to discuss?",
                "I understand. Is there anything specific you'd like to know?"
            ]
        }
    
    def process_input(self, user_input):
        """Process user input and generate appropriate response"""
        # Store the conversation in memory
        self.memory.append({
            "timestamp": datetime.now().isoformat(),
            "user": user_input,
            "agent": None  # Will be filled after response
        })
        
        # Convert input to lowercase for easier matching
        input_lower = user_input.lower()
        
        # Determine response type based on keywords
        if any(word in input_lower for word in ["hello", "hi", "hey", "greetings"]):
            response_type = "greeting"
        elif any(word in input_lower for word in ["weather", "rain", "sunny", "temperature"]):
            response_type = "weather"
        elif any(word in input_lower for word in ["time", "clock", "hour", "minute"]):
            response_type = "time"
        elif any(word in input_lower for word in ["help", "what can you do", "capabilities"]):
            response_type = "help"
        else:
            response_type = "default"
        
        # Get random response from appropriate category
        response = random.choice(self.responses[response_type])
        
        # Update memory with the response
        self.memory[-1]["agent"] = response
        
        return response
    
    def get_memory(self):
        """Return conversation history"""
        return self.memory
    
    def clear_memory(self):
        """Clear conversation history"""
        self.memory = []
    
    def save_conversation(self, filename="conversation.json"):
        """Save conversation to a JSON file"""
        with open(filename, 'w') as f:
            json.dump(self.memory, f, indent=2)
        print(f"Conversation saved to {filename}")

def main():
    """Main function to run the agent"""
    print("🤖 Simple AI Agent Started!")
    print("Type 'quit', 'exit', or 'bye' to stop the conversation")
    print("Type 'memory' to see conversation history")
    print("Type 'save' to save conversation to file")
    print("Type 'clear' to clear memory")
    print("-" * 50)
    
    agent = SimpleAgent("SimpleBot")
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print(f"{agent.name}: Goodbye! It was nice chatting with you!")
            break
        elif user_input.lower() == 'memory':
            print("\n📝 Conversation History:")
            for i, entry in enumerate(agent.get_memory(), 1):
                print(f"{i}. You: {entry['user']}")
                print(f"   Bot: {entry['agent']}")
                print(f"   Time: {entry['timestamp']}")
                print()
        elif user_input.lower() == 'save':
            agent.save_conversation()
        elif user_input.lower() == 'clear':
            agent.clear_memory()
            print("Memory cleared!")
        elif user_input:
            response = agent.process_input(user_input)
            print(f"{agent.name}: {response}")

if __name__ == "__main__":
    main()