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
        self._load_data()

    def _load_data(self):
        data = load_data()

        for item_data in data["items"]:
            item_type = item_data.get("type")
            if item_type == "book":
                item = Book(
                    item_data["item_id"],
                    item_data["title"],
                    item_data["author"]
                )
            elif item_type == "magazine":
                item = Magazine(
                    item_data["item_id"],
                    item_data["title"],
                    item_data["issue_number"]
                )
            else:
                continue

            if item_data.get("is_borrowed", False):
                item.borrow()
            self.items[item.item_id] = item

        for member_data in data["members"]:
            member = Member(member_data["member_id"], member_data["name"])
            for item_id in member_data.get("borrowed_items", []):
                member.borrow_item(item_id)
            self.members[member.member_id] = member

    def _save_data(self):
        items = []
        for item in self.items.values():
            item_data = {
                "item_id": item.item_id,
                "title": item.title,
                "is_borrowed": item.is_borrowed
            }
            if isinstance(item, Book):
                item_data["type"] = "book"
                item_data["author"] = item.author
            elif isinstance(item, Magazine):
                item_data["type"] = "magazine"
                item_data["issue_number"] = item.issue_number
            items.append(item_data)

        members = [
            {
                "member_id": member.member_id,
                "name": member.name,
                "borrowed_items": member.borrowed_items
            }
            for member in self.members.values()
        ]

        save_data({"items": items, "members": members})

    @log_action
    def add_book(self, item_id, title, author):

        if item_id in self.items:
            raise ValueError("Item ID already exists.")

        book = Book(item_id, title, author)
        self.items[item_id] = book
        self._save_data()

        print("Book added successfully!")

    @log_action
    def add_magazine(self, item_id, title, issue_number):

        if item_id in self.items:
            raise ValueError("Item ID already exists.")

        magazine = Magazine(item_id, title, issue_number)
        self.items[item_id] = magazine
        self._save_data()

        print("Magazine added successfully!")

    @log_action
    def register_member(self, member_id, name):

        if member_id in self.members:
            raise ValueError("Member already exists.")

        self.members[member_id] = Member(member_id, name)
        self._save_data()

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
        self._save_data()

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
        self._save_data()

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