class Book:
    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price

    def info(self):
        print(f'{self.title} / {self.author} / {self.price:,}')

animal = Book('동물농장','조지오웰',13600)
human = Book('데일카네기의 인간관계론','데일카네기',15900)

animal.info()
human.info()

class Rectangle:
    def __init__(self,width,height):
        self.width = width
        self.height = height

    def area(self):
        return self.width*self.height

    def perimeter(self):
        return (self.width+self.height)*2

    def is_square(self):
        return self.width == self.height

r = Rectangle(4, 6)
print(r.area(), r.perimeter(), r.is_square())
print(Rectangle(5, 5).is_square()) 