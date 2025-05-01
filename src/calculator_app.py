"""
Sample calculator application using the plugin system.

This module demonstrates how to use the calculator plugin
within an application.
"""
import sys
from typing import Dict, List, Any, Optional

from src.plugins import get_plugin, list_plugins
from src.plugins.calculator_plugin import CalculatorPlugin


def print_available_operations() -> None:
    """
    Print the list of available calculator operations.
    """
    print("Available operations:")
    print("1. add - Addition (a + b)")
    print("2. subtract - Subtraction (a - b)")
    print("3. multiply - Multiplication (a * b)")
    print("4. divide - Division (a / b)")
    print("5. power - Power (a ^ b)")
    print("6. history - Show calculation history")
    print("7. exit - Exit the application")


def get_user_input() -> Dict[str, Any]:
    """
    Get input from the user for calculator operations.
    
    Returns:
        Dict[str, Any]: Dictionary containing user input
        
    Raises:
        ValueError: If the user provides invalid input
    """
    operation = input("Enter operation (add/subtract/multiply/divide/power/history/exit): ").strip().lower()
    
    if operation == 'exit':
        return {'operation': 'exit'}
    
    if operation == 'history':
        return {'operation': 'history'}
    
    if operation not in ['add', 'subtract', 'multiply', 'divide', 'power']:
        raise ValueError(f"Invalid operation: {operation}")
    
    try:
        a = float(input("Enter first number: ").strip())
        b = float(input("Enter second number: ").strip())
        
        # Convert to integers if they're whole numbers
        a = int(a) if a.is_integer() else a
        b = int(b) if b.is_integer() else b
        
        return {'operation': operation, 'a': a, 'b': b}
    except ValueError:
        raise ValueError("Invalid number input")


def main() -> int:
    """
    Main function to run the calculator application.
    
    Returns:
        int: Exit code (0 for success, non-zero for errors)
    """
    print("Calculator Application")
    print("=====================")
    
    # Initialize calculator plugin
    try:
        calculator_cls = get_plugin("CalculatorPlugin")
        calculator = calculator_cls()
        calculator.initialize({'decimal_places': 4, 'store_history': True})
        print(f"Loaded plugin: {calculator.name} v{calculator.version}")
        print(f"Description: {calculator.description}")
    except KeyError:
        print("Error: Calculator plugin not found!")
        return 1
    except Exception as e:
        print(f"Error initializing calculator: {e}")
        return 1
    
    # Main application loop
    while True:
        try:
            print("\n")
            print_available_operations()
            user_input = get_user_input()
            
            # Handle exit
            if user_input.get('operation') == 'exit':
                print("Thank you for using the calculator!")
                break
                
            # Handle history
            if user_input.get('operation') == 'history':
                history = calculator.execute(get_history=True)
                if not history['history']:
                    print("No calculation history available.")
                else:
                    print("\nCalculation History:")
                    for i, calc in enumerate(history['history']):
                        print(f"{i+1}. {calc['a']} {calc['operation']} {calc['b']} = {calc['result']}")
                continue
                
            # Execute calculation
            result = calculator.execute(**user_input)
            print(f"\nResult: {result}")
            
        except ValueError as e:
            print(f"Error: {e}")
        except KeyError as e:
            print(f"Error: {e}")
        except ZeroDivisionError:
            print("Error: Cannot divide by zero")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
