# Intermediate Software Development Automated Teller Project
This project will be developed over the course of several assignments. 
Each assignment will build on the work done in the previous assignment(s). 
Ultimately, an entire system will be created to manage bank transactions for 
clients who have one or more bank accounts.

## Author
Lalaine Balmediano

## Assignment
Assignment 1: Classes, Encapsulation and Unit Test Planning
This assignment will produce some foundational classes to be used in an overall 
system. The classes will incorporate the outcomes associated with Module 01. 
Specifically, these classes will incorporate encapsulation through the use of 
private attributes and public accessors and mutators. Additionally, these 
classes will benefit from thorough unit testing, including unit test planning. 

Assignment 2: Abstraction, Inheritance and Polymorphism
The BankAccount class will be used as a superclass from which more specific 
subclasses will be derived. Each subclass will inherit attributes and methods 
from the superclass, and will incorporate functionality specific to the 
subclass. Polymorphism will be realized by having each subclass provide their 
own unique implementation to a superclass method. Unit testing in this 
assignment will be limited to verifying the expected polymorphic behaviour.

Assignment 3: Design Patterns
In this assignment the Strategy Pattern will be applied to simplify and add 
scalability to the service charge functionality. In addition, the Observer 
Pattern will be introduced. Using the Observer Pattern a client will be 
notified whenever a large transaction takes place and/or whenever an account 
balance drops below a minimum value.

Assignment 4: Programming Paradigms
We will create a responsive Windows application using PySide6, focusing on event
handling to ensure our application can interact dynamically with user actions. 
We will use inheritance to extend provided superclasses with predefined window 
design, illustrating the power and flexibility of the OOP paradigm. We will 
manage application data by reading from files and organizing this data into 
dictionaries, which will serve as the backbone for processing and manipulation 
within the app. This assignment will bolster your understanding of event-driven 
programming as well as enhance your skills in data management, providing a 
holistic approach to developing modern applications with PySide6.

Assignment 5: Algorithms, Documentation and Distribution
we will incorporate a filtering algorithm into the GUI application so that the 
user can filter the bank account listing based on user-defined criteria. 
The project will be wrapped up by generating html help files for each of the 
classes based on the docstrings coded throughout the semester. The project will 
be packaged up into a user-friendly installer such that it may be distributed 
to users.

## Encapsulation
Encapsulation was achieved in the BankAccount class by grouping the attributes 
and methods within a single class. By doing encapsulation, the private 
attributes will not be not accessible outside of class.

## Polymorphism
Polymorphism was achieved in the BankAccount subclasses by making the 
BankAccount (superclass) abstract and having get_service_charges() an abstract 
method. This new abstract method must be implemented within each of the 
subclasses. The calculations for get_service_charges() are different for each 
account type, making the get_service_charges() a polymorphic method.

## Strategy Pattern
Strategy Pattern is being used in this application by creating a common 
interface (ServiceChargeStrategy abstract class) for all the strategy 
subclasses. Then, each strategy subclass will implement the abstract method of 
the ServiceChargeStrategy class based on the specific requirements/behaviours.
Then, these service charge strategies will be assigned to each BankAccount 
type appropriately.

## Observer Pattern
Observer Pattern is being used in this application to ensure that proper 
communication takes place in the clients of the bank. The Client class is 
the Observer in the Observer Pattern implementation, so it means that the 
client will receive the updates (message) when a certain event takes place in 
their account (like large transactions / low balance).

## Event-Driven Programming Paradigm

Event-Driven Programming Paradigm is used in this application to handle events 
performed by the user. Event handling is implemented in the ClientLookupWindow 
class such that when a user selects an account in the list (signal), the 
program responds by displaying that account information (slot) from the 
AccountDetailsWindow. This connection is created by using the connect method 
that connects the signal to the slot.
Lastly, signaling is incorporated to the AccountDetailsWindow to signal
the ClientLookupWindow when succesful transactions take place. Meaning, the 
balance changes in AccountDetailsWindow will be reflected real time in the 
ClientLookupWindow.

## Filtering

Filtering is used in this application by iterating over each row in the account 
table with certain filter criteria. This custom filtering algorithm lets users 
select a column to filter, enter filter text in the edit field, and apply or 
reset the filter with the toggle button.
