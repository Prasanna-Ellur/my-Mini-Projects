class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        book = input("Enter the name of the book: ")
        year = int(input("Enter the year of the book: "))
        author = input("Enter the author name: ")
        book_id = int(input("Enter the book id: "))
        self.books.append(
            {
                "book": book,
                "year": year,
                "author": author,
                "id": book_id
            }
        )
        print("Book added successfully.")

    def search_book(self):
        query = input("Enter the title of the book or author: ").lower()
        found = False
        for b in self.books:
            if query in b["book"].lower() or query in b["author"].lower():
                print("Book found:", b)
                found = True
        if not found:
            print("Book is not available.")

    def remove_book(self):
        book_id = int(input("Enter the id of the book: "))
        for b in self.books:
            if b["id"] == book_id:
                self.books.remove(b)
                print("Book is removed.")
                return
        print("Book is not available.")

    def menu(self):
        while True:
            print("1. Add book")
            print("2. Search book")
            print("3. Remove book")
            print("4. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                self.add_book()
            elif choice == "2":
                self.search_book()
            elif choice == "3":
                self.remove_book()
            elif choice == "4":
                print("Exit")
                break
            else:
                print("Invalid choice.")

if __name__ == "__main__":
    lib = Library()
    lib.menu()
