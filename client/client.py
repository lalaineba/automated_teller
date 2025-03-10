"""
Description: A class to manage Client objects.
"""
__author__ = "Lalaine Balmediano"
__version__ = "2.0.0"

from email_validator import validate_email, EmailNotValidError
from patterns.observer.observer import Observer
from utility.file_utils import simulate_send_email
import datetime

class Client:
    """
    Client class: Maintains client data.
    """
    def __init__(self, client_number: int, 
                 first_name: str, 
                 last_name: str, 
                 email_address: str):
        """
        Initializes class attributes with argument values.

        Args:
            client_number (int): An integer value representing 
                                 the client number.
            first_name (str): A string value representing the client's 
                              first name.
            last_name (str): A string value representing the client's last name.
            email_address (str): A string value representing the client's 
                                 email address.

        Raises: 
            ValueError: When the client number is not an integer, first name, 
            and last name are blank.
        """
        if isinstance (client_number, int):
            self.__client_number = client_number
        else:
            raise ValueError("Client number must be an integer.")

        if len(first_name.strip()) > 0:
            self.__first_name = first_name
        else: 
            raise ValueError("First name cannot be blank.")

        if len(last_name.strip()) > 0:
            self.__last_name = last_name
        else:
            raise ValueError("Last name cannot be blank.")
        
        try: 
            validated_email = validate_email(email_address, 
                                             check_deliverability = False)
            self.__email_address = validated_email.normalized

        except EmailNotValidError as e:
            self.__email_address = "email@pixell-river.com"

    # ACCESSORS
    @property
    def client_number(self) -> int:
        """
        Accessor for the client_number attribute.

        Returns:
            int: The client number of the client.
        """
        return self.__client_number
    
    @property
    def first_name(self) -> str:
        """
        Accessor for the first_name attribute.

        Returns:
            str: The first name of the client.
        """
        return self.__first_name
    
    @property
    def last_name(self) -> str:
        """
        Accessor for the last_name attribute.

        Returns:
            str: The last name of the client.
        """
        return self.__last_name
    
    @property
    def email_address(self) -> str:
        """
        Accessor for the email_address attribute.

        Returns: 
            str: The email address of the client.
        """
        return self.__email_address
    
    def __str__(self) -> str:
        """
        Returns a string representation of the class instance.

        Returns:
            str: The client instance formatted as a string.
        """
        return(f"{self.__last_name.title()}, {self.__first_name.title()} " 
               + f"[{self.__client_number}] - {self.__email_address}")
    
    def update(self, message: str):
        """
        Performs some action if the observer has been notified.

        Args:
            message (str): The formatted string of the simulated email message.
        """
        #Observer.update()
        subject = f"ALERT: Unusual Activity: {datetime}"
        message = f"Notification for {self.__client_number}: \
                    {self.__first_name} {self.__last_name}: {message}"
        
        #return (simulate_send_email(self.__email_address, subject, message))
        print(f"{simulate_send_email\
                 ({self.__email_address}, {subject}, {message})}")
