# Simple book management system

books = []  # list of dictionaries


def find_book(title):
    # look for the book by title
    for book in books:
        if book["title"].lower() == title.lower():
            return book
    return None


def add_book(title, author):
    if find_book(title) != None:
        print("Book already exists.")
    else:
        books.append({"title": title, "author": author})
        print("Book added:", title, "by", author)


def remove_book(title):
    book = find_book(title)
    if book == None:
        print("Book not found")
    else:
        books.remove(book)
        print("Book removed:", title)


def search_book(title):
    book = find_book(title)
    if book == None:
        print("Book not found")
    else:
        print("Book found:", book["title"], "by", book["author"])


error_msg = "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."

while True:
    command = input("Enter command (or EXIT to stop): ").strip()

    if command.upper() == "EXIT":
        break

    parts = command.split(" ", 1)

    # need at least the action and something after it
    if len(parts) < 2:
        print(error_msg)
        continue

    action = parts[0].upper()
    details = parts[1].strip()

    if action == "ADD":
        # ADD title, author
        if "," not in details:
            print(error_msg)
        else:
            info = details.split(",", 1)
            add_book(info[0].strip(), info[1].strip())
    elif action == "REMOVE":
        remove_book(details)
    elif action == "SEARCH":
        search_book(details)
    else:
        print(error_msg)
