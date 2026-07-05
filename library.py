class Book:
    
    def __init__(self,id,title,author,copies):
        self.id = id
        self.title = title
        self.author = author
        self.copies = copies
        
    def borrow(self):
        if self.copies <= 0:
            raise ValueError("Book Out of Stock")

        self.copies -= 1
        return True



