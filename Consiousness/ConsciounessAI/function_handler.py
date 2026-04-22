"""
Function Implementation Example for AI System Prompt
This demonstrates how to implement the functions referenced in the system prompt.
"""

import json
import requests
import math
import re
import subprocess
import os
from typing import Dict, Any, Optional
from datetime import datetime

class FunctionHandler:
    """Handles all function calls from the AI system"""
    
    def __init__(self):
        self.weather_api_key = "your_api_key_here"  # Replace with actual API key
        
    def execute_function(self, function_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main function executor that routes calls to specific functions
        
        Args:
            function_name: Name of the function to call
            parameters: Dictionary of parameters for the function
            
        Returns:
            Dictionary containing the function result or error
        """
        try:
            if function_name == "get_weather":
                return self.get_weather(**parameters)
            elif function_name == "calculate_math":
                return self.calculate_math(**parameters)
            elif function_name == "get_current_time":
                return self.get_current_time(**parameters)
            elif function_name == "search_web":
                return self.search_web(**parameters)
            elif function_name == "open_app":
                return self.open_app(**parameters)
            elif function_name == "list_applications":
                return self.list_applications(**parameters)
            else:
                return {"error": f"Unknown function: {function_name}"}
                
        except Exception as e:
            return {"error": f"Function execution failed: {str(e)}"}
    
    def get_weather(self, location: str, units: str = "celsius") -> Dict[str, Any]:
        """
        Get current weather information for a location
        
        Args:
            location: The city and state/country
            units: Temperature units (celsius or fahrenheit)
            
        Returns:
            Weather information dictionary
        """
        try:
            # Using OpenWeatherMap API (example)
            base_url = "http://api.openweathermap.org/data/2.5/weather"
            params = {
                "q": location,
                "appid": self.weather_api_key,
                "units": "metric" if units == "celsius" else "imperial"
            }
            
            # For demo purposes, return mock data if no API key
            if self.weather_api_key == "your_api_key_here":
                return {
                    "location": location,
                    "temperature": 22 if units == "celsius" else 72,
                    "description": "Partly cloudy",
                    "humidity": 65,
                    "units": units,
                    "note": "Mock data - replace with real API key"
                }
            
            response = requests.get(base_url, params=params)
            data = response.json()
            
            if response.status_code == 200:
                return {
                    "location": data["name"],
                    "temperature": data["main"]["temp"],
                    "description": data["weather"][0]["description"],
                    "humidity": data["main"]["humidity"],
                    "units": units
                }
            else:
                return {"error": f"Weather API error: {data.get('message', 'Unknown error')}"}
                
        except Exception as e:
            return {"error": f"Failed to get weather: {str(e)}"}
    
    def calculate_math(self, expression: str) -> Dict[str, Any]:
        """
        Perform mathematical calculations safely
        
        Args:
            expression: Mathematical expression to evaluate
            
        Returns:
            Calculation result dictionary
        """
        try:
            # Security: Only allow safe mathematical operations
            allowed_chars = set("0123456789+-*/().epi ")
            allowed_functions = ["sin", "cos", "tan", "log", "sqrt", "abs", "pow"]
            
            # Basic validation
            if not all(c in allowed_chars or expression[i:i+3] in allowed_functions 
                      or expression[i:i+4] in allowed_functions for i, c in enumerate(expression)):
                # More thorough validation for function names
                clean_expr = re.sub(r'[0-9+\-*/().\s]', '', expression)
                if clean_expr and not any(func in expression for func in allowed_functions):
                    return {"error": "Invalid characters in mathematical expression"}
            
            # Replace math functions with math module equivalents
            safe_expression = expression
            for func in allowed_functions:
                if func == "abs":
                    # abs is a builtin, not in math module
                    continue
                safe_expression = safe_expression.replace(func, f"math.{func}")
            
            # Replace constants
            safe_expression = safe_expression.replace("pi", "math.pi")
            safe_expression = safe_expression.replace("e", "math.e")
            
            # Evaluate safely
            result = eval(safe_expression, {"__builtins__": {"abs": abs}, "math": math})
            
            return {
                "expression": expression,
                "result": result,
                "type": type(result).__name__
            }
            
        except Exception as e:
            return {"error": f"Mathematical calculation failed: {str(e)}"}
    
    def get_current_time(self, timezone: str = "UTC", format: str = "ISO") -> Dict[str, Any]:
        """
        Get current time in specified timezone and format
        
        Args:
            timezone: Timezone identifier (e.g., "UTC", "US/Eastern")
            format: Output format ("ISO", "human", "timestamp")
            
        Returns:
            Current time information
        """
        try:
            now = datetime.now()
            
            if format == "ISO":
                time_str = now.isoformat()
            elif format == "human":
                time_str = now.strftime("%Y-%m-%d %H:%M:%S")
            elif format == "timestamp":
                time_str = str(int(now.timestamp()))
            else:
                time_str = str(now)
            
            return {
                "current_time": time_str,
                "timezone": timezone,
                "format": format,
                "timestamp": int(now.timestamp())
            }
            
        except Exception as e:
            return {"error": f"Failed to get current time: {str(e)}"}
    
    def search_web(self, query: str, num_results: int = 5) -> Dict[str, Any]:
        """
        Perform a web search (mock implementation)
        
        Args:
            query: Search query
            num_results: Number of results to return
            
        Returns:
            Search results dictionary
        """
        try:
            # This is a mock implementation
            # In reality, you'd integrate with a search API like Google Custom Search
            mock_results = [
                {
                    "title": f"Result {i+1} for '{query}'",
                    "url": f"https://example.com/result{i+1}",
                    "snippet": f"This is a mock search result {i+1} for the query '{query}'"
                }
                for i in range(min(num_results, 3))
            ]
            
            return {
                "query": query,
                "results": mock_results,
                "total_results": len(mock_results),
                "note": "Mock search results - integrate with real search API"
            }
            
        except Exception as e:
            return {"error": f"Search failed: {str(e)}"}
    
    def open_app(self, app_name: str, wait_for_launch: bool = False) -> Dict[str, Any]:
        """
        Open an application on macOS
        
        Args:
            app_name: Name of the application to open (e.g., "Safari", "TextEdit", "Calculator")
            wait_for_launch: Whether to wait for the app to fully launch
            
        Returns:
            Result dictionary with success/error information
        """
        try:
            # Common app name mappings for user convenience
            app_mappings = {
                "safari": "Safari",
                "chrome": "Google Chrome",
                "firefox": "Firefox",
                "textedit": "TextEdit",
                "notes": "Notes",
                "calculator": "Calculator",
                "calendar": "Calendar",
                "mail": "Mail",
                "messages": "Messages",
                "facetime": "FaceTime",
                "maps": "Maps",
                "photos": "Photos",
                "music": "Music",
                "app store": "App Store",
                "appstore": "App Store",
                "finder": "Finder",
                "terminal": "Terminal",
                "system preferences": "System Preferences",
                "preview": "Preview",
                "quicktime": "QuickTime Player",
                "xcode": "Xcode",
                "vscode": "Visual Studio Code",
                "vs code": "Visual Studio Code",
                "word": "Microsoft Word",
                "excel": "Microsoft Excel",
                "powerpoint": "Microsoft PowerPoint",
                "slack": "Slack",
                "discord": "Discord",
                "zoom": "zoom.us",
                "spotify": "Spotify",
                "vlc": "VLC",
                "adobe photoshop": "Adobe Photoshop 2024",
                "photoshop": "Adobe Photoshop 2024"
            }
            
            # Normalize app name
            normalized_name = app_name.lower().strip()
            actual_app_name = app_mappings.get(normalized_name, app_name)
            
            # First, try to open using the 'open' command with -a flag
            try:
                result = subprocess.run(
                    ["open", "-a", actual_app_name],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                if result.returncode == 0:
                    success_msg = f"Successfully opened {actual_app_name}"
                    
                    # If wait_for_launch is True, give the app a moment to start
                    if wait_for_launch:
                        import time
                        time.sleep(2)
                        success_msg += " and waited for launch"
                    
                    return {
                        "success": True,
                        "app_name": actual_app_name,
                        "message": success_msg,
                        "method": "open_command"
                    }
                else:
                    # If that fails, try alternative methods
                    return self._try_alternative_app_launch(app_name, actual_app_name)
                    
            except subprocess.TimeoutExpired:
                return {"error": f"Timeout while trying to open {actual_app_name}"}
            except Exception as e:
                return self._try_alternative_app_launch(app_name, actual_app_name)
                
        except Exception as e:
            return {"error": f"Failed to open application: {str(e)}"}
    
    def _try_alternative_app_launch(self, original_name: str, actual_name: str) -> Dict[str, Any]:
        """
        Try alternative methods to launch the application
        """
        try:
            # Method 2: Try to find app in Applications folder
            apps_path = "/Applications"
            possible_paths = [
                f"{apps_path}/{actual_name}.app",
                f"{apps_path}/{original_name}.app",
                f"{apps_path}/{actual_name}",
                f"{apps_path}/{original_name}"
            ]
            
            for app_path in possible_paths:
                if os.path.exists(app_path):
                    result = subprocess.run(
                        ["open", app_path],
                        capture_output=True,
                        text=True,
                        timeout=10
                    )
                    if result.returncode == 0:
                        return {
                            "success": True,
                            "app_name": actual_name,
                            "message": f"Successfully opened {actual_name} from {app_path}",
                            "method": "direct_path"
                        }
            
            # Method 3: Try using AppleScript for system apps
            applescript = f'''
            tell application "{actual_name}"
                activate
            end tell
            '''
            
            result = subprocess.run(
                ["osascript", "-e", applescript],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                return {
                    "success": True,
                    "app_name": actual_name,
                    "message": f"Successfully opened {actual_name} using AppleScript",
                    "method": "applescript"
                }
            
            return {
                "error": f"Could not find or open application '{original_name}'. Try checking the exact app name or use list_applications to see available apps."
            }
            
        except Exception as e:
            return {"error": f"Alternative launch methods failed: {str(e)}"}
    
    def list_applications(self, location: str = "Applications", include_system: bool = False) -> Dict[str, Any]:
        """
        List available applications on macOS
        
        Args:
            location: Where to look for apps ("Applications", "Utilities", or "All")
            include_system: Whether to include system applications
            
        Returns:
            Dictionary containing list of available applications
        """
        try:
            applications = []
            
            # Define search paths
            search_paths = []
            if location.lower() in ["applications", "all"]:
                search_paths.append("/Applications")
            if location.lower() in ["utilities", "all"]:
                search_paths.append("/Applications/Utilities")
            if include_system or location.lower() == "all":
                search_paths.extend([
                    "/System/Applications",
                    "/System/Applications/Utilities"
                ])
            
            # Find .app bundles
            for search_path in search_paths:
                if os.path.exists(search_path):
                    try:
                        for item in os.listdir(search_path):
                            if item.endswith('.app'):
                                app_name = item[:-4]  # Remove .app extension
                                app_path = os.path.join(search_path, item)
                                
                                # Get app info
                                app_info = {
                                    "name": app_name,
                                    "path": app_path,
                                    "location": search_path
                                }
                                
                                # Try to get app version from Info.plist
                                try:
                                    import plistlib
                                    plist_path = os.path.join(app_path, "Contents", "Info.plist")
                                    if os.path.exists(plist_path):
                                        with open(plist_path, 'rb') as f:
                                            plist_data = plistlib.load(f)
                                            if 'CFBundleShortVersionString' in plist_data:
                                                app_info["version"] = plist_data['CFBundleShortVersionString']
                                            if 'CFBundleDisplayName' in plist_data:
                                                app_info["display_name"] = plist_data['CFBundleDisplayName']
                                except:
                                    pass  # If we can't read the plist, just skip version info
                                
                                applications.append(app_info)
                    except PermissionError:
                        continue  # Skip directories we can't read
            
            # Sort applications by name
            applications.sort(key=lambda x: x['name'].lower())
            
            # Create summary
            summary = {
                "total_apps": len(applications),
                "search_locations": search_paths,
                "include_system": include_system
            }
            
            # Group by location for easier reading
            apps_by_location = {}
            for app in applications:
                location_key = app['location']
                if location_key not in apps_by_location:
                    apps_by_location[location_key] = []
                apps_by_location[location_key].append(app)
            
            return {
                "success": True,
                "summary": summary,
                "applications": applications,
                "apps_by_location": apps_by_location,
                "note": "Use the 'name' field with open_app function"
            }
            
        except Exception as e:
            return {"error": f"Failed to list applications: {str(e)}"}


# Example usage
def main():
    """Demonstrate the function handler with new app functions"""
    handler = FunctionHandler()
    
    # Test listing applications
    print("Listing Applications:")
    apps_result = handler.execute_function("list_applications", {
        "location": "Applications"
    })
    if "applications" in apps_result:
        print(f"Found {apps_result['summary']['total_apps']} applications")
        for app in apps_result["applications"][:5]:  # Show first 5
            print(f"  - {app['name']}")
    
    print("\n" + "="*50 + "\n")
    
    # Test opening an application
    print("Opening Calculator:")
    open_result = handler.execute_function("open_app", {
        "app_name": "Calculator"
    })
    print(json.dumps(open_result, indent=2))


# Example usage
def main():
    """Demonstrate the function handler"""
    handler = FunctionHandler()
    
    # Test weather function
    weather_result = handler.execute_function("get_weather", {
        "location": "London, UK",
        "units": "celsius"
    })
    print("Weather Result:", json.dumps(weather_result, indent=2))
    
    # Test math function
    math_result = handler.execute_function("calculate_math", {
        "expression": "2 + 3 * 4"
    })
    print("Math Result:", json.dumps(math_result, indent=2))
    
    # Test time function
    time_result = handler.execute_function("get_current_time", {
        "format": "human"
    })
    print("Time Result:", json.dumps(time_result, indent=2))


if __name__ == "__main__":
    main()
