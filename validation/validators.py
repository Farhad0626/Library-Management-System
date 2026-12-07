class Validators:

    @staticmethod
    def is_valid_text(value):
        if isinstance(value, str):
            return True
        return False

    @staticmethod
    def is_valid_name(value):
        if (
            isinstance(value, str)
            and len(value.strip()) >= 3
        ):
            return True
        return False

    @staticmethod
    def is_valid_keyword(value):
        if isinstance(value, str):
            return True
        return False

    @staticmethod
    def is_valid_number(value):
        if (
            isinstance(value, (int, float))
            and not isinstance(value, bool)
        ):
            return True
        return False

    @staticmethod
    def is_valid_integer(value):
        if isinstance(value, int):
            return True
        return False

    @staticmethod
    def is_valid_price(price):
        if (
            Validators.is_valid_number(price)
            and price >= 0
        ):
            return True
        return False

    @staticmethod
    def is_valid_discount(percent):
        if (
            Validators.is_valid_number(percent)
            and 0 <= percent <= 100
        ):
            return True
        return False

    @staticmethod
    def is_valid_choice(choice, valid_choices):
        if choice in valid_choices:
            return True
        return False

    @staticmethod
    def is_valid_index(index, collection_length):
        if (
            Validators.is_valid_integer(index)
            and 0 <= index < collection_length
        ):
            return True
        return False

    @staticmethod
    def is_valid_collection(collection):
        if (
            isinstance(collection, (list, tuple))
            and len(collection) > 0
        ):
            return True
        return False
