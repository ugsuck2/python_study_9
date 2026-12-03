import math
class Point2D:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def distance(self,other):
        return math.sqrt((self.x-other.x)**2 + (self.y-other.y)**2)

p1 = Point2D(30, 20)
p2 = Point2D(60, 50)

print(p1.distance(p2))

class Student:
    def __init__(self,name,scores=None):
        self.name = name
        self.scores = scores if scores is not None else {}

    def total(self):
        total = 0
        for score in self.scores.values():
            total = total + score
        return total

    def average(self):
        if len(self.scores) == 0:
            return 0
        return self.total()/len(self.scores)

    def grade(self):
        if self.average()>=90:
            return 'A'
        elif self.average()>=80:
            return 'B'
        elif self.average()>=70:
            return 'C'
        else :
            return 'D'

s1 = Student('이지혜', {'국어': 90, '영어': 80, '수학': 100})

s2 = Student('김민수', {'국어': 75, '영어': 85, '수학': 70, '과학': 90})

s3 = Student('박서연', {'국어': 95, '영어': 98, '수학': 92, '과학': 88, '사회': 100})

students = [s1, s2, s3]
for student in students:

    print(f'{student.name} 평균 : {student.average()}  학점 : {student.grade()}')


class Animal:
    def __init__(self,name):
        self.name = name
    def speak(self):
        return '...'

class Dog(Animal):
    def speak(self):
        return '멍멍'

class Cat(Animal):
    def speak(self):
        return '야옹'

class Cow(Animal):
    def speak(self):
        return '음머'

class Human(Animal):
    pass

animals = [
    Dog('바둑이'),
    Cat('나비'),
    Cow('얼룩이'),
    Human('이지은')
]

for animal in animals:
    print(animal.name, animal.speak())


