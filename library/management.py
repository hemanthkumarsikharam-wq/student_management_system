from library.models import Book, Magazine, Member
from library.exceptions import (
    BookNotFoundError,
    BookAlreadyBorrowedError,
    MemberNotFoundError,
    BookNotBorrowedError
)
from library.decorators import log_action
from library.storage import load_data, save_data


class Library:

    def __init__(self):
        self.items = {}
        self.members = {}

    @log_action
    def add_book(self, item_id, title, author):

        if item_id in self.items:
            raise ValueError("Item ID already exists.")

        book = Book(item_id, title, author)
        self.items[item_id] = book

        print("Book added successfully!")

    @log_action
    def add_magazine(self, item_id, title, issue_number):

        if item_id in self.items:
            raise ValueError("Item ID already exists.")

        magazine = Magazine(item_id, title, issue_number)
        self.items[item_id] = magazine

        print("Magazine added successfully!")

    @log_action
    def register_member(self, member_id, name):

        if member_id in self.members:
            raise ValueError("Member already exists.")

        self.members[member_id] = Member(member_id, name)

        print("Member registered successfully!")

    @log_action
    def issue_item(self, item_id, member_id):

        if item_id not in self.items:
            raise BookNotFoundError("Item not found.")

        if member_id not in self.members:
            raise MemberNotFoundError("Member not found.")

        item = self.items[item_id]

        if item.is_borrowed:
            raise BookAlreadyBorrowedError(
                "Item is already borrowed."
            )

        item.borrow()
        self.members[member_id].borrow_item(item_id)

        print("Item issued successfully!")
        print("Loan period:", item.get_loan_period(), "days")

    @log_action
    def return_item(self, item_id, member_id):

        if item_id not in self.items:
            raise BookNotFoundError("Item not found.")

        if member_id not in self.members:
            raise MemberNotFoundError("Member not found.")

        item = self.items[item_id]
        member = self.members[member_id]

        if not item.is_borrowed:
            raise BookNotBorrowedError("Item is not borrowed.")

        if item_id not in member.borrowed_items:
            raise ValueError("This item was not issued to this member.")

        item.return_item()
        member.return_item(item_id)

        print("Item returned successfully!")

    # Iterator
    def __iter__(self):
        return iter(self.items.values())

    # Magic method
    def __len__(self):
        return len(self.items)

    # Generator
    def available_items(self):

        for item in self.items.values():

            if not item.is_borrowed:
                yield item

    def display_items(self):

        if not self.items:
            print("No items available.")
            return

        for item in self.items.values():

            status = "Borrowed" if item.is_borrowed else "Available"

            print(item, "-", status)