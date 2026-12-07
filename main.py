from services.library import Library
from services.search_engine import SearchEngine
from UI.main_menu import MainMenu


def main():
    library = Library()
    search_engine = SearchEngine(library)

    menu = MainMenu(library, search_engine)

    menu.show_main_menu()


if __name__ == "__main__":
    main()
