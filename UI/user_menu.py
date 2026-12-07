from models.user import User
from UI.inputs import Inputs


class UserMenu:

    def __init__(self, library):
        self.library = library

        self.actions = {
            "1": self.add_user,
            "2": self.show_users,
            "3": self.borrow_book,
            "4": self.return_book,
            "5": self.show_borrowed_books,
            "6": self.show_borrowed_count
        }

    @staticmethod
    def display_menu():
        print("\n========== USER MANAGEMENT ==========")
        print("1. Add User")
        print("2. Show Users")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show Borrowed Books")
        print("6. Show Borrowed Books Count")
        print("0. Back to Main Menu")
        print("=====================================")

    def get_menu_choice(self):
        valid_choices = [*self.actions.keys(), "0"]

        return Inputs.get_choice(
            "Choose an option: ",
            valid_choices
        )

    def execute_action(self, choice):
        if choice == "0":
            return False

        action = self.actions.get(choice)

        if action is None:
            print("Invalid action.")
            return True

        action()
        return True

    def show(self):
        while True:
            self.display_menu()

            choice = self.get_menu_choice()

            if not self.execute_action(choice):
                break

    def add_user(self):
        name = Inputs.get_name("Enter user name: ")

        user = User(name)

        if self.library.add_user(user):
            print("User added successfully.")
        else:
            print("Could not add user.")

    def show_users(self):
        users = self.library.users

        if not users:
            print("No users available.")
            return

        for index, user in enumerate(users, start=1):
            print(f"{index}. {user.name}")

    def borrow_book(self):
        user = self.select_user()

        if user is None:
            return

        book = self.select_book()

        if book is None:
            return

        success, message = self.library.borrow_book(user, book)

        print(message)

    def return_book(self):
        user = self.select_user()

        if user is None:
            return

        borrowed_books = user.borrowed_books

        if not borrowed_books:
            print("This user has no borrowed books.")
            return

        book = self.select_book(borrowed_books)

        if book is None:
            return

        success, message = self.library.return_book(user, book)

        print(message)

    def show_borrowed_books(self):
        user = self.select_user()

        if user is None:
            return

        books = user.borrowed_books

        if not books:
            print("No borrowed books.")
            return

        print(f"\nBorrowed books by {user.name}:")

        for index, book in enumerate(books, start=1):
            print(f"{index}. {book.title} - {book.author}")

    def show_borrowed_count(self):
        user = self.select_user()

        if user is None:
            return

        print(
            f"Borrowed books count: {user.borrowed_count()}"
        )

    def select_user(self):
        users = self.library.users

        if not users:
            print("No users available.")
            return None

        print("\nSelect a user:")

        for index, user in enumerate(users, start=1):
            print(f"{index}. {user.name}")

        index = Inputs.get_index(
            "Enter user number: ",
            users
        )

        return users[index]

    def select_book(self, books=None):
        if books is None:
            books = self.library.books

        if not books:
            print("No books available.")
            return None

        print("\nSelect a book:")

        for index, book in enumerate(books, start=1):
            print(f"{index}. {book.title} - {book.author}")

        index = Inputs.get_index(
            "Enter book number: ",
            books
        )

        return books[index]