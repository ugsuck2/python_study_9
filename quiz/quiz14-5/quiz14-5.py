class Person:
    def __init__(self,name,age,height,is_sleep=False,sex=None,kg=None,job=None,blood=None,health=None):
        self.name = name
        self.age = age
        self.height = height
        self.is_sleep = is_sleep
        self.sex = sex
        self.kg = kg
        self.job = job
        self.blood = blood
        self.health = health

    def print_info(self) :
        print(self.name,end=' ')
        print(self.age,end=' ')
        print(self.height,end=' ')
        print(self.is_sleep)

mike = Person('마이크', 30, 180, False)
john = Person('존',30,160,False)
mike.print_info()
john.print_info()
print(vars(mike)) #vars() 객체가 가지고 있는 속성들을 딕셔너리 형태로 변환

class Monitor:
    def __init__(self,inch,company,model):
        self.inch = inch
        self.company = company
        self.model = model

    def print_info(self):
        print(f'제조사 : {self.company}  모델명 : {self.model}   인치 : {self.inch}')
sam = Monitor(65,'삼성','더 프레임')
sam.print_info()

lg = Monitor(80,'엘지','올레드')
lg.print_info()

class TV_class:
    def __init__(self,company,year,inch):
        self.company = company
        self.year = year
        self.inch = inch

    def show(self):
        print(f'{self.company}제품 {self.year}년형 {self.inch}인치 TV')

my_tv = TV_class('LG', 2021, 43)
my_tv.show()    


class Circle:
    def __init__(self):
        self.radius = 0

    def set_radius(self,radius):
        self.radius = radius

    def get_area(self):
        return self.radius*self.radius*3.14

circle = Circle()
circle.set_radius(5)
print('넓이 :', circle.get_area()) 

class Rectangle:
    def __init__(self,h,w):
        self.h =h
        self.w =w

    def get_area(self):
        return self.h*self.w
    def get_perimeter(self):
        return (self.h+self.w)*2

rec = Rectangle(10, 5)
print('넓이 :', rec.get_area())  

class Triangle:
    def __init__(self):
        self.h = 0
        self.w = 0

    def set_size(self,h,w):
        self.h = h
        self.w = w

    def get_area(self):
        return self.h*self.w/2

tri = Triangle()
tri.set_size(6, 8)
print('넓이 :', tri.get_area()) 
        