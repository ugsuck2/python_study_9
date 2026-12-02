
# 정적 속성, 정적 메소드   
# 클래스속성, 클래스메소드

# 클래스 속성 : 모든 인스턴스가 공유 사용

class Person:

    count = 0 # 클래스 속성

    def __init__(self,name):
        self.name = name  # 인스턴스 속성( 각 생성된 객체들이 독립적으로 보유한 )
        Person.count += 1 # 클래스이름.속성

p1 = Person('제임스')   # 생성할 때마다 클래스 속성 Person.count += 1 증가
p2 = Person('마리아')
print(Person.count)  #2
p3 = Person('마이크')
print(Person.count)  #3

class Bag:
    # 클래스속성
    items = [] # 가방안에 담긴 품목들 리스트
    # __init__ 생략   생성자에서 딱히 할일 없으면 생략 가능
    def put(self,item):
        self.items.append(item)

b1 = Bag()
b1.put('책')
b2 = Bag()
b2.put('안경')

# 생성자에서 self.items = [] 이것을 안해줬기 때문에 클래스 속성인 items 리스트에 다 저장된다
print(b1.items)  # 인스턴스객체.속성  --> self.items를 찾다가 없으면 클래스속성 .items
print(b2.items)
print(Bag.items)  # 클래스속성 접근

class Bag2:
    def __init__(self):
        self.items = []
    def put(self,item):
            self.items.append(item)    

b3 = Bag2()
b3.put('텀블러')
b4 = Bag2()
b4.put('라면')            

print(b3.items)  
print(b4.items)
#print(Bag2.items)  클래스 속성 지정 안함

# 정적 메소드
class Calc:

    # 인스턴스 메소드
    def greeting(self): # 주체가 들어가있다
        print('안녕 난 계산기야')
    @staticmethod
    def add(a,b):    # 주체가 없다  self 매개변수 없이 선언
        print(a+b)

    @staticmethod    # @ : 데코레이터
    def mul(a,b):
        print(a*b)


Calc.add(10,20)
Calc.mul(4,6)

Calc.greeting('계산기')  #self가 있어야 작동함

c1 = Calc()
c1.greeting()  # c1 객체에게 greeting() 함수 호출


# 클래스 메소드 : 첫 매개변수 cls 클래스 자신
class Person2:
    count = 0 # 클래스 속성
    def __init__(self,name): #생성자
        self.name = name    # 인스턴스 속성 name 변수
        Person2.count += 1

    # 인스턴스 메소드
    def greeting(self): # 주체가 들어가있다
        print('안녕 난',self.name ,'야')

    @classmethod
    def print_count(cls) : # cls 클래스 여기서 cls는 Person2 클래스를 의미
        print(f'Person2 {cls.count} 명 생성되었습니다.')

    @classmethod
    def create(cls,name) :          #생성 패턴  (Factory 패턴)
        # 추가 저장 기능
        # 필터 로직
        return cls(name)
    

james = Person2('제임스') # 선언 직접
Person2.print_count()
    
maria = Person2.create('마리아') # 클래스에 생성 패턴
Person2.print_count()
print(maria.name)

"""
#정리

인스턴스 메소드       메소드(self)              : 생성된 인스턴스객체가 수행하는 기능
클래스 메소드         메소드(cls)    @classmethod   : 클래스 자체 속성을 활용해서 수행 기능
정적 메소드           메소드()       @staticmethod  : 인스턴스와 클래스 속성 관계없이 그냥 일반 함수
"""

# 한 계좌에서 거래당 처리 가능한 금액 최대 100000000 (1억)


class Account:

    def __init__(self,balance):
        self.balance = balance

    def show_balance(self): # 인스턴스 메소드 각자 가진 잔액을 표시
        print('잔액은 : ',self.balance)

    @staticmethod
    def valid_one_trade(amount):
        return 0 <= amount <= 100000000

a1 = Account(5000)
a1.show_balance()
print(Account.valid_one_trade(5000000))