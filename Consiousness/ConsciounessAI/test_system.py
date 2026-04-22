"""
Comprehensive Testing for System Prompt and Functions
This file contains tests for all components of the system.
"""

import json
import unittest
from function_handler import FunctionHandler
from ai_assistant import AIAssistant

class TestFunctionHandler(unittest.TestCase):
    """Test the function handler implementation"""
    
    def setUp(self):
        self.handler = FunctionHandler()
    
    def test_get_weather_mock(self):
        """Test weather function with mock data"""
        result = self.handler.execute_function("get_weather", {
            "location": "London, UK",
            "units": "celsius"
        })
        
        self.assertIsInstance(result, dict)
        self.assertIn("location", result)
        self.assertIn("temperature", result)
        self.assertEqual(result["units"], "celsius")
    
    def test_calculate_math_basic(self):
        """Test basic mathematical calculations"""
        test_cases = [
            ("2 + 3", 5),
            ("10 - 4", 6),
            ("5 * 6", 30),
            ("15 / 3", 5),
            ("2 * (3 + 4)", 14)
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = self.handler.execute_function("calculate_math", {
                    "expression": expression
                })
                self.assertNotIn("error", result)
                self.assertEqual(result["result"], expected)
    
    def test_calculate_math_advanced(self):
        """Test advanced mathematical functions"""
        test_cases = [
            ("sqrt(25)", 5.0),
            ("abs(-10)", 10),
            ("pow(2, 3)", 8),
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = self.handler.execute_function("calculate_math", {
                    "expression": expression
                })
                self.assertNotIn("error", result)
                self.assertAlmostEqual(result["result"], expected)
    
    def test_calculate_math_security(self):
        """Test that dangerous expressions are rejected"""
        dangerous_expressions = [
            "__import__('os').system('ls')",
            "exec('print(1)')",
            "eval('1+1')",
            "open('/etc/passwd')"
        ]
        
        for expression in dangerous_expressions:
            with self.subTest(expression=expression):
                result = self.handler.execute_function("calculate_math", {
                    "expression": expression
                })
                self.assertIn("error", result)
    
    def test_get_current_time(self):
        """Test current time function"""
        result = self.handler.execute_function("get_current_time", {
            "format": "human"
        })
        
        self.assertNotIn("error", result)
        self.assertIn("current_time", result)
        self.assertIn("timestamp", result)
        self.assertEqual(result["format"], "human")
    
    def test_search_web(self):
        """Test web search function (mock)"""
        result = self.handler.execute_function("search_web", {
            "query": "test query",
            "num_results": 3
        })
        
        self.assertNotIn("error", result)
        self.assertIn("results", result)
        self.assertEqual(len(result["results"]), 3)
        self.assertEqual(result["query"], "test query")
    
    def test_unknown_function(self):
        """Test handling of unknown function calls"""
        result = self.handler.execute_function("unknown_function", {})
        self.assertIn("error", result)
        self.assertIn("Unknown function", result["error"])
    
    def test_list_applications(self):
        """Test listing applications function"""
        result = self.handler.execute_function("list_applications", {
            "location": "Applications"
        })
        
        self.assertNotIn("error", result)
        self.assertIn("applications", result)
        self.assertIn("summary", result)
        self.assertIsInstance(result["applications"], list)
    
    def test_open_app_invalid(self):
        """Test opening a non-existent application"""
        result = self.handler.execute_function("open_app", {
            "app_name": "NonExistentApp12345"
        })
        
        # Should return an error for non-existent apps
        self.assertIn("error", result)


class TestAIAssistant(unittest.TestCase):
    """Test the AI assistant integration"""
    
    def setUp(self):
        self.assistant = AIAssistant()
    
    def test_parse_function_call(self):
        """Test function call parsing"""
        test_cases = [
            (
                'function_call("get_weather", {"location": "Paris", "units": "celsius"})',
                {"function_name": "get_weather", "parameters": {"location": "Paris", "units": "celsius"}}
            ),
            (
                'function_call("calculate_math", {"expression": "2+2"})',
                {"function_name": "calculate_math", "parameters": {"expression": "2+2"}}
            ),
            (
                "No function call here",
                None
            )
        ]
        
        for text, expected in test_cases:
            with self.subTest(text=text):
                result = self.assistant.parse_function_call(text)
                self.assertEqual(result, expected)
    
    def test_weather_message_processing(self):
        """Test processing weather-related messages"""
        response = self.assistant.process_message("What's the weather in Tokyo?")
        
        self.assertIn("weather", response.lower())
        self.assertIn("function_call", response)
        self.assertIn("Function result", response)
    
    def test_math_message_processing(self):
        """Test processing math-related messages"""
        response = self.assistant.process_message("Calculate 5 * 8")
        
        self.assertIn("calculate", response.lower())
        self.assertIn("function_call", response)
    
    def test_conversation_history(self):
        """Test conversation history management"""
        initial_length = len(self.assistant.conversation_history)
        
        self.assistant.process_message("Test message")
        
        # Should have user message and assistant response
        self.assertEqual(len(self.assistant.conversation_history), initial_length + 2)
        self.assertEqual(self.assistant.conversation_history[-2]["role"], "user")
        self.assertEqual(self.assistant.conversation_history[-1]["role"], "assistant")
    
    def test_reset_conversation(self):
        """Test conversation reset functionality"""
        self.assistant.process_message("Test message")
        self.assertGreater(len(self.assistant.conversation_history), 0)
        
        self.assistant.reset_conversation()
        self.assertEqual(len(self.assistant.conversation_history), 0)


class TestSystemPromptStructure(unittest.TestCase):
    """Test the system prompt structure and format"""
    
    def test_system_prompt_import(self):
        """Test that system prompt imports correctly"""
        from system_prompt import SYSTEM_PROMPT, SYSTEM_PROMPT_JSON
        
        self.assertIsInstance(SYSTEM_PROMPT, str)
        self.assertIsInstance(SYSTEM_PROMPT_JSON, dict)
        self.assertIn("functions", SYSTEM_PROMPT_JSON)
    
    def test_function_schema_structure(self):
        """Test that function schemas have required fields"""
        from system_prompt import SYSTEM_PROMPT_JSON
        
        for function in SYSTEM_PROMPT_JSON["functions"]:
            self.assertIn("name", function)
            self.assertIn("description", function)
            self.assertIn("parameters", function)
            
            # Check parameters structure
            params = function["parameters"]
            self.assertIn("type", params)
            self.assertIn("properties", params)
            
            # If required field exists, it should be a list
            if "required" in params:
                self.assertIsInstance(params["required"], list)


def run_performance_tests():
    """Run performance tests for function execution"""
    import time
    
    handler = FunctionHandler()
    
    print("Performance Tests")
    print("=" * 20)
    
    # Test calculation performance
    start_time = time.time()
    for i in range(100):
        handler.execute_function("calculate_math", {"expression": f"{i} + {i*2}"})
    calc_time = time.time() - start_time
    print(f"100 calculations: {calc_time:.3f} seconds")
    
    # Test time function performance
    start_time = time.time()
    for i in range(100):
        handler.execute_function("get_current_time", {"format": "human"})
    time_time = time.time() - start_time
    print(f"100 time calls: {time_time:.3f} seconds")
    
    # Test weather function performance
    start_time = time.time()
    for i in range(10):
        handler.execute_function("get_weather", {"location": f"City{i}"})
    weather_time = time.time() - start_time
    print(f"10 weather calls: {weather_time:.3f} seconds")


def run_integration_tests():
    """Run integration tests"""
    print("Integration Tests")
    print("=" * 20)
    
    assistant = AIAssistant()
    
    # Test complete workflow
    test_messages = [
        "What's the weather in Berlin?",
        "Calculate sqrt(16) + 10",
        "What time is it?",
        "Search for Python tutorials"
    ]
    
    for i, message in enumerate(test_messages, 1):
        print(f"\nTest {i}: {message}")
        response = assistant.process_message(message)
        
        # Check that response contains function call and result
        has_function_call = "function_call" in response
        has_result = "Function result" in response or "error" in response.lower()
        
        print(f"  Function call detected: {has_function_call}")
        print(f"  Result provided: {has_result}")
        
        if not (has_function_call and has_result):
            print(f"  ⚠️  Integration test {i} may have issues")
        else:
            print(f"  ✅ Integration test {i} passed")


if __name__ == "__main__":
    # Run unit tests
    print("Running Unit Tests...")
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    print("\n" + "="*50 + "\n")
    
    # Run performance tests
    run_performance_tests()
    
    print("\n" + "="*50 + "\n")
    
    # Run integration tests
    run_integration_tests()
