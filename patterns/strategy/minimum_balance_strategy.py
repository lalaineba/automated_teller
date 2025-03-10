"""
Description: This module defines the MinimumBalanceStrategy class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from bank_account.bank_account import BankAccount

class MinimumBalanceStrategy(ServiceChargeStrategy):
    """
    MinimumBalanceStrategy: applies a service charge strategy for 
    any transaction that reach the minimum balance.
    """
    # Class constant
    SERVICE_CHARGE_PREMIUM = 2.0

    def __init__(self, minimum_balance: float):
        """
        Initializes the class attributes with the argument values.
        
        Args:
            minimum_balance (float): A value representing the minimum 
            value a balance can be before further service charges are applied.
        """
        self.__minimum_balance = minimum_balance

    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Adds service charges based on the requirements.
        If the account balance is greater than or equal to the minimum
        balance, the service charge is set to the BASE_SERVICE_CHARGE value.
        Else, the service charge is calculated through
        BASE_SERVICE_CHARGE * SERVICE_CHARGE_PREMIUM.

        Args:
            account (BankAccount): The account to which the service charges is
            processed to.

        Returns:
            float: The value of the calculated service charges.
        """
        if account.balance >= self.__minimum_balance:
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE * \
                             self.SERVICE_CHARGE_PREMIUM

        return service_charge
