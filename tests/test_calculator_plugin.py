"""
Tests for the calculator plugin.
"""
import unittest
from unittest import mock

import pytest

from src.plugins import get_plugin
from src.plugins.calculator_plugin import CalculatorPlugin


class TestCalculatorPlugin(unittest.TestCase):
    """Test suite for the calculator plugin."""
    
    def setUp(self):
        """Set up the test case."""
        self.plugin = CalculatorPlugin()
        self.plugin.initialize({})
    
    def test_plugin_properties(self):
        """Test the plugin basic properties."""
        self.assertEqual(self.plugin.name, "Calculator Plugin")
        self.assertEqual(self.plugin.version, "0.1.0")
        self.assertTrue(len(self.plugin.description) > 0)
    
    def test_plugin_registration(self):
        """Test that the plugin is properly registered."""
        plugin_class = get_plugin("CalculatorPlugin")
        self.assertEqual(plugin_class.__name__, "CalculatorPlugin")
    
    def test_dependencies(self):
        """Test that dependencies are properly listed."""
        dependencies = self.plugin.get_dependencies()
        self.assertIsInstance(dependencies, list)
        self.assertEqual(len(dependencies), 0)  # No dependencies expected
    
    def test_addition(self):
        """Test the addition operation."""
        result = self.plugin.execute(operation='add', a=2, b=3)
        self.assertEqual(result, 5)
    
    def test_subtraction(self):
        """Test the subtraction operation."""
        result = self.plugin.execute(operation='subtract', a=5, b=3)
        self.assertEqual(result, 2)
    
    def test_multiplication(self):
        """Test the multiplication operation."""
        result = self.plugin.execute(operation='multiply', a=2, b=3)
        self.assertEqual(result, 6)
    
    def test_division(self):
        """Test the division operation."""
        result = self.plugin.execute(operation='divide', a=6, b=3)
        self.assertEqual(result, 2)
        
        # Test division with decimal result
        result = self.plugin.execute(operation='divide', a=5, b=2)
        self.assertEqual(result, 2.5)
    
    def test_power(self):
        """Test the power operation."""
        result = self.plugin.execute(operation='power', a=2, b=3)
        self.assertEqual(result, 8)
    
    def test_division_by_zero(self):
        """Test handling of division by zero."""
        with self.assertRaises(ZeroDivisionError):
            self.plugin.execute(operation='divide', a=5, b=0)
    
    def test_invalid_operation(self):
        """Test handling of invalid operations."""
        with self.assertRaises(ValueError):
            self.plugin.execute(operation='invalid', a=5, b=2)
    
    def test_missing_parameters(self):
        """Test handling of missing parameters."""
        with self.assertRaises(KeyError):
            self.plugin.execute(a=5, b=2)  # Missing operation
        
        with self.assertRaises(KeyError):
            self.plugin.execute(operation='add')  # Missing a and b
    
    def test_history(self):
        """Test the history functionality."""
        # Initialize with history enabled
        self.plugin.initialize({'store_history': True})
        
        # Perform some calculations
        self.plugin.execute(operation='add', a=2, b=3)
        self.plugin.execute(operation='multiply', a=4, b=5)
        
        # Get history
        history = self.plugin.execute(get_history=True)
        
        self.assertIsInstance(history, dict)
        self.assertIn('history', history)
        self.assertEqual(len(history['history']), 2)
        
        # Check first history entry
        self.assertEqual(history['history'][0]['operation'], 'add')
        self.assertEqual(history['history'][0]['a'], 2)
        self.assertEqual(history['history'][0]['b'], 3)
        self.assertEqual(history['history'][0]['result'], 5)
        
        # Check second history entry
        self.assertEqual(history['history'][1]['operation'], 'multiply')
        self.assertEqual(history['history'][1]['a'], 4)
        self.assertEqual(history['history'][1]['b'], 5)
        self.assertEqual(history['history'][1]['result'], 20)
    
    def test_decimal_places(self):
        """Test the decimal places configuration."""
        # Initialize with 4 decimal places
        self.plugin.initialize({'decimal_places': 4})
        
        # Perform division with long decimal result
        result = self.plugin.execute(operation='divide', a=1, b=3)
        self.assertEqual(result, 0.3333)


if __name__ == "__main__":
    unittest.main()
