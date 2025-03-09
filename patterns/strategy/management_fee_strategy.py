"""
Description: This module defines the ManagementFeeStrategy class.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from datetime import date, timedelta
# from bank_account.investment_account import InvestmentAccount
from bank_account.bank_account import BankAccount

class ManagementFeeStrategy(ServiceChargeStrategy):
    """
    
    """
    # Class constant
    TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.35)

    def __init__(self, date_created: date, management_fee: float):
        """
        Initializes the class attributes with the argument values.

        Args:

        Returns:

        """
        """ 
        self.__date_created = BankAccount.self._date_created

        self.__management_fee = InvestmentAccount.self.__management_fee
        """
        self.__date_created = date_created

        self.__management_fee = management_fee
    
    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        
        """

        # if self._date_created < InvestmentAccount.TEN_YEARS_AGO:
        if self.__date_created < account.TEN_YEARS_AGO:
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE + self.__management_fee
        
        return service_charge