"""
Description: This module defines the ManagementFeeStrategy class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from datetime import date, timedelta
from bank_account.bank_account import BankAccount

class ManagementFeeStrategy(ServiceChargeStrategy):
    """
    ManagementFeeStrategy: applies a service charge strategy for 
    the management fee.
    """
    # Class constant
    TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.35)

    def __init__(self, date_created: date, management_fee: float):
        """
        Initializes the class attributes with the argument values.

        Args:
            date_created (date): The date when the account was created.
            management_fee (float): The value of the management fee.
        """
        self.__date_created = date_created

        self.__management_fee = management_fee
    
    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Adds service charges based on the requirements.
        If the account is created more than 10 years ago, 
        the service charge is equal to the BASE_SERVICE_CHARGE. 
        Else, the service charge is set equal to the 
        BASE_SERVICE_CHARGE + management fee.

        Args:
            account (BankAccount): The account to which the service charges is
            processed to.

        Returns:
            float: The value of the calculated service charges.
        """
        if self.__date_created < account.TEN_YEARS_AGO:
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE + self.__management_fee
        
        return service_charge