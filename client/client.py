"""
Description: A class to manage Client objects.
"""
__author__ = "Lalaine Balmediano"
__version__ = "1.0.0"

from email_validator import validate_email, EmailNotValidError

class Client:
    """
    Client class: maintain client data.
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

        Raises: ValueError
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
        
        email_address = "email@pixell-river.com"

        try: 
            validated_email = validate_email(email_address, 
                                             check_deliverability = False)
        except EmailNotValidError as e:
            print("Invalid email address.")
        # raise EmailValidError("Invalid email address.")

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