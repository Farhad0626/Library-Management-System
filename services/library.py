
from models.book import Book
from models.user import User
from validation.validators import Validators


class Library:

    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, book):
        if not isinstance(book, Book):
            return False

        if not Validators.is_valid_price(book.price):
            return False

        for existing_book in self.books:
            if existing_book is book:
                return False

        self.books.append(book)
        return True

    def remove_book(self, book):
        book_exists = False

        for existing_book in self.books:
            if existing_book is book:
                book_exists = True
                break

        if not book_exists:
            return False

        if self.is_book_borrowed(book):
            return False

        self.books.remove(book)
        return True

    def list_books(self):
        return self.books

    def add_user(self, user):
        if not isinstance(user, User):
            return False

        for existing_user in self.users:
            if existing_user is user:
                return False

        self.users.append(user)
        return True

    def list_users(self):
        return self.users

    def borrow_book(self, user, book):

        if not any(existing is user for existing in self.users):
            return False, "User does not exist in the library."

        if not any(existing is book for existing in self.books):
            return False, "Book does not exist in the library."

        if self.is_book_borrowed(book):
            return False, "This book is already borrowed."

        if user.borrow(book):
            return True, "Book borrowed successfully."

        return False, "Could not borrow this book."

    def return_book(self, user, book):

        if not any(existing is user for existing in self.users):
            return False, "User does not exist in the library."

        if not any(existing is book for existing in user.borrowed_books):
            return False, "This user has not borrowed this book."

        if user.returning(book):
            return True, "Book returned successfully."

        return False, "Could not return this book."

    def is_book_borrowed(self, book):
        for user in self.users:
            if any(
                borrowed_book is book
                for borrowed_book in user.borrowed_books
            ):
                return True

        return False
