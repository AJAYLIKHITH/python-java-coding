class library:
    def __init__(self,NoFoBooks,books):
        #if self.NoFoBooks==len(self.books):
            self.books=books.split(" ")
            self.NoFoBooks=NoFoBooks
        #else:
            #print("mismatch in books and no of books")
    
    def showbooks(self):
            for i in range(0,self.NoFoBooks):
                print(self.books[i])
           
    def addbooks(self,newbook):
        self.books.append(newbook)
        self.NoFoBooks=self.NoFoBooks+1
    
    def noofbooks(self):
        if self.NoFoBooks==len(self.books):
            print("number of books =",self.NoFoBooks)
        else:
            print("mismatch in books and no of books")

print("welcome to library management system") 
ch=int(input("want to open library press 1 or else press 0\n"))
if ch==1:
    name=input("enter your library name\n")
    n=int(input("enter no of books\n"))
    books=input("enter books\n")
    name=library(n,books)
    option=int(input("enter your option\n1.showbooks and no of books\n2.addnewbook\n"))
    if option==1:
        name.showbooks()
        name.noofbooks()
    elif option==2:
        book=input("enter new book")
        name.addbooks(book)
    else:
        print("enter correct option")
    print("thank you!...")     
else:
    print("see you later!...")
        
        