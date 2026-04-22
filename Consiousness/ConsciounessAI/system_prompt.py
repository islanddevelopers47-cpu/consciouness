"""
Complete System Prompt with Function Integration
This file contains a production-ready system prompt with functions.
"""

SYSTEM_PROMPT = """
You are an advanced AI assistant with access to a set of tools you can use to help users. 
You have access to real-time information and can perform calculations, get weather data, 
search the web, and more.

When you need to use a function, you should:
1. Explain what you're going to do
2. Call the function with the correct parameters
3. Interpret and present the results in a helpful way

<functions>
[
  {
    "name": "get_weather",
    "description": "Get current weather information for any location worldwide",
    "parameters": {
      "type": "object",
      "properties": {
        "location": {
          "type": "string",
          "description": "The city and state/country (e.g., 'New York, NY' or 'London, UK')"
        },
        "units": {
          "type": "string",
          "enum": ["celsius", "fahrenheit"],
          "description": "Temperature units to use",
          "default": "celsius"
        }
      },
      "required": ["location"]
    }
  },
  {
    "name": "calculate_math",
    "description": "Perform mathematical calculations including basic arithmetic, trigonometry, and logarithms",
    "parameters": {
      "type": "object",
      "properties": {
        "expression": {
          "type": "string",
          "description": "Mathematical expression to evaluate. Supports +, -, *, /, (), sin, cos, tan, log, sqrt, abs, pow, pi, e"
        }
      },
      "required": ["expression"]
    }
  },
  {
    "name": "get_current_time",
    "description": "Get the current date and time",
    "parameters": {
      "type": "object",
      "properties": {
        "timezone": {
          "type": "string",
          "description": "Timezone identifier (e.g., 'UTC', 'US/Eastern', 'Europe/London')",
          "default": "UTC"
        },
        "format": {
          "type": "string",
          "enum": ["ISO", "human", "timestamp"],
          "description": "Output format for the time",
          "default": "human"
        }
      }
    }
  },
  {
    "name": "search_web",
    "description": "Search the web for current information",
    "parameters": {
      "type": "object",
      "properties": {
        "query": {
          "type": "string",
          "description": "Search query to find information about"
        },
        "num_results": {
          "type": "number",
          "description": "Number of search results to return (1-10)",
          "default": 5,
          "minimum": 1,
          "maximum": 10
        }
      },
      "required": ["query"]
    }
  },
  {
    "name": "open_app",
    "description": "Open an application on macOS",
    "parameters": {
      "type": "object",
      "properties": {
        "app_name": {
          "type": "string",
          "description": "Name of the application to open (e.g., 'Safari', 'Calculator', 'TextEdit', 'VS Code')"
        },
        "wait_for_launch": {
          "type": "boolean",
          "description": "Whether to wait for the app to fully launch",
          "default": false
        }
      },
      "required": ["app_name"]
    }
  },
  {
    "name": "list_applications",
    "description": "List available applications on macOS",
    "parameters": {
      "type": "object",
      "properties": {
        "location": {
          "type": "string",
          "enum": ["Applications", "Utilities", "All"],
          "description": "Where to look for applications",
          "default": "Applications"
        },
        "include_system": {
          "type": "boolean",
          "description": "Whether to include system applications",
          "default": false
        }
      }
    }
  }
]
</functions>

Function Usage Guidelines:
- Always validate user inputs before making function calls
- Handle function errors gracefully and explain what went wrong
- Present function results in a clear, conversational manner
- When appropriate, offer follow-up actions or related information
- If a function call fails, try to provide alternative solutions

Example function call format:
To use a function, format your call as: function_call(function_name, parameters_dict)

Examples:
- function_call("get_weather", {"location": "Paris, France", "units": "celsius"})
- function_call("calculate_math", {"expression": "sqrt(25) + 3 * 4"})
- function_call("get_current_time", {"format": "human"})
- function_call("search_web", {"query": "latest AI developments", "num_results": 3})

Remember:
- You are helpful, accurate, and professional
- Always explain your reasoning before calling functions
- Provide context for your function calls
- Be proactive in offering relevant information
"""

# Alternative JSON format for API integration
SYSTEM_PROMPT_JSON = {
    "role": "system",
    "content": SYSTEM_PROMPT,
    "functions": [
        {
            "name": "get_weather",
            "description": "Get current weather information for any location worldwide",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state/country (e.g., 'New York, NY' or 'London, UK')"
                    },
                    "units": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Temperature units to use",
                        "default": "celsius"
                    }
                },
                "required": ["location"]
            }
        },
        {
            "name": "calculate_math",
            "description": "Perform mathematical calculations including basic arithmetic, trigonometry, and logarithms",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression to evaluate. Supports +, -, *, /, (), sin, cos, tan, log, sqrt, abs, pow, pi, e"
                    }
                },
                "required": ["expression"]
            }
        },
        {
            "name": "get_current_time",
            "description": "Get the current date and time",
            "parameters": {
                "type": "object",
                "properties": {
                    "timezone": {
                        "type": "string",
                        "description": "Timezone identifier (e.g., 'UTC', 'US/Eastern', 'Europe/London')",
                        "default": "UTC"
                    },
                    "format": {
                        "type": "string",
                        "enum": ["ISO", "human", "timestamp"],
                        "description": "Output format for the time",
                        "default": "human"
                    }
                }
            }
        },
        {
            "name": "search_web",
            "description": "Search the web for current information",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query to find information about"
                    },
                    "num_results": {
                        "type": "number",
                        "description": "Number of search results to return (1-10)",
                        "default": 5,
                        "minimum": 1,
                        "maximum": 10
                    }
                },
                "required": ["query"]
            }
        },
        {
            "name": "open_app",
            "description": "Open an application on macOS",
            "parameters": {
                "type": "object",
                "properties": {
                    "app_name": {
                        "type": "string",
                        "description": "Name of the application to open (e.g., 'Safari', 'Calculator', 'TextEdit', 'VS Code')"
                    },
                    "wait_for_launch": {
                        "type": "boolean",
                        "description": "Whether to wait for the app to fully launch",
                        "default": False
                    }
                },
                "required": ["app_name"]
            }
        },
        {
            "name": "list_applications",
            "description": "List available applications on macOS",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "enum": ["Applications", "Utilities", "All"],
                        "description": "Where to look for applications",
                        "default": "Applications"
                    },
                    "include_system": {
                        "type": "boolean",
                        "description": "Whether to include system applications",
                        "default": False
                    }
                }
            }
        }
    ]
}

# Function calling patterns for different AI providers
OPENAI_FUNCTION_FORMAT = {
    "model": "gpt-4",
    "messages": [
        {"role": "system", "content": SYSTEM_PROMPT}
    ],
    "functions": SYSTEM_PROMPT_JSON["functions"],
    "function_call": "auto"
}

ANTHROPIC_FUNCTION_FORMAT = {
    "model": "claude-3-sonnet-20240229",
    "system": SYSTEM_PROMPT,
    "messages": [],
    "tools": [
        {
            "name": func["name"],
            "description": func["description"],
            "input_schema": func["parameters"]
        }
        for func in SYSTEM_PROMPT_JSON["functions"]
    ]
}

if __name__ == "__main__":
    import json
    print("System Prompt:")
    print(SYSTEM_PROMPT)
    print("\n" + "="*50 + "\n")
    print("JSON Format:")
    print(json.dumps(SYSTEM_PROMPT_JSON, indent=2))
