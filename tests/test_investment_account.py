"""
Description: Unit tests for the InvestmentAccount class.
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_investment_account.py
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

import unittest
from datetime import date, timedelta
from bank_account.bank_account import BankAccount
from bank_account.investment_account import InvestmentAccount

class TestInvestmentAccount(unittest.TestCase):
    # setUp for test cases with repetitive preconditions.
    def setUp(self):
        self.investment_account = InvestmentAccount(1, 2, 500, 
                                                    date(2025, 2, 7), 2.00)
        # To make sure the date is always more than 
        # 10 years ago today when testing
        self.old_date = InvestmentAccount.TEN_YEARS_AGO - timedelta(days=1)
        # To make sure the date is always within the last 10 years when testing
        self.recent_date = InvestmentAccount.TEN_YEARS_AGO + timedelta(days=1)

    def test_init_attributes_set_to_parameter_values(self):
        investment_account = InvestmentAccount(1, 2, 500, 
                                               date(2025, 2, 7), 2.00)
        # verify private attributes housed in BankAccount
        self.assertEqual(1, investment_account._BankAccount__account_number)
        self.assertEqual(2, investment_account._BankAccount__client_number)
        self.assertEqual(500, investment_account._BankAccount__balance)

        # verify protected attribute
        self.assertEqual(date(2025, 2, 7), investment_account._date_created)
        self.assertEqual(2.00, 
                         investment_account._InvestmentAccount__management_fee)
    
    def test_init_invalid_management_fee_set_management_fee_to_default(self):
        # Arrange
        investment_account = InvestmentAccount(1, 2, 500, 
                                               date(2025, 2, 7), "one")

        # Act and Assert
        self.assertEqual(2.55, 
                         investment_account._InvestmentAccount__management_fee)
    
    def test_get_service_charges_date_created_more_than_10_years_ago_set_to_base_service_charge(self):
        # Arrange
        investment_account = InvestmentAccount(1, 2, 500, self.old_date, 2.00)
        expected_charge = 0.50

        # Act and Assert
        actual_charge = investment_account.get_service_charges()

        self.assertEqual(expected_charge, round(actual_charge, 2))
      
    def test_get_service_charges_date_created_exactly_10_years_ago_set_to_calculated_service_charge(self):
        # Arrange
        investment_account = InvestmentAccount(1, 2, 500, 
                                               InvestmentAccount.TEN_YEARS_AGO, 
                                               2.00)
        expected_charge = 2.50

        # Act and Assert
        actual_charge = investment_account.get_service_charges()

        self.assertEqual(expected_charge, round(actual_charge, 2))

    def test_get_service_charges_date_created_within_last_10_years_set_to_calculated_service_charge(self):
        # Arrange 
        investment_account = InvestmentAccount(1, 2, 500, 
                                               self.recent_date, 2.00)
        expected_charge = 2.50

        # Act and Assert
        actual_charge = investment_account.get_service_charges()

        self.assertEqual(expected_charge, round(actual_charge, 2))

    def test_str_waived_management_fee_when_date_created_more_than_10_years_ago_returns_formatted_string(self):
        # Arrange
        investment_account = InvestmentAccount(1, 2, 500, self.old_date, 2.00)
        expected = ("Account Number: 1 Balance: $500.00\n"
                    + f"Date Created: {self.old_date} "
                    + "Management Fee: Waived Account Type: Investment")

        # Act and Assert
        actual = str(investment_account)

        self.assertEqual(expected, actual)

    def test_str_management_fee_displayed_when_date_created_within_last_10_years_returns_formatted_string(self):
        # Arrange
        investment_account = InvestmentAccount(1, 2, 500, 
                                               self.recent_date, 2.00)
        expected = ("Account Number: 1 Balance: $500.00\n"
                    + f"Date Created: {self.recent_date} "
                    + f"Management Fee: $2.00 Account Type: Investment")
        
         # Act and Assert
        actual = str(investment_account)

        self.assertEqual(expected, actual)

