"""
Description: This module defines the MinimumBalanceStrategy class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
# from bank_account.savings_account import SavingsAccount
from bank_account.bank_account import BankAccount

class MinimumBalanceStrategy(ServiceChargeStrategy):
    """
    
    """
    # Class constant
    SERVICE_CHARGE_PREMIUM = 2.0

    def __init__(self, minimum_balance: float):
        """
        
        """
        # self.__minimum_balance = SavingsAccount.self.__minimum_balance
        self.__minimum_balance = minimum_balance

    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        
        """
        if account.balance >= self.__minimum_balance:
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE * \
                             self.SERVICE_CHARGE_PREMIUM

        return service_charge
