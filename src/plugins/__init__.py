"""
Plugin system initialization.
"""
from typing import Dict, List, Type

from .plugin_base import PluginBase


_plugins: Dict[str, Type[PluginBase]] = {}


def register_plugin(plugin_class: Type[PluginBase]) -> Type[PluginBase]:
    """
    Register a plugin class in the plugin registry.
    
    Args:
        plugin_class: The plugin class to register
        
    Returns:
        The plugin class (allows use as a decorator)
    """
    _plugins[plugin_class.__name__] = plugin_class
    return plugin_class


def get_plugin(name: str) -> Type[PluginBase]:
    """
    Get a plugin by name.
    
    Args:
        name: The name of the plugin to retrieve
        
    Returns:
        The plugin class
        
    Raises:
        KeyError: If the plugin is not found
    """
    return _plugins[name]


def list_plugins() -> List[str]:
    """
    List all available plugins.
    
    Returns:
        A list of plugin names
    """
    return list(_plugins.keys())
