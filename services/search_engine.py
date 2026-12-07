class SearchEngine:
    def __init__(self, library):
        self.library = library

    def __call__(self, keyword):
        result = []
        keyword = keyword.lower()

        for book in self.library.books:
            if keyword in book.title.lower():
                result.append(book)

        return result
