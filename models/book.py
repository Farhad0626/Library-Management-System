class Book:
    def __init__(self, title, author, price):
        if price < 0:
            raise ValueError("Your price is not valid.")

        self.title = title
        self.author = author
        self.price = price

    def info(self):
        return (
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Price: {self.price}"
        )

    def discount(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("Invalid discount percentage.")

        result = self.price * (percent / 100)
        self.price -= result

    def __str__(self):
        return self.info()

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.price})"

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented

        return (
            self.title == other.title
            and self.author == other.author
        )

    def __lt__(self, other):
        if not isinstance(other, Book):
            return NotImplemented

        return self.price < other.price

    def __gt__(self, other):
        if not isinstance(other, Book):
            return NotImplemented

        return self.price > other.price

    def __int__(self):
        return int(self.price)

    def __len__(self):
        return len(self.title)
