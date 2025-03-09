"""
Description: This module defines the OverdraftStrategy class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from bank_account.bank_account import BankAccount
# from bank_account.chequing_account import ChequingAccount
from patterns.strategy.service_charge_strategy import ServiceChargeStrategy

class OverdraftStrategy(ServiceChargeStrategy):
    """
    OverdraftStrategy: applies a service charge strategy for 
    any overdraft transaction.
    """
    def __init__(self, overdraft_limit: float, overdraft_rate: float):
        """
        Initializes the class attributes with the argument values.
        
        Args:

        Returns:

        """
        #self.__overdraft_limit = ChequingAccount.self.__overdraft_limit

        #self.__overdraft_rate = ChequingAccount.self.__overdraft_rate

        self.__overdraft_limit = overdraft_limit

        self.__overdraft_rate = overdraft_rate

    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        
        """
        if account.balance >= self.__overdraft_limit: 
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE + \
                            (self.__overdraft_limit - account.balance) * \
                            self.__overdraft_rate
        
        return service_charge
