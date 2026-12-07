from validation.validators import Validators


class Inputs:

    @staticmethod
    def get_text(prompt):
        while True:
            value = input(prompt)

            if Validators.is_valid_text(value):
                return value

            print("Input cannot be empty.")

    @staticmethod
    def get_name(prompt):
        while True:
            value = input(prompt).strip()

            if Validators.is_valid_name(value):
                return value

            print("Name must contain at least 3 characters and it should be a string.")

    @staticmethod
    def get_keyword(prompt):
        while True:
            value = input(prompt)

            if Validators.is_valid_keyword(value):
                return value

            print("Keyword cannot be empty.")

    @staticmethod
    def get_price(prompt):
        while True:
            try:
                value = input(prompt)
                value = float(value)

                if Validators.is_valid_price(value):
                    return value

                print("Price cannot be negative.")

            except ValueError:
                print("Please enter a valid number.")

    @staticmethod
    def get_discount(prompt):
        while True:
            try:
                value = input(prompt)
                value = float(value)

                if Validators.is_valid_discount(value):
                    return value

                print("Discount must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    @staticmethod
    def get_integer(prompt):
        while True:
            try:
                value = input(prompt)
                value = int(value)

                if Validators.is_valid_integer(value):
                    return value
                print("Invalid integer.")

            except ValueError:
                print("Please enter a valid integer.")

    @staticmethod
    def get_choice(prompt, valid_choices):
        while True:
            value = input(prompt)

            if Validators.is_valid_choice(value, valid_choices):
                return value

            print("Invalid option. Please try again.")

    @staticmethod
    def get_index(prompt, collection):
        if not Validators.is_valid_collection(collection):
            print("No items available.")
            return None

        while True:
            index = Inputs.get_integer(prompt) - 1

            if Validators.is_valid_index(index, len(collection)):
                return index

            print(f"Enter a number between 1 and {len(collection)}.")
