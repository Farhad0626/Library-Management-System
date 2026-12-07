from models.book import Book
from services.helpers import total_price
from UI.inputs import Inputs


class BookMenu:

    def __init__(self, library, search_engine):
        self.library = library
        self.search_engine = search_engine

        self.actions = {
            "1": self.add_book,
            "2": self.remove_book,
            "3": self.show_books,
            "4": self.search_book,
            "5": self.show_book_info,
            "6": self.calculate_discount,
            "7": self.compare_books,
            "8": self.convert_price,
            "9": self.show_title_length,
            "10": self.calculate_total_price
        }

    @staticmethod
    def display_menu():
        print("\n========== BOOK MANAGEMENT ==========")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Show Books")
        print("4. Search Book")
        print("5. Show Book Information")
        print("6. Calculate Discount")
        print("7. Compare Books")
        print("8. Convert Price")
        print("9. Show Title Length")
        print("10. Calculate Total Price")
        print("0. Back to Main Menu")
        print("=========================================")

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

    def add_book(self):
        title = Inputs.get_text("Enter book title: ")
        author = Inputs.get_name("Enter author name: ")
        price = Inputs.get_price("Enter book price: ")

        book = Book(title, author, price)

        if self.library.add_book(book):
            print("Book added successfully.")
        else:
            print("Could not add book.")

    def remove_book(self):
        book = self.select_book()

        if book is None:
            return

        if self.library.remove_book(book):
            print("Book removed successfully.")
        else:
            print("Could not remove book.")

    def show_books(self):
        books = self.library.books

        if not books:
            print("No books available.")
            return

        for index, book in enumerate(books, start=1):
            print(f"\n{index}.")
            print(book)

    def search_book(self):
        keyword = Inputs.get_keyword("Enter search keyword: ")

        results = self.search_engine(keyword)

        if not results:
            print("No matching books found.")
            return

        print("\nSearch Results:")

        for index, book in enumerate(results, start=1):
            print(f"{index}. {book.title} - {book.author}")

    def show_book_info(self):
        book = self.select_book()

        if book is not None:
            print(book)

    def calculate_discount(self):
        book = self.select_book()

        if book is None:
            return

        discount = Inputs.get_discount(
            "Enter discount percentage: "
        )

        original_price = book.price
        book.discount(discount)
        discounted_price = book.price

        print(f"Original Price: {original_price}")
        print(f"Discounted Price: {discounted_price}")

    def compare_books(self):
        first_book = self.select_book("Select first book:")

        if first_book is None:
            return

        second_book = self.select_book("Select second book:")

        if second_book is None:
            return

        if first_book == second_book:
            print("Both books are equal.")
        else:
            print("Books are different.")

    def convert_price(self):
        book = self.select_book()

        if book is None:
            return

        print(f"Integer price: {int(book)}")

    def show_title_length(self):
        book = self.select_book()

        if book is None:
            return

        print(f"Title length: {len(book)}")

    def calculate_total_price(self):
        books = self.library.books

        if not books:
            print("No books available.")
            return

        result = total_price(books)

        print(f"Total price of all books: {result}")

    def select_book(self, message="Select a book:"):
        books = self.library.books

        if not books:
            print("No books available.")
            return None

        print(f"\n{message}")

        for index, book in enumerate(books, start=1):
            print(f"{index}. {book.title} - {book.author}")

        index = Inputs.get_index(
            "Enter book number: ",
            books
        )

        return books[index]