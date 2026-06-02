from models import Book, Member,Library

library=Library("Tetouan Library")
library.add_book("The alchemist ", "Pablo Esco,ar", 11.98, "Fiction")
library.add_book("Clean code", "Robert martin", 37.12, "Programming")
library.add_book("Dune", "Frank Harbert", 15.22, "Science fiction")

library.add_member("Ahmed", "ahmed@gmail.com", 25)
library.add_member("Sara", "sara@gmail.com", 24)

library.show_books()
library.show_members()


#exemple with ahmed now
library.borrow_book("Ahmed", "Dune")

library.show_books()

library.return_book("Ahmed","Dune")
library.show_books()

#test pydantic validation
print("\n--- Testing Pydantic Validation ---")

#test 1 —negative price
library.add_book("Bad Book", "Some Author", -50, "Fiction")

#test 2 invalid email
library.add_member("Bad Member", "notanemail", 25)

#test 3 — invalid age
library.add_member("Bad Member", "good@gmail.com", 200)