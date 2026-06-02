from models import Book, Member,Library

library=Library("Tetouan Library")
book1= Book("The alchemist ", "Pablo Esco,ar", 11.98, "Fiction")
book2 = Book("Clean code", "Robert martin", 37.12, "Programming")
book3= Book("Dune", "Frank Harbert", 15.22, "Science fiction")
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

member1 = Member("Ahmed", "ahmed@gmail.com", 25)
member2 =Member("Sara", "sara@gmail.com", 24)

library.add_member(member1)
library.add_member(member2)

library.show_books()
library.show_members()


#exemple with ahmed now
library.borrow_book("Ahmed", "Dune")

library.show_books()

library.return_book("Ahmed","Dune")
library.show_books()