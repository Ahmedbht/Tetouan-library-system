from validators import BookValidator, MemberValidator

class Book:
    def __init__(self, title,author,price, category):
        self.title = title
        self.author = author
        self.category = category
        self.price = price
        self.is_available = True

    def __str__(self):
        status = "available" if self.is_available else "not available"
        return f"{self.title} by {self.author} || {self.category} || ${self.price} || {status}"

class Member:
    def __init__(self, name, email, age):
        self.name= name
        self.email= email
        self.age= age
        #so every member starts with an empty list of borrowed books
        self.borrowed_books=[]
    def __str__(self):
        return f"{self.name} || {self.email}|| {self.age} years old|| {len(self.borrowed_books)} books borrowed"

class Library:
    def __init__(self, name):
        self.name = name
        self.books=[]
        self.members=[]
    #ADD book to library
   #ADD book to library
    def add_book(self, title, author, price, category):
        try:
            #pydantic validates the data
            validated = BookValidator(title=title, author=author, price=price, category=category)
            book = Book(validated.title, validated.author, validated.price, validated.category)
            self.books.append(book)
            print(f"Book '{book.title}' added succefully")
        except Exception as e:
            #if validation fails we catch the error and print it
            print(f"cant add book — validation failed: {e}")

    #method reguiter a new member
    def add_member(self, name, email, age):
        try:
            #pydantic validates the data
            validated = MemberValidator(name=name, email=email, age=age)
            member = Member(validated.name, validated.email, validated.age)
            self.members.append(member)
            print(f"member '{member.name}' added successfully")
        except Exception as e:
            #if validation fails we catch the error and print it
            print(f"cant add member — validation failed: {e}")
    #display all books
    def show_books(self):
        print(f"\n-- Books in {self.name} --")
        for book in self.books:
            print(book)
    #display all member
    def show_members(self):
        print(f"\n-- Members of {self.name} --")
        for member in self.members:
            print(member)
    
    #borrow book
    def borrow_book(self, member_name, book_title):
        member = next((m for m in self.members if m.name == member_name), None)
        book = next((b for b in self.books if b.title == book_title), None)

        if not member:
            print(f"Member '{member_name}' Not exist")
            return

        if not book:
            print(f"Book '{book_title}' not exist")
            return

        #now if book exist but already borrowed
        if not book.is_available:
            print(f"Book '{book_title}' is already borrowed so its not available right now")
            return

        #everythinf is good now so we borrow the book // we mark the book as not available
        book.is_available = False
        member.borrowed_books.append(book)
        print(f"'{book_title}' borrowed succefullt by {member_name}")

    def return_book(self, member_name, book_title):
        member = next((m for m in self.members if m.name == member_name), None)
        book = next((b for b in self.books if b.title == book_title), None)

        #if member doesnt exist
        if not member:
            print(f"Memebr '{member_name}' is not exist")
            return

        #if book doesnt exist in member borrowed list
        if book not in member.borrowed_books:
            print(f"'{book_title}' was not borrowed by {member_name}")
            return

        #everythins if good so we are okay
        book.is_available = True
        #remove books from member borrowed list
        member.borrowed_books.remove(book)
        print(f"'{book_title}' returned successfully by {member_name}")