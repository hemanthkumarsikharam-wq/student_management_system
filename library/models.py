from abc import ABC, abstractmethod


# Abstraction
class LibraryItem(ABC):

    def __init__(self, item_id, title):
        self.item_id = item_id
        self.title = title
        self._is_borrowed = False

    @abstractmethod
    def get_loan_period(self):
        pass

    def borrow(self):
        self._is_borrowed = True

    def return_item(self):
        self._is_borrowed = False

    @property
    def is_borrowed(self):
        return self._is_borrowed

    # Magic method
    def __str__(self):
        return f"{self.title} - {self.item_id}"


# Inheritance
class Book(LibraryItem):

    def __init__(self, item_id, title, author):
        super().__init__(item_id, title)
        self.author = author

    # Polymorphism
    def get_loan_period(self):
        return 14


# Inheritance
class Magazine(LibraryItem):

    def __init__(self, item_id, title, issue_number):
        super().__init__(item_id, title)
        self.issue_number = issue_number

    # Polymorphism
    def get_loan_period(self):
        return 7


# Member class
class Member:

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.__borrowed_items = []

    def borrow_item(self, item_id):
        self.__borrowed_items.append(item_id)

    def return_item(self, item_id):
        self.__borrowed_items.remove(item_id)

    @property
    def borrowed_items(self):
        return self.__borrowed_items.copy()

    def __str__(self):
        return f"{self.member_id} - {self.name}"