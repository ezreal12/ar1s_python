"""
Calculator plugin for mathematical operations.

This plugin provides basic and advanced mathematical operations
as a demonstration of the plugin architecture.
"""
from typing import Any, Dict, List, Optional, Union

from . import register_plugin
from .plugin_base import PluginBase


@register_plugin
class CalculatorPlugin(PluginBase):
    """
    A calculator plugin providing various mathematical operations.
    
    This plugin demonstrates how to create a functional plugin
    with proper documentation and minimal dependencies.
    
    Attributes:
        history (List[Dict]): A list of previous calculations
    """

    @property
    def name(self) -> str:
        """
        Get the name of the plugin.
        
        Returns:
            str: The name of the plugin
        """
        return "Calculator Plugin"
    
    @property
    def version(self) -> str:
        """
        Get the version of the plugin.
        
        Returns:
            str: The version of the plugin
        """
        return "0.1.0"
    
    @property
    def description(self) -> str:
        """
        Get the description of the plugin.
        
        Returns:
            str: The description of the plugin
        """
        return "A plugin providing basic and advanced mathematical operations"
    
    def initialize(self, config: Dict[str, Any]) -> None:
        """
        Initialize the plugin with configuration.
        
        Args:
            config: Configuration dictionary for the plugin
                - decimal_places (int, optional): Number of decimal places for results
                - store_history (bool, optional): Whether to store calculation history
        """
        self._config = config
        self._decimal_places = config.get('decimal_places', 2)
        self._store_history = config.get('store_history', True)
        self._history = []
    
    def execute(self, *args: Any, **kwargs: Any) -> Union[float, int, Dict[str, Any]]:
        """
        Execute mathematical operations based on the provided parameters.
        
        Args:
            *args: Not used in this plugin
            **kwargs: Operation parameters
                - operation (str): The mathematical operation to perform
                    (add, subtract, multiply, divide, power)
                - a (float/int): First operand
                - b (float/int): Second operand
                - get_history (bool, optional): If True, returns calculation history
        
        Returns:
            Union[float, int, Dict]: Result of the calculation or history data
            
        Raises:
            ValueError: If an invalid operation is requested
            ZeroDivisionError: If attempting to divide by zero
            KeyError: If required parameters are missing
        """
        # Return history if requested
        if kwargs.get('get_history', False):
            return {'history': self._history}
            
        # Get operation and operands
        if 'operation' not in kwargs:
            raise KeyError("Missing required parameter: 'operation'")
            
        operation = kwargs['operation'].lower()
        
        if operation not in ['add', 'subtract', 'multiply', 'divide', 'power']:
            raise ValueError(f"Invalid operation: {operation}")
            
        if 'a' not in kwargs or 'b' not in kwargs:
            raise KeyError("Missing required parameters: 'a' and 'b'")
            
        a = kwargs['a']
        b = kwargs['b']
        
        # Perform calculation
        result = None
        if operation == 'add':
            result = a + b
        elif operation == 'subtract':
            result = a - b
        elif operation == 'multiply':
            result = a * b
        elif operation == 'divide':
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            result = a / b
        elif operation == 'power':
            result = a ** b
        
        # Round result if it's a float
        if isinstance(result, float):
            result = round(result, self._decimal_places)
            
        # Store in history if enabled
        if self._store_history:
            self._history.append({
                'operation': operation,
                'a': a,
                'b': b,
                'result': result
            })
            
        return result
    
    def get_dependencies(self) -> List[str]:
        """
        Get the list of dependencies required by this plugin.
        
        Returns:
            List[str]: List of dependency strings (package names)
        """
        # This plugin has no external dependencies
        return []
