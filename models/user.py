class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow(self, book):
        if book not in self.borrowed_books:
            self.borrowed_books.append(book)
            return True

        return False

    def returning(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            return True

        return False

    def borrowed_count(self):
        return len(self.borrowed_books)

    def show_borrowed_books(self):
        if not self.borrowed_books:
            print("No borrowed books.")
            return

        for index, book in enumerate(self.borrowed_books, start=1):
            print(f"{index}. {book.title} - {book.author}")

    def __len__(self):
        return len(self.borrowed_books)

    def __str__(self):
        books = "\n".join(
            f"- {book.title}" for book in self.borrowed_books
        )

        return f"Name: {self.name}\nBooks:\n{books or 'No borrowed books'}"

    def __repr__(self):
        return f"User('{self.name}', {self.borrowed_books!r})"
