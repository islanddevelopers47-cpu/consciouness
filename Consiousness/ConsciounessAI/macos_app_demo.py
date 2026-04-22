"""
macOS App Control Demo
This demonstrates the new macOS application control functions added to the AI assistant.
"""

import json
from function_handler import FunctionHandler
from ai_assistant import AIAssistant

def demo_app_functions():
    """
    Demonstrate the new macOS app control functions
    """
    print("🍎 macOS App Control Functions Demo")
    print("=" * 50)
    
    handler = FunctionHandler()
    
    # 1. List available applications
    print("\n1️⃣  Listing Available Applications")
    print("-" * 30)
    
    apps_result = handler.execute_function("list_applications", {
        "location": "Applications"
    })
    
    if "applications" in apps_result:
        print(f"Found {apps_result['summary']['total_apps']} applications:")
        
        # Show first 10 apps
        for i, app in enumerate(apps_result["applications"][:10], 1):
            version = f" (v{app['version']})" if 'version' in app else ""
            print(f"  {i:2d}. {app['name']}{version}")
        
        if len(apps_result["applications"]) > 10:
            print(f"  ... and {len(apps_result['applications']) - 10} more")
    
    # 2. Demonstrate app opening
    print("\n2️⃣  Opening Applications")
    print("-" * 30)
    
    # Test apps to open (safe ones that won't interfere)
    test_apps = ["Calculator", "TextEdit"]
    
    for app_name in test_apps:
        print(f"\nOpening {app_name}...")
        result = handler.execute_function("open_app", {
            "app_name": app_name
        })
        
        if result.get("success"):
            print(f"✅ {result['message']}")
            print(f"   Method: {result['method']}")
        else:
            print(f"❌ Error: {result.get('error', 'Unknown error')}")
    
    # 3. Test app name mappings
    print("\n3️⃣  Testing App Name Mappings")
    print("-" * 30)
    
    mapped_names = {
        "safari": "Safari",
        "chrome": "Google Chrome", 
        "vscode": "Visual Studio Code",
        "calculator": "Calculator"
    }
    
    for user_name, actual_name in mapped_names.items():
        print(f"'{user_name}' → '{actual_name}'")

def demo_ai_assistant():
    """
    Demonstrate the AI assistant with app control
    """
    print("\n\n🤖 AI Assistant with App Control Demo")
    print("=" * 50)
    
    assistant = AIAssistant()
    
    # Test various app-related queries
    test_queries = [
        "List all applications",
        "Open Calculator",
        "Launch Safari browser",
        "Start VS Code",
        "Open Chrome app"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{i}. User: {query}")
        print("   " + "-" * 40)
        
        response = assistant.process_message(query)
        
        # Extract just the initial response and function call
        lines = response.split('\n')
        initial_response = lines[0]
        function_call_line = ""
        
        for line in lines:
            if "function_call" in line:
                function_call_line = line
                break
        
        print(f"   Assistant: {initial_response}")
        if function_call_line:
            print(f"   Function: {function_call_line}")
        
        # Check if function was successful
        if "Function result:" in response:
            if '"success": true' in response:
                print("   Status: ✅ Success")
            elif '"error"' in response:
                print("   Status: ❌ Error")

def show_system_prompt_integration():
    """
    Show how the new functions integrate with the system prompt
    """
    print("\n\n📝 System Prompt Integration")
    print("=" * 50)
    
    from system_prompt import SYSTEM_PROMPT_JSON
    
    # Show the new function definitions
    app_functions = [func for func in SYSTEM_PROMPT_JSON["functions"] 
                    if func["name"] in ["open_app", "list_applications"]]
    
    for func in app_functions:
        print(f"\n🔧 Function: {func['name']}")
        print(f"   Description: {func['description']}")
        print("   Parameters:")
        
        for param_name, param_info in func["parameters"]["properties"].items():
            required = param_name in func["parameters"].get("required", [])
            req_marker = " (required)" if required else " (optional)"
            print(f"     • {param_name}{req_marker}: {param_info['description']}")

def show_usage_examples():
    """
    Show practical usage examples
    """
    print("\n\n💡 Usage Examples")
    print("=" * 50)
    
    examples = [
        {
            "scenario": "Opening a web browser",
            "user_input": "Open Chrome",
            "function_call": 'open_app({"app_name": "Chrome"})',
            "result": "Opens Google Chrome browser"
        },
        {
            "scenario": "Starting a code editor", 
            "user_input": "Launch VS Code",
            "function_call": 'open_app({"app_name": "VS Code"})',
            "result": "Opens Visual Studio Code"
        },
        {
            "scenario": "Finding available apps",
            "user_input": "What apps do I have?",
            "function_call": 'list_applications({"location": "Applications"})',
            "result": "Lists all installed applications"
        },
        {
            "scenario": "Opening with wait",
            "user_input": "Open Xcode and wait for it to load",
            "function_call": 'open_app({"app_name": "Xcode", "wait_for_launch": true})',
            "result": "Opens Xcode and waits 2 seconds"
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n{i}. {example['scenario']}")
        print(f"   User says: \"{example['user_input']}\"")
        print(f"   AI calls: {example['function_call']}")
        print(f"   Result: {example['result']}")

def security_and_limitations():
    """
    Explain security considerations and limitations
    """
    print("\n\n🔒 Security & Limitations")
    print("=" * 50)
    
    print("✅ Security Features:")
    print("   • Only opens applications (no shell commands)")
    print("   • Timeout protection (10 seconds max)")
    print("   • Error handling for invalid apps")
    print("   • No access to restricted system folders")
    
    print("\n⚠️  Limitations:")
    print("   • macOS only (uses 'open' command)")
    print("   • Can't pass arguments to applications")
    print("   • No app closing functionality (yet)")
    print("   • Limited to installed applications")
    
    print("\n🔮 Future Enhancements:")
    print("   • Close applications")
    print("   • Get running applications")
    print("   • Open specific files with apps")
    print("   • Control app windows")

if __name__ == "__main__":
    # Run all demonstrations
    demo_app_functions()
    demo_ai_assistant()
    show_system_prompt_integration()
    show_usage_examples()
    security_and_limitations()
    
    print("\n\n🎉 Demo Complete!")
    print("Your AI assistant can now control macOS applications!")
