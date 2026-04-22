"""
AI Assistant Integration Example
This demonstrates how to integrate the system prompt with function handling
for a complete AI assistant implementation.
"""

import json
import re
from typing import Dict, Any, List, Optional
from function_handler import FunctionHandler
from system_prompt import SYSTEM_PROMPT, SYSTEM_PROMPT_JSON

class AIAssistant:
    """
    Complete AI Assistant with function calling capabilities
    """
    
    def __init__(self):
        self.function_handler = FunctionHandler()
        self.conversation_history = []
        self.system_prompt = SYSTEM_PROMPT
        
    def parse_function_call(self, text: str) -> Optional[Dict[str, Any]]:
        """
        Parse function calls from AI response text
        
        Args:
            text: AI response text that may contain function calls
            
        Returns:
            Dictionary with function name and parameters, or None if no function call
        """
        # Pattern to match: function_call("function_name", {"param": "value"})
        pattern = r'function_call\s*\(\s*["\']([^"\']+)["\']\s*,\s*(\{[^}]*\})\s*\)'
        match = re.search(pattern, text)
        
        if match:
            function_name = match.group(1)
            try:
                parameters = json.loads(match.group(2))
                return {
                    "function_name": function_name,
                    "parameters": parameters
                }
            except json.JSONDecodeError:
                return None
        return None
    
    def execute_function_from_text(self, text: str) -> Optional[Dict[str, Any]]:
        """
        Extract and execute function calls from AI response
        
        Args:
            text: AI response text
            
        Returns:
            Function execution result or None
        """
        function_call = self.parse_function_call(text)
        if function_call:
            return self.function_handler.execute_function(
                function_call["function_name"],
                function_call["parameters"]
            )
        return None
    
    def process_message(self, user_message: str) -> str:
        """
        Process a user message and return appropriate response
        This is a simplified version - in practice you'd integrate with an actual LLM
        
        Args:
            user_message: User's input message
            
        Returns:
            AI assistant response
        """
        # Store user message
        self.conversation_history.append({"role": "user", "content": user_message})
        
        # Simple pattern matching for demo purposes
        # In practice, you'd send this to an actual LLM with the system prompt
        response = self._generate_mock_response(user_message)
        
        # Check if response contains function calls
        function_result = self.execute_function_from_text(response)
        
        if function_result:
            if "error" in function_result:
                response += f"\n\nI encountered an error: {function_result['error']}"
            else:
                response += f"\n\nFunction result: {json.dumps(function_result, indent=2)}"
        
        # Store AI response
        self.conversation_history.append({"role": "assistant", "content": response})
        
        return response
    
    def _generate_mock_response(self, user_message: str) -> str:
        """
        Generate mock responses based on user input patterns
        In practice, this would be replaced with actual LLM API calls
        """
        message_lower = user_message.lower()
        
        if "weather" in message_lower:
            # Extract location from message (simple approach)
            location = "London, UK"  # Default
            if "in " in message_lower:
                parts = message_lower.split("in ")
                if len(parts) > 1:
                    location = parts[1].strip()
            
            return f'I\'ll get the weather information for you.\n\nfunction_call("get_weather", {{"location": "{location}", "units": "celsius"}})'
        
        elif any(word in message_lower for word in ["calculate", "math", "compute", "+", "-", "*", "/"]):
            # Extract mathematical expression
            # This is simplified - in practice you'd need better parsing
            expression = user_message
            for word in ["calculate", "compute", "what is", "what's"]:
                expression = expression.replace(word, "").strip()
            
            return f'I\'ll calculate that for you.\n\nfunction_call("calculate_math", {{"expression": "{expression}"}})'
        
        elif "time" in message_lower or "date" in message_lower:
            return 'I\'ll get the current time for you.\n\nfunction_call("get_current_time", {"format": "human"})'
        
        elif "search" in message_lower:
            query = user_message.replace("search for", "").replace("search", "").strip()
            return f'I\'ll search for that information.\n\nfunction_call("search_web", {{"query": "{query}", "num_results": 3}})'
        
        elif any(word in message_lower for word in ["open", "launch", "start"]) and any(word in message_lower for word in ["app", "application", "safari", "chrome", "firefox", "calculator", "textedit", "notes", "xcode", "vscode", "code"]):
            # Extract app name from message
            app_name = "Calculator"  # Default
            
            # Try to extract app name more intelligently
            for keyword in ["open", "launch", "start"]:
                if keyword in message_lower:
                    parts = user_message.lower().split(keyword)
                    if len(parts) > 1:
                        app_part = parts[1].strip()
                        # Remove common words
                        app_part = app_part.replace("app", "").replace("application", "").replace("the", "").strip()
                        if app_part:
                            app_name = app_part
                        break
            
            return f'I\'ll open {app_name} for you.\n\nfunction_call("open_app", {{"app_name": "{app_name}"}})'
        
        elif "list" in message_lower and ("app" in message_lower or "application" in message_lower):
            return 'I\'ll show you the available applications.\n\nfunction_call("list_applications", {"location": "Applications"})'
        
        else:
            return "I understand you're asking about something. Could you please specify if you need weather information, calculations, current time, or want me to search for something?"
    
    def get_conversation_context(self) -> List[Dict[str, str]]:
        """Get the full conversation history"""
        return [{"role": "system", "content": self.system_prompt}] + self.conversation_history
    
    def reset_conversation(self):
        """Reset the conversation history"""
        self.conversation_history = []


# Example usage and testing
def main():
    """Demonstrate the AI assistant"""
    assistant = AIAssistant()
    
    print("AI Assistant with Function Calling")
    print("=" * 40)
    
    # Test cases
    test_messages = [
        "What's the weather in New York?",
        "Calculate 15 * 8 + 25",
        "What time is it?",
        "Search for latest AI news",
        "Open Calculator app",
        "List all applications"
    ]
    
    for message in test_messages:
        print(f"\nUser: {message}")
        response = assistant.process_message(message)
        print(f"Assistant: {response}")
        print("-" * 40)
    
    # Show conversation history
    print("\nFull Conversation Context:")
    context = assistant.get_conversation_context()
    for msg in context:
        print(f"{msg['role'].upper()}: {msg['content'][:100]}...")

def interactive_demo():
    """Interactive demo of the AI assistant"""
    assistant = AIAssistant()
    
    print("AI Assistant with Function Calling - Interactive Demo")
    print("Type 'quit' to exit, 'reset' to clear conversation")
    print("=" * 50)
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() == 'quit':
            break
        elif user_input.lower() == 'reset':
            assistant.reset_conversation()
            print("Conversation reset.")
            continue
        elif not user_input:
            continue
        
        response = assistant.process_message(user_input)
        print(f"Assistant: {response}")

if __name__ == "__main__":
    # Run the demo
    main()
    
    # Uncomment to run interactive demo
    # interactive_demo()
