print("Creating a library system for books using Python")
print()
library={}

def save_books():
    with open("library.txt","w")as file:
        for book_id, details in library.items():
            file.write(f"{book_id},{details["title"]},{details["author"]},{details["category"]},{details["copies"]}\n")

def load_books():
    try:
        with open("library.txt","r") as file:
            for line in file:
                book_id,title,author,category,copies= line.strip().split(",")

                library[book_id]={
                    "title":title,
                    "author": author,
                    "category": category,
                    "copies": int(copies)
                }
    except FileNotFoundError:
        pass
load_books()



while True:
    print("Welcome To Ferdinard's Library")
    print()
    print("1.Add Books")
    print("2.Display Books")
    print("3.Search Book")
    print("4.Update Book")
    print("5.Delete Book")
    print("6.Borrow Or Return Book")
    print("8.Highest & Lowest Copies")
    print("9.Total Books")
    print()

    option=int(input("Select Option To Continue :"))
    print()
    if option==1:
        print("====Add Books====")
        book_id=input("Enter the Book ID :")
        title=input("Enter book title :")
        author=input("Enter Author's name :")
        category=input("Choose Category :")
        copies=int(input("Enter book copies :"))

        library[book_id]={
            "title":title,
            "author":author,
            "category":category,
            "copies":copies
        }
        save_books()


    elif option==2:
        print("====Available Books====")
        if len(library)==0:
            print("No books available!")
            print()
        else:
            for book_id, details in library.items():
                print("Book ID:",book_id)
                print("Title :",library[book_id]["title"])
                print("Author :",library[book_id]["author"])
                print("Category :",library[book_id]["category"])
                print("Copies :",library[book_id]["copies"])
                print()
    elif option==3:
        print("====Search Book====")
        print()
        while True:
            print("1.By ID")
            print("2.By Title")
            print("3.By Category")
            print("4.Leave Search")
            print()
            choice=int(input("Enter your choice :"))
            print()
            if choice==1:
                search_id=input("Enter Book ID :")
                print()
                if search_id in library:
                    print("Title :",library[search_id]["title"])
                    print("Author :",library[search_id]["author"])
                    print("Category :",library[search_id]["category"])
                    print("Copies :",library[search_id]["copies"])
                else:
                    print("Invalid Book ID.")
                    print()
                    
            elif choice==2:
                search_title=input("Enter Book Title :")
                print()

                found=False

                for book_id, details in library.items():
                    if details["title"]==search_title:
                        print("Book ID :",book_id)
                        print("Title :",details["title"])
                        print("Author :",details["author"])
                        print("Category :",details["category"])
                        print("Copies :",details["copies"])
                        found= True
                if not found:
                    print("Book not found.")
                    
            elif choice==3:
                search_category=input("Enter Book Category :")
                print()
                found= False

                for book_id, details in library.items():
                    if details["category"]== search_category:
                        print(f"Book ID: {book_id}")
                        print(f"Title: {details["title"]}")
                        print(f"Author: {details["author"]}")
                        print(f"Copies: {details["copies"]}")
                        found=True
                if not found:
                    print("No book is in Category.")
                    print()
            elif choice==4:
                print()
                break
                
    elif option==4:
        print("====Update Book====")
        while True:
            print("1.Update Title")
            print("2.Update Category")
            print("3.Update Author")
            print("4.Update Copies")
            print("5.Exit Update")
            print()
            choice=int(input("Choose Update Option:"))
            print()
            if choice==1:
                print("====Update Title====")
                book_id=input("Enter Book ID :")
                if book_id in library:
                    new_title=input("Enter New Title :")
                    library[book_id]["title"]=new_title
                    print()
            elif choice==2:
                print("====Update Category====")
                book_id=input("Enter the Book ID :")
                if book_id in library:
                    new_category=input("Enter New Category :")
                    library[book_id]["category"]=new_category
                    print()
            elif choice==3:
                print("====Update Author====")
                book_id=input("Enter Book ID :")
                if book_id in library:
                    new_author=input("Enter New Author :")
                    library[book_id]["author"]=new_author
                    print()
            elif choice==4:
                print("====Update Copies====")
                book_id=input("Enter Book ID :")
                if book_id in library:
                    new_copies=int(input("Enter New Copies :"))
                    library[book_id]["copies"]=new_copies
                    print()
            elif choice==5:
                print()
                save_books()
                break
    elif option==5:
        print("====Delete Book====")
        delete_id=input("Enter Book ID :")
        print()
        if delete_id in library:
            while True:
                print("Are You Sure?")
                print("1.Yes")
                print("2.No")
                choice=int(input("Enter Your Choice :"))
                if choice==1:
                    del(library[delete_id])
                elif choice==2:
                    print()
                    save_books()
                    break
        else:
            print("Book not found.")
    elif option==6:
        print("====Borrow Or Return Book====")
        while True:
            print("1.Borrow Book")
            print("2.Return Book")
            print("3.Leave Section")
            print()
            choice=int(input("Choose your choice :"))
            print()
            if choice==1:
                print("====Borrow Book====")
                book_id=input("Enter Book ID to borrow :")
                if book_id in library:
                    if library[book_id]["copies"]>0:
                        library[book_id]["copies"]-=1
                        print(f"{library[book_id]["title"]} borrowed successfully.")
                    else:
                        print("Sorry, book is out of stock.")
                        print()
            elif choice==2:
                print("====Return Book====")
                book_id=input("Enter Book ID to return book :")
                if book_id in library:
                    library[book_id]["copies"]+= 1
                    print(f"{library[book_id]["title"]} returned succesfully.")
                else:
                    print("No copies of book are currently borrowed.")
                    print()
                    save_books()
            elif choice==3:
                break
    elif option==8:
        print("====Highest & Lowest Copies====")
        while True:
            print("1.Highest Copies")
            print("2.Lowest Copies")
            print("3.Leave Section")
            print()
            choice=int(input("Enter your choice :"))
            print()
            if choice ==1:

                highest_copies=max(library.items(), key=lambda x:x[1]["copies"])
                book_id, details =highest_copies

                print("====Book with Highest Copies====")
                print(f"Book ID: {book_id}") 
                print(f"Title: {details["title"]}")
                print(f"Copies: {details["copies"]}")
                print()
            elif choice==2:
                
                lowest_copies=min(library.items(), key= lambda x:x[1]["copies"])
                book_id, details= lowest_copies

                print("====Book with Lowest Copies====")
                print(f"Book ID: {book_id}")
                print(f"Title: {details["title"]}")
                print(f"Copies: {details["copies"]}")
                print()
            elif choice==3:
                break
    elif option==9:
        print("====Total Books====")
        print(f"Total Books :{len(library)}")
        print()
    elif option==10:
        break

    else:
        print("Invalid Input!")
    

            






             
