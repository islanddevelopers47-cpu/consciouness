# AI System Prompt with Functions

This project demonstrates how to build a comprehensive AI system prompt with function calling capabilities and implement the corresponding functions.

## Project Structure

```
ConsciounessAI/
├── system_prompt_example.md    # Explanation and overview
├── system_prompt.py           # Complete system prompt with function definitions
├── function_handler.py        # Function implementations
├── ai_assistant.py           # Complete AI assistant integration
├── real_ai_integration.py    # Real AI API integration examples
├── macos_app_demo.py         # macOS app control demonstration
├── test_system.py            # Comprehensive testing suite
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Key Components

### 1. System Prompt (`system_prompt.py`)
- Defines the AI's role and capabilities
- Includes function schemas in JSON format
- Provides usage guidelines and examples
- Compatible with multiple AI providers (OpenAI, Anthropic)

### 2. Function Handler (`function_handler.py`)
- Implements all the functions referenced in the system prompt
- Includes error handling and validation
- Provides a clean interface for function execution
- Functions included:
  - `get_weather()` - Weather information
  - `calculate_math()` - Mathematical calculations
  - `get_current_time()` - Current date/time
  - `search_web()` - Web search (mock implementation)
  - `open_app()` - **NEW**: Open macOS applications
  - `list_applications()` - **NEW**: List available macOS apps

### 3. AI Assistant (`ai_assistant.py`)
- Integrates system prompt with function handling
- Parses function calls from AI responses
- Manages conversation history
- Provides both programmatic and interactive interfaces

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. For weather functionality, get an API key from [OpenWeatherMap](https://openweathermap.org/api) and update `function_handler.py`:
```python
self.weather_api_key = "your_actual_api_key_here"
```

## Usage

### Basic Function Testing
```python
from function_handler import FunctionHandler

handler = FunctionHandler()

# Test weather function
result = handler.execute_function("get_weather", {
    "location": "Paris, France",
    "units": "celsius"
})
print(result)
```

### AI Assistant Demo
```python
from ai_assistant import AIAssistant

assistant = AIAssistant()
response = assistant.process_message("What's the weather in Tokyo?")
print(response)
```

### macOS App Control Demo
```python
from function_handler import FunctionHandler

handler = FunctionHandler()

# List available applications
apps = handler.execute_function("list_applications", {
    "location": "Applications"
})
print(f"Found {apps['summary']['total_apps']} apps")

# Open an application
result = handler.execute_function("open_app", {
    "app_name": "Calculator"
})
print(result)
```

### Interactive Demo
```bash
python macos_app_demo.py
```

## macOS App Control Functions

### open_app
Opens applications on macOS using the system's `open` command.

**Parameters:**
- `app_name` (required): Name of the application to open
- `wait_for_launch` (optional): Whether to wait for app to launch

**Supported app name mappings:**
- "safari" → "Safari"
- "chrome" → "Google Chrome"
- "vscode" → "Visual Studio Code" 
- "calculator" → "Calculator"
- And many more...

**Example usage:**
```python
# Simple app opening
handler.execute_function("open_app", {"app_name": "Safari"})

# With wait
handler.execute_function("open_app", {
    "app_name": "Xcode", 
    "wait_for_launch": True
})
```

### list_applications
Lists available applications on the system.

**Parameters:**
- `location` (optional): "Applications", "Utilities", or "All"
- `include_system` (optional): Include system apps

**Returns:**
- List of applications with names, paths, and versions
- Summary information
- Apps grouped by location

### AI Assistant Integration
The AI assistant can now respond to natural language requests:

- "Open Calculator" → Opens Calculator app
- "Launch Chrome" → Opens Google Chrome
- "List all applications" → Shows available apps
- "Start VS Code" → Opens Visual Studio Code

### Interactive Demo
```bash
python ai_assistant.py
```

## Function Schema Format

Each function in the system prompt follows this structure:

```json
{
  "name": "function_name",
  "description": "What the function does",
  "parameters": {
    "type": "object",
    "properties": {
      "param_name": {
        "type": "string|number|boolean|array|object",
        "description": "Parameter description",
        "enum": ["option1", "option2"],  // for restricted values
        "default": "default_value"       // optional default
      }
    },
    "required": ["required_param_names"]
  }
}
```

## Security Considerations

1. **Input Validation**: All functions validate their inputs
2. **Safe Evaluation**: Mathematical expressions use restricted evaluation
3. **API Security**: External API calls should use proper authentication
4. **Error Handling**: Comprehensive error handling prevents crashes

## Integration with AI Providers

### OpenAI GPT
```python
import openai
from system_prompt import OPENAI_FUNCTION_FORMAT

response = openai.ChatCompletion.create(**OPENAI_FUNCTION_FORMAT)
```

### Anthropic Claude
```python
import anthropic
from system_prompt import ANTHROPIC_FUNCTION_FORMAT

client = anthropic.Anthropic()
response = client.messages.create(**ANTHROPIC_FUNCTION_FORMAT)
```

## Extending the System

### Adding New Functions

1. **Define the function schema** in `system_prompt.py`:
```python
{
  "name": "new_function",
  "description": "Description of what it does",
  "parameters": {
    # parameter definition
  }
}
```

2. **Implement the function** in `function_handler.py`:
```python
def new_function(self, param1: str, param2: int = 10) -> Dict[str, Any]:
    try:
        # Implementation
        return {"result": "success"}
    except Exception as e:
        return {"error": str(e)}
```

3. **Add to the executor** in `function_handler.py`:
```python
def execute_function(self, function_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
    # ... existing code ...
    elif function_name == "new_function":
        return self.new_function(**parameters)
```

## Best Practices

1. **Clear Function Descriptions**: Make function purposes obvious
2. **Comprehensive Error Handling**: Always return error information
3. **Input Validation**: Validate all parameters before processing
4. **Consistent Return Format**: Use consistent response structures
5. **Security First**: Never execute unsafe code or operations
6. **Documentation**: Keep function schemas up to date

## Common Use Cases

- **Weather Bots**: Real-time weather information
- **Calculator Assistants**: Mathematical computations
- **Search Assistants**: Information retrieval
- **Time/Schedule Bots**: Date and time operations
- **API Integration**: External service connections

## Troubleshooting

### Function Not Found Error
- Check function name spelling in system prompt
- Ensure function is implemented in `function_handler.py`
- Verify function is added to the executor

### Parameter Validation Errors
- Check parameter types match schema
- Ensure required parameters are provided
- Validate parameter format and constraints

### API Integration Issues
- Verify API keys are correctly set
- Check network connectivity
- Review API rate limits and quotas

## License

This project is provided as an educational example. Feel free to use and modify for your projects.
