class publisher:

    
    def __init__(self,name): 
        self.name=name
    def display(self):
        print("publisher name:",self.name)
class Book(publisher):
    def __init__(self,name,title,author):
        super().__init__(name)
        self.title=title
        self.author=author
    def display(self):
        print("publisher Name:",self.name)
        print("Book Title:",self.title)
        print("Author:",self.author)
class Python(Book):
    def __init__(self,name,title,author,price,no_of_pages):
        super().__init__(name,title,author)
        self.price=price
        self.no_of_pages=no_of_pages
    def display(self):
        super().display()
        print("pages:",self.price)
        print("no of pages:",self.no_of_pages)
p=Python("ABC publications","python programming","guido van rossum",500,250)
p.display()
        
