class Box:
    def __init__(self,name,weight):
        self.name = name
        self.weight = weight

    def is_heavier(self,other):
        if self.weight > other.weight:
            return True
        else:
            return False

    def total_weight(self,other):
        return self.weight+other.weight

a = Box('A상자', 12)
b = Box('B상자', 8)
print(a.is_heavier(b), b.is_heavier(a), a.total_weight(b))


class Cart:
    def __init__(self,owner,items=None):
        self.owner = owner
        self.items = items if items is not None else {}

    def add(self,name,price):
        self.items[name] = price

    def total(self):
        total = 0
        for price in self.items.values():
            total = total + price
        return total
    
    def level(self):
        if self.total()>=50000:
            return 'VIP'
        elif self.total()>=20000:
            return '일반'
        else :
            return '신규'


c = Cart('홍길동')
c.add('키보드', 30000)
c.add('마우스', 15000)
c.add('패드', 8000)
print(c.items)
print(c.total(), c.level())

c2 = Cart('마리아')
c2.add('펜', 3000)
print(c2.total(), c2.level())



class Vehicle:
    def __init__(self,name):
        self.name = name
    def move(self):
        return (f'{self.name} : 이동합니다' )

class Car(Vehicle):
    def __init__(self, name):
        super().__init__(name)

    def move(self):
        return (f'{self.name} : 도로를 달립니다.')

class Boat(Vehicle):
    def __init__(self, name):
        super().__init__(name)

    def move(self):
        return (f'{self.name} : 물위를 갑니다.')

class Bike(Vehicle):
    pass

vehicles = [Car('승용차'), Boat('요트'), Bike('자전거')]

for machine in vehicles:
    print(machine.move())