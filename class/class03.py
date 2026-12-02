
# 클래스 상속
# 상속 : 물려받기 ... 기존 (부모) 클래스 기능을 물려받아서 새 클래스 만들기

# class 새클래스(부모클래스):

class Person:
    def greeting(self):
        print('안녕하세요~Person')

class Student(Person):
    def study(self):
        print('공부하기~ Student')


s1 = Student()
s1.study()
s1.greeting()

print( isinstance(s1,Student))
print( isinstance(s1,Person))
print(issubclass(Student,Person))  # 자식 클래스인지 체크

# 상속관계 (is-a) vs 포함관계 (has-a)
# Student는 Person이다.
# Driver는 Person이다.
# Cat은 Person이다? -> XXX

# 학생은 사람을 가지고 있다?
# 학생은 가방을 가지고 있다.
# 학생은 볼펜을 가지고 있다.  학생 has a 볼펜     -> 내부에 속성(변수)로 선언해서 사용

# 사람 목록을 관리.

class PersonList: # 사람관리하려는 클래스는 사람목록을 has a

    def __init__(self):
        self.person_list = []

    def append_person(self,person):
        self.person_list.append(person)
    
