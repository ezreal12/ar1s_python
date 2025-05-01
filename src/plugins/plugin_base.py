"""
Base class for all plugins in the system.
"""
from abc import ABC, abstractmethod
from typing import Any, Dict, List


class PluginBase(ABC):
    """
    Abstract base class that all plugins must inherit from.
    
    This class defines the interface that all plugins must implement.
    Plugins are required to be self-contained modules with minimal dependencies.
    """
    
    @property
    @abstractmethod
    def name(self) -> str:
        """
        Get the name of the plugin.
        
        Returns:
            str: The name of the plugin
        """
        pass
    
    @property
    @abstractmethod
    def version(self) -> str:
        """
        Get the version of the plugin.
        
        Returns:
            str: The version of the plugin
        """
        pass
    
    @property
    @abstractmethod
    def description(self) -> str:
        """
        Get the description of the plugin.
        
        Returns:
            str: The description of the plugin
        """
        pass
    
    @abstractmethod
    def initialize(self, config: Dict[str, Any]) -> None:
        """
        Initialize the plugin with configuration.
        
        Args:
            config: Configuration dictionary for the plugin
        """
        pass
    
    @abstractmethod
    def execute(self, *args: Any, **kwargs: Any) -> Any:
        """
        Execute the main functionality of the plugin.
        
        Args:
            *args: Positional arguments
            **kwargs: Keyword arguments
            
        Returns:
            Any: The result of the plugin execution
        """
        pass
    
    @abstractmethod
    def get_dependencies(self) -> List[str]:
        """
        Get the list of dependencies required by this plugin.
        
        Returns:
            List[str]: List of dependency strings (package names)
        """
        pass
