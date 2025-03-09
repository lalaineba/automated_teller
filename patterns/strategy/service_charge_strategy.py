"""
Description: This module defines the ServiceChargeStrategy class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from abc import ABC, abstractmethod
from bank_account.bank_account import BankAccount

class ServiceChargeStrategy(ABC):
    """
    ServiceChargeStrategy class: defines the interface for all concrete 
    strategies that need to be implemented for service charges.
    """
    # Class constant
    BASE_SERVICE_CHARGE = 0.50

    @abstractmethod
    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Abstract method to be implemented in subclasses of 
        ServiceChargeStrategy based on the specific strategy being employed.

        Args:
            account (BankAccount): The account to which the service charges is
            processed to.

        Returns:
            float: The value of the calculated service charges.
        """
        pass