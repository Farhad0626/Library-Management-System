from UI.book_menu import BookMenu
from UI.user_menu import UserMenu
from UI.inputs import Inputs


class MainMenu:

    def __init__(self, library, search_engine):

        self.book_menu = BookMenu(library, search_engine)
        self.user_menu = UserMenu(library)

        self.actions = {
            "1": self.book_menu.show,
            "2": self.user_menu.show
        }

    @staticmethod
    def display_main_menu():
        print("\n========== LIBRARY MANAGEMENT ==========")
        print("1. Book Management")
        print("2. User Management")
        print("0. Exit")
        print("=========================================")

    def get_main_menu_choice(self):
        return Inputs.get_choice(
            "Choose an option: ",
            ["0", "1", "2"]
        )

    def execute_main_action(self, choice):
        if choice == "0":
            return False

        action = self.actions.get(choice)

        if action is None:
            print("Invalid action.")
            return True

        action()
        return True

    def show_main_menu(self):
        while True:
            self.display_main_menu()

            choice = self.get_main_menu_choice()

            if not self.execute_main_action(choice):
                print("Goodbye!")
                break