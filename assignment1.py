# Base class
class Book:
    def __init__(self, title, author, pages, genre):
        self.title = title
        self.author = author
        self.pages = pages
        self.genre = genre
        self.__is_checked_out = False   # encapsulated/private attribute

    def book_info(self):
        print(f" '{self.title}' by {self.author} | Genre: {self.genre} | Pages: {self.pages}")

    def check_out(self):
        if not self.__is_checked_out:
            self.__is_checked_out = True
            print(f"'{self.title}' has been checked out ")
        else:
            print(f"'{self.title}' is already checked out ")

    def return_book(self):
        if self.__is_checked_out:
            self.__is_checked_out = False
            print(f"'{self.title}' has been returned ")
        else:
            print(f"'{self.title}' was not checked out")

# Derived class (Inheritance + Polymorphism)
class EBook(Book):
    def __init__(self, title, author, pages, genre, file_size):
        super().__init__(title, author, pages, genre)  # Inherit Book attributes
        self.file_size = file_size

    # Polymorphism: overriding book_info()
    def book_info(self):
        print(f" eBook: '{self.title}' by {self.author} | {self.pages} pages | {self.file_size}MB | Genre: {self.genre}")
