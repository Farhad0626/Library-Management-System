def total_price(books):
    result = 0

    for book in books:
        result += book.price

    return result
