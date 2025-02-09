"""
Description: A class to manage investment account objects.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from bank_account.bank_account import BankAccount
from datetime import date, timedelta

class InvestmentAccount(BankAccount):
    """
    InvestmentAccount class: Maintains investment account data.
    """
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

        TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.35)
        self.TEN_YEARS_AGO = TEN_YEARS_AGO

        if isinstance(management_fee, float):
            self.__management_fee = float(management_fee)
        else:
            self.__management_fee = 2.55

    def __str__(self):
        """
        Returns a string representation of an InvestmentAccount object.

        Returns:
            str: Investment account formatted as a string.
        """
        if InvestmentAccount(self._date_created) > 10:
            return (f"{super().__str__()}\n"
                    + "Date Created: {self._date_created} " 
                    + "Management Fee: {self.__management_fee} "
                    + "Account Type: Investment")

        if InvestmentAccount(self._date_created) < self.TEN_YEARS_AGO:
            return (f"{super().__str__()}\n"
                    + "Date Created: {self._date_created} " 
                    + "Management Fee: Waived "
                    + "Account Type: Investment")
    
    def get_service_charges(self) -> float:
        """
        Adds service charges based on the requirements.

        Returns:
            float:
        """
        if InvestmentAccount(self._date_created) > self.TEN_YEARS_AGO:
            calculated_service_charge = BankAccount(self.BASE_SERVICE_CHARGE)
        
        else:
            calculated_service_charge = BankAccount(self.BASE_SERVICE_CHARGE) \
                                + self.__management_fee
        
        return calculated_service_charge
        