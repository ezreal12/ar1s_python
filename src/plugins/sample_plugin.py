"""
Sample plugin demonstration.
"""
from typing import Any, Dict, List

from . import register_plugin
from .plugin_base import PluginBase


@register_plugin
class SamplePlugin(PluginBase):
    """
    A sample plugin demonstrating the plugin architecture.
    
    This plugin provides a simple example of how plugins should be 
    structured and documented.
    """

    @property
    def name(self) -> str:
        """
        Get the name of the plugin.
        
        Returns:
            str: The name of the plugin
        """
        return "Sample Plugin"
    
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
        return "A sample plugin demonstrating the plugin architecture"
    
    def initialize(self, config: Dict[str, Any]) -> None:
        """
        Initialize the plugin with configuration.
        
        Args:
            config: Configuration dictionary for the plugin
                - name (str, optional): Override the default name
        """
        self._config = config
        if 'name' in config:
            self._custom_name = config['name']
    
    def execute(self, *args: Any, **kwargs: Any) -> str:
        """
        Execute the sample plugin functionality.
        
        Args:
            *args: Not used in this sample
            **kwargs: Optional parameters
                - message (str): Custom message to return
                
        Returns:
            str: A sample message
        """
        if 'message' in kwargs:
            return f"Sample plugin says: {kwargs['message']}"
        return "Sample plugin executed successfully!"
    
    def get_dependencies(self) -> List[str]:
        """
        Get the list of dependencies required by this plugin.
        
        Returns:
            List[str]: List of dependency strings (package names)
        """
        # This sample plugin has no external dependencies
        return []
