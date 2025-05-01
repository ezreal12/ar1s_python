"""
Tests for the sample plugin.
"""
import unittest
from unittest import mock

import pytest

from src.plugins import get_plugin
from src.plugins.sample_plugin import SamplePlugin


class TestSamplePlugin(unittest.TestCase):
    """Test suite for the sample plugin."""
    
    def setUp(self):
        """Set up the test case."""
        self.plugin = SamplePlugin()
        self.plugin.initialize({})
    
    def test_plugin_properties(self):
        """Test the plugin basic properties."""
        self.assertEqual(self.plugin.name, "Sample Plugin")
        self.assertEqual(self.plugin.version, "0.1.0")
        self.assertTrue(len(self.plugin.description) > 0)
    
    def test_plugin_execute(self):
        """Test the plugin execution."""
        # Test default execution
        result = self.plugin.execute()
        self.assertEqual(result, "Sample plugin executed successfully!")
        
        # Test with custom message
        result = self.plugin.execute(message="Hello World")
        self.assertEqual(result, "Sample plugin says: Hello World")
    
    def test_plugin_registration(self):
        """Test that the plugin is properly registered."""
        plugin_class = get_plugin("SamplePlugin")
        self.assertEqual(plugin_class.__name__, "SamplePlugin")
        
    def test_dependencies(self):
        """Test that dependencies are properly listed."""
        dependencies = self.plugin.get_dependencies()
        self.assertIsInstance(dependencies, list)


if __name__ == "__main__":
    unittest.main()
