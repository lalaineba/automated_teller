"""
Description: This module defines the Subject class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from abc import ABC, abstractmethod
from patterns.observer.observer import Observer

class Subject(ABC):
    """
    Subject class: responsible for maintaining a list of its observers and
    notifying them of state changes or events.
    """
    def __init__(self):
        """
        Inititalizes the observer list to an empty list.
        """
        self._observers = []

    @abstractmethod
    def attach(self, observer: Observer):
        """
        Abstract method to be implemented in the concrete classes to attach
        observers to the subject.

        Args:
            observer (Observer): The observer attached to the subject.
        """
        # self._observers.append(observer)
        pass

    @abstractmethod
    def detach(self, observer: Observer):
        """
        Abstract method to be implemented in the concrete classes to detach
        observers from the subject.

        Args:
            observer (Observer): The observer detached from the subject.
        """
        #self._observers.remove(observer)
        pass

    @abstractmethod
    def notify(self, message: str):
        """
        Abstract method to be implemented in the concrete classes to notify 
        observers when an event takes place.

        Args:
            message (str): The string representation of the alert message. 
        """
        #for observer in self._observers:
        #    observer.update(message)
        pass