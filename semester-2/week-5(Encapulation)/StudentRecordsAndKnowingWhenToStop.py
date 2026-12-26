# Objective: Design a protected Library class.

# Tools: Python 3 and any editor or terminal

# Create Library with a private list of books.
# Add add_book, remove_book and search_by_title.
# Make sure outside code cannot change the list directly.
# Expected result: Operations work; library.books is not available.


class Library:
    def __init__(self):
        self.__books = []

    def add_book(self, book):
        self.__books.append(book)
        print(f"The {book} is added.")

    def remove_book(self, book):
        if book in self.__books:
            self.__books.remove(book)
            print(f"The {book} is removed.")
        else:
            print("Book not found.")

    def search_by_title(self, title):
        if title in self.__books:
            print("Book found.")
        else:
            print("Book not found.")


library = Library()

library.add_book("Atomic Habits")
library.search_by_title("Atomic Habits")
library.remove_book("Atomic Habits")
library.search_by_title("Atomic Habits")
