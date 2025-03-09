"""
Description: This module defines the Observer class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from abc import ABC, abstractmethod

class Observer(ABC):
    """
    Observer class: defines the interface for all concrete observers that 
    need to be notified of changes in the subject.
    """
    @abstractmethod
    def update(self, message: str):
        """
        Abstract method to be implemented in the concrete classes to notify 
        observers when there are changes in the subject.

        Args:
            message (str): The message to be sent to the observer.
        """
        pass