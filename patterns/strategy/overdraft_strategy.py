"""
Description: This module defines the OverdraftStrategy class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from bank_account.bank_account import BankAccount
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
            overdraft_limit (float): The maximum amount a balance can be 
            overdrawm before overdraft fees are applied.
            overdraft_rate (float): The rate to which overdraft fees will be 
            applied.
        """
        self.__overdraft_limit = overdraft_limit

        self.__overdraft_rate = overdraft_rate

    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Adds service charges based on the requirements.
        If the account balance is greater than or equal to the 
        overdraft limit, then the service charge is set to the 
        BASE_SERVICE_CHARGE value.
        Else, the service charge is calculated by a formula.

        Args:
            account (BankAccount): The account to which the service charges is
            processed to.

        Returns:
            float: The value of the calculated service charges.
        """
        if account.balance >= self.__overdraft_limit: 
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE + \
                            (self.__overdraft_limit - account.balance) * \
                            self.__overdraft_rate
        
        return service_charge
