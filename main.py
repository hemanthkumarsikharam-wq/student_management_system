<<<<<<< HEAD
from library.management import Library
=======

from student_management.student import StudentManager
>>>>>>> 15ef4f41ded29c683c86c30a778d1f386efb01d5


def main():

<<<<<<< HEAD
    library = Library()

    while True:

        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. Add Magazine")
        print("3. Register Member")
        print("4. Issue Item")
        print("5. Return Item")
        print("6. Display All Items")
        print("7. Display Available Items")
        print("8. Total Items")
        print("9. Exit")

        choice = input("Enter your choice: ")

        try:

            if choice == "1":

                item_id = input("Enter Book ID: ")
                title = input("Enter Book Title: ")
                author = input("Enter Author Name: ")

                library.add_book(item_id, title, author)

            elif choice == "2":

                item_id = input("Enter Magazine ID: ")
                title = input("Enter Magazine Title: ")
                issue = input("Enter Issue Number: ")

                library.add_magazine(item_id, title, issue)

            elif choice == "3":

                member_id = input("Enter Member ID: ")
                name = input("Enter Member Name: ")

                library.register_member(member_id, name)

            elif choice == "4":

                item_id = input("Enter Item ID: ")
                member_id = input("Enter Member ID: ")

                library.issue_item(item_id, member_id)

            elif choice == "5":

                item_id = input("Enter Item ID: ")
                member_id = input("Enter Member ID: ")

                library.return_item(item_id, member_id)

            elif choice == "6":

                library.display_items()

            elif choice == "7":

                for item in library.available_items():
                    print(item)

            elif choice == "8":

                print("Total Items:", len(library))

            elif choice == "9":

                print("Thank you for using Library Management System!")
                break

            else:
                print("Invalid choice. Try again.")

        except Exception as error:
            print("Operation failed:", error)


if __name__ == "__main__":
    main()
=======
    manager = StudentManager()

    while True:

        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View Student")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.view_student()

        elif choice == "3":
            manager.search_student()

        elif choice == "4":
            manager.update_student()

        elif choice == "5":
            manager.delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
>>>>>>> 15ef4f41ded29c683c86c30a778d1f386efb01d5
