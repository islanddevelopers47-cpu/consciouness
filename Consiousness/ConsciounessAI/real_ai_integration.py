"""
Example: Integrating with Real AI APIs
This shows how to connect the system prompt and functions with actual AI providers.
"""

import json
import os
from typing import Dict, Any, List
from function_handler import FunctionHandler
from system_prompt import SYSTEM_PROMPT_JSON, OPENAI_FUNCTION_FORMAT, ANTHROPIC_FUNCTION_FORMAT

class RealAIAssistant:
    """
    AI Assistant that integrates with real AI APIs
    """
    
    def __init__(self, provider: str = "openai"):
        self.function_handler = FunctionHandler()
        self.provider = provider.lower()
        self.conversation_history = []
        
        # Initialize API clients (you'll need to install the respective packages)
        if self.provider == "openai":
            try:
                import openai
                self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            except ImportError:
                print("OpenAI package not installed. Run: pip install openai")
                self.client = None
        elif self.provider == "anthropic":
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
            except ImportError:
                print("Anthropic package not installed. Run: pip install anthropic")
                self.client = None
    
    def send_message(self, message: str) -> str:
        """
        Send a message to the AI and handle function calls
        
        Args:
            message: User message
            
        Returns:
            AI response after processing any function calls
        """
        self.conversation_history.append({"role": "user", "content": message})
        
        if self.provider == "openai":
            return self._handle_openai_conversation()
        elif self.provider == "anthropic":
            return self._handle_anthropic_conversation()
        else:
            return "Unsupported AI provider"
    
    def _handle_openai_conversation(self) -> str:
        """Handle conversation with OpenAI API"""
        if not self.client:
            return "OpenAI client not available"
        
        try:
            # Prepare messages with system prompt
            messages = [
                {"role": "system", "content": SYSTEM_PROMPT_JSON["content"]}
            ] + self.conversation_history
            
            # Make API call with function definitions
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=messages,
                functions=SYSTEM_PROMPT_JSON["functions"],
                function_call="auto",
                temperature=0.7
            )
            
            message = response.choices[0].message
            
            # Check if AI wants to call a function
            if message.function_call:
                # Execute the function
                function_name = message.function_call.name
                function_args = json.loads(message.function_call.arguments)
                
                function_result = self.function_handler.execute_function(
                    function_name, function_args
                )
                
                # Add function call and result to conversation
                self.conversation_history.append({
                    "role": "assistant",
                    "content": None,
                    "function_call": {
                        "name": function_name,
                        "arguments": message.function_call.arguments
                    }
                })
                
                self.conversation_history.append({
                    "role": "function",
                    "name": function_name,
                    "content": json.dumps(function_result)
                })
                
                # Get AI's response to the function result
                messages = [
                    {"role": "system", "content": SYSTEM_PROMPT_JSON["content"]}
                ] + self.conversation_history
                
                follow_up = self.client.chat.completions.create(
                    model="gpt-4",
                    messages=messages,
                    temperature=0.7
                )
                
                final_response = follow_up.choices[0].message.content
            else:
                final_response = message.content
            
            self.conversation_history.append({
                "role": "assistant", 
                "content": final_response
            })
            
            return final_response
            
        except Exception as e:
            return f"Error communicating with OpenAI: {str(e)}"
    
    def _handle_anthropic_conversation(self) -> str:
        """Handle conversation with Anthropic API"""
        if not self.client:
            return "Anthropic client not available"
        
        try:
            # Prepare tools for Anthropic
            tools = [
                {
                    "name": func["name"],
                    "description": func["description"],
                    "input_schema": func["parameters"]
                }
                for func in SYSTEM_PROMPT_JSON["functions"]
            ]
            
            # Make API call
            response = self.client.messages.create(
                model="claude-3-sonnet-20240229",
                system=SYSTEM_PROMPT_JSON["content"],
                messages=self.conversation_history,
                tools=tools,
                max_tokens=1000
            )
            
            response_content = ""
            
            # Process response content blocks
            for content_block in response.content:
                if content_block.type == "text":
                    response_content += content_block.text
                elif content_block.type == "tool_use":
                    # Execute the function
                    function_name = content_block.name
                    function_args = content_block.input
                    
                    function_result = self.function_handler.execute_function(
                        function_name, function_args
                    )
                    
                    # Add function result to response
                    response_content += f"\n\nFunction result: {json.dumps(function_result, indent=2)}"
            
            self.conversation_history.append({
                "role": "assistant",
                "content": response_content
            })
            
            return response_content
            
        except Exception as e:
            return f"Error communicating with Anthropic: {str(e)}"
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []


# Example usage
def demo_real_ai():
    """
    Demo with real AI APIs (requires API keys)
    """
    print("Real AI Assistant Demo")
    print("=" * 30)
    
    # Check for API keys
    has_openai = bool(os.getenv("OPENAI_API_KEY"))
    has_anthropic = bool(os.getenv("ANTHROPIC_API_KEY"))
    
    if not (has_openai or has_anthropic):
        print("No API keys found. Set OPENAI_API_KEY or ANTHROPIC_API_KEY environment variables.")
        return
    
    provider = "openai" if has_openai else "anthropic"
    assistant = RealAIAssistant(provider)
    
    test_messages = [
        "What's the weather like in San Francisco?",
        "Calculate the square root of 144 plus 25",
        "What time is it right now?"
    ]
    
    for message in test_messages:
        print(f"\nUser: {message}")
        response = assistant.send_message(message)
        print(f"Assistant: {response}")

def setup_instructions():
    """
    Print setup instructions for real AI integration
    """
    print("""
Setup Instructions for Real AI Integration:

1. Install AI provider packages:
   pip install openai anthropic

2. Set up API keys:
   # For OpenAI
   export OPENAI_API_KEY="your-openai-api-key"
   
   # For Anthropic
   export ANTHROPIC_API_KEY="your-anthropic-api-key"

3. Get API keys:
   - OpenAI: https://platform.openai.com/api-keys
   - Anthropic: https://console.anthropic.com/

4. Usage example:
   ```python
   from real_ai_integration import RealAIAssistant
   
   assistant = RealAIAssistant("openai")  # or "anthropic"
   response = assistant.send_message("What's the weather in Tokyo?")
   print(response)
   ```

Key Features:
- Automatic function calling
- Conversation history management
- Error handling
- Support for multiple AI providers
- Function result integration
""")

if __name__ == "__main__":
    setup_instructions()
    
    # Uncomment to run demo (requires API keys)
    # demo_real_ai()
