"""
Description: A class to manage investment account objects.
"""
__author__ = "Lalaine Balmediano"
__version__ = "2.0.0"

from bank_account.bank_account import BankAccount
from datetime import date, timedelta
from patterns.strategy import ManagementFeeStrategy

class InvestmentAccount(BankAccount):
    """
    InvestmentAccount class: Maintains investment account data.
    """
    # Class constant
    TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.35)

    def __init__(self, account_number: int,
                 client_number: int,
                 balance: float,
                 date_created: date,
                 management_fee: float):
        """
        Initializes the class attributes with the argument values.
        Args:
            account_number (int): An integer value representing the 
            bank account number.
            client_number (int): An integer value representing the client 
            number representing the account holder.
            balance (float): A float value representing the current balance of
            the bank account.
            date_created (date): Represents a date in the calendar.
            management_fee (float): A float value representing the flat-rate
            fee the bank charges for managing an investment account.

        Raises:
            ValueError: When the account number and client numbers are not 
            integers.
        """
        super().__init__(account_number, client_number, balance, date_created)

        if isinstance(management_fee, (int,float)):
            self.__management_fee = float(management_fee)
        else:
            self.__management_fee = 2.55
        
        self.__strategy = ManagementFeeStrategy(date_created, management_fee)

    def __str__(self):
        """
        Returns a string representation of an InvestmentAccount object.

        Returns:
            str: Investment account formatted as a string.
        """
        if self._date_created < InvestmentAccount.TEN_YEARS_AGO:
            fee = "Waived"
        else: 
            fee = f"${self.__management_fee:,.2f}"
            
        return (f"{super().__str__()}"
                + f"Date Created: {self._date_created} " 
                + f"Management Fee: {fee} "
                + "Account Type: Investment")

    def get_service_charges(self) -> float:
        """
        Adds service charges based on the requirements.
        If the InvestmentAccount is created more than 10 years ago, 
        the service charge is equal to the BASE_SERVICE_CHARGE. 
        Else, the service charge is set equal to the 
        BASE_SERVICE_CHARGE + management fee.

        Returns:
            float: The calculated service charge amount.
        """
        """
        if self._date_created < InvestmentAccount.TEN_YEARS_AGO:
            service_charge = self.BASE_SERVICE_CHARGE
        
        else:
            service_charge = self.BASE_SERVICE_CHARGE + self.__management_fee
        
        return service_charge
        """
        return ManagementFeeStrategy.calculate_service_charges(self)