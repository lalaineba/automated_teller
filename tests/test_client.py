"""
Description: Unit tests for the Client class.
Author: ACE Faculty
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_client.py
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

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
        # self.assertEqual("caitk@pixell-river.com", 
        #                 client._Client__email_address)