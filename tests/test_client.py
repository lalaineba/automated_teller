"""
Description: Unit tests for the Client class.
Author: ACE Faculty
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_client.py
"""
__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "Lalaine Balmediano"

import unittest
from client.client import Client

class TestClient(unittest.TestCase):
    # setUp for test cases with repetitive preconditions.
    def setUp(self):
        self.client = Client(17, "Caitlyn", 
                             "Kiramman", "caitk@pixell-river.com")

    def test_init_valid_arguments_attributes_set(self):
        # Arrange and Act
        client = Client(17, "Caitlyn", 
                        "Kiramman", "caitk@pixell-river.com")
        
        # Assert
        self.assertEqual(17, client._Client__client_number)
        self.assertEqual("Caitlyn", client._Client__first_name)
        self.assertEqual("Kiramman", client._Client__last_name)
        self.assertEqual("caitk@pixell-river.com", 
                         client._Client__email_address)
    
    def test_init_not_integer_client_number_raises_valueerror(self):
        # Arrange, Act and Assert 
        with self.assertRaises(ValueError): 
            client = Client(1.7, "Caitlyn", 
                            "Kiramman", "caitk@pixell-river.com")

    def test_init_blank_first_name_raises_valueerror(self):
        # Arrange, Act and Assert
        with self.assertRaises(ValueError):
            client = Client(17, "", "Kiramman", "caitk@pixell-river.com")
    
    def test_init_blank_last_name_raises_valueerror(self):
        # Arrange, Act and Assert
        with self.assertRaises(ValueError):
            client = Client(17, "Caitlyn", "", "caitk@pixell-river.com")

    def test_init_invalid_email_address_sets_to_default(self):
        # Arrange
        client = Client(17, "Caitlyn", "Kiramman", "caitk.pixell-river@com")

        # Act and Assert
        self.assertEqual("email@pixell-river.com", 
                         client._Client__email_address)

    def test_client_number_accessor_valid_client_number_returned(self):
        # Act and Assert
        self.assertEqual(17, self.client.client_number)
    
    def test_first_name_accessor_valid_first_name_returned(self):
        # Act and Assert
        self.assertEqual("Caitlyn", self.client.first_name)

    def test_last_name_accessor_valid_last_name_returned(self):
        # Act and Assert
        self.assertEqual("Kiramman", self.client.last_name)
    
    def test_email_address_accessor_valid_email_address_returned(self):
        # Act and Assert
        self.assertEqual("caitk@pixell-river.com", self.client.email_address)
    
    def test_str_valid_inputs_returns_formmatted_string(self):
        # Arrange
        expected = ("Kiramman, Caitlyn [17] - caitk@pixell-river.com")

        # Act and Assert
        self.assertEqual(expected, str(self.client))
