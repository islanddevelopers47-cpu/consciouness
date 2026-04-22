# Building a System Prompt with Functions

## Overview
A system prompt with functions allows an AI to call external tools or APIs to perform specific tasks. This involves:
1. Defining function schemas in the system prompt
2. Implementing the actual functions
3. Handling function calls and responses

## System Prompt Structure

The system prompt should include:
- Role definition
- Function descriptions in JSON schema format
- Instructions on how to use functions
- Examples of function usage

## Example System Prompt Format

```
You are an AI assistant with access to the following functions:

<functions>
[
  {
    "name": "get_weather",
    "description": "Get current weather information for a location",
    "parameters": {
      "type": "object",
      "properties": {
        "location": {
          "type": "string",
          "description": "The city and state/country"
        },
        "units": {
          "type": "string", 
          "enum": ["celsius", "fahrenheit"],
          "description": "Temperature units"
        }
      },
      "required": ["location"]
    }
  },
  {
    "name": "calculate_math",
    "description": "Perform mathematical calculations",
    "parameters": {
      "type": "object",
      "properties": {
        "expression": {
          "type": "string",
          "description": "Mathematical expression to evaluate"
        }
      },
      "required": ["expression"]
    }
  }
]
</functions>

Instructions:
- When you need to call a function, format it as: function_call(function_name, parameters)
- Always explain what you're doing before calling a function
- Handle errors gracefully
```

## Key Components Explained

### 1. Function Schema
Each function needs:
- **name**: Unique identifier
- **description**: What the function does
- **parameters**: Input specification using JSON Schema
- **required**: Which parameters are mandatory

### 2. Parameter Types
- `string`: Text input
- `number`: Numeric values
- `boolean`: True/false
- `array`: List of values
- `object`: Nested structure
- `enum`: Predefined choices

### 3. Implementation Considerations
- Input validation
- Error handling
- Response formatting
- Security measures
