"""
Description: Unit tests for the BankAccount class.
Author: ACE Faculty
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_bank_account.py
"""
__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Lalaine Balmediano"

import unittest
from client.client import Client
from bank_account.bank_account import BankAccount

class TestBankAccount(unittest.TestCase):
    # setUp for test cases with repetitive preconditions.
    def setUp(self):
        self.bank_account = BankAccount(516, 17, 9900.00)

    def test_init_valid_arguments_attributes_set(self):
        # Arrange and Act
        bank_account = BankAccount(516, 17, 9900.00)

        # Assert
        self.assertEqual(516, bank_account._BankAccount__account_number)
        self.assertEqual(17, bank_account._BankAccount__client_number)
        self.assertEqual(9900.00, bank_account._BankAccount__balance)
    
    def test_init_non_numeric_balance_set_balance_to_zero(self):
        # Arrange And Act
        bank_account = BankAccount(516, 17,"one")

        # Assert
        self.assertEqual(0, bank_account._BankAccount__balance)
    
    def test_init_non_numeric_account_number_raises_valueerror(self):
        # Arrange, Act and Assert
        with self.assertRaises(ValueError):
            bank_account = BankAccount("one", 17, 9900.00)
    
    def test_init_non_numeric_client_number_raises_valueerror(self):
        # Arrange, Act and Assert
        with self.assertRaises(ValueError):
            bank_account = BankAccount(516, "one", 9900.00)
    
    def test_account_number_accessor_valid_account_number_returned(self):
        # Act and Assert
        self.assertEqual(516, self.bank_account.account_number)
    
    def test_client_number_accessor_valid_client_number_returned(self):
        # Act and Assert
        self.assertEqual(17, self.bank_account.client_number)

    def test_balance_accessor_valid_balance_returned(self):
        # Act and Assert
        self.assertEqual(9900.00, self.bank_account.balance)
    
    def test_update_balance_positive_amount_received_updates_balance_attribute(self):
        # Arrange
        positive_amount = 99.00
        expected_value = positive_amount + self.bank_account.balance

        # Act 
        self.bank_account.update_balance = positive_amount

        # Assert
        self.assertEqual(expected_value, round(self.bank_account.balance, 2))

    def test_update_balance_negative_amount_received_updates_balance_attribute(self):
        # Arrange
        negative_amount = -900
        expected_value = negative_amount + self.bank_account.balance

        # Act
        self.bank_account.update_balance = negative_amount

        # Assert
        self.assertEqual(expected_value, round(self.bank_account.balance, 2))
    
    def test_update_balance_non_numeric_amount_does_not_change_balance_attribute(self):
        # Arrange
        non_numeric = "one"
        expected_value = self.bank_account.balance

        #Act
        self.bank_account.update_balance = non_numeric

        # Assert
        self.assertEqual(expected_value, self.bank_account.balance)

    """
    def test_deposit_method_valid_amount_provided_updates_balance(self):
        # Arrange
        valid_amount = 99.00
        expected_value = valid_amount + self.bank_account.balance

        # Act 
        self.bank_account.deposit = valid_amount

        # Assert
        self.assertEqual(expected_value, round(self.bank_account.balance, 2))
    """
    
    def test_deposit_method_negative_amount_raises_valueerror(self):
        # Arrange
        negative_amount = -1

        # Act and Assert
        with self.assertRaises(ValueError):
            self.bank_account.deposit = negative_amount
    """
    def test_withdraw_method_valid_amount_provided_updates_balance(self):
        # Arrange
        valid_amount = 900.00
        expected_value = self.bank_account.balance - valid_amount

        # Act
        self.bank_account.withdraw = valid_amount

        # Assert
        self.assertEqual(expected_value, round(self.bank_account.balance, 2))
    """
    def test_withdraw_method_negative_amount_raises_valueerror(self):
        # Arrange
        negative_amount = -1

        # Act and Assert
        with self.assertRaises(ValueError):
            self.bank_account.withdraw = negative_amount
    
    def test_withdraw_method_exceeding_amount_raises_valueerror(self):
        # Arrange
        exceeding_amount = 10000.00

        # Act and Assert
        with self.assertRaises(ValueError):
            self.bank_account.withdraw = exceeding_amount

    def test_str_valid_input_returns_formatted_string(self):
        # Arrange
        expected = "Account Number: 516 Balance: $9,900.00\n"

        # Act and Assert
        self.assertEqual(expected, str(self.bank_account))



