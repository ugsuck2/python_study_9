class Item:
  def __init__(self,name,price):
    self.name = name
    self.price = price

  def show(self):
    print(f'이름 : {self.name} , 가격 : {self.price}')

class Book(Item):
  def __init__(self,name,price, author):
    super().__init__(name,price)
    self.author = author
  def show(self):
    super().show()  # 부모클래스의 기능을 자식클래스 안에서 대신 불러쓰게 해주는 도구
    print(f'저자 : {self.author}')


b = Book('파이썬 입문', 18000, '홍길동')
b.show()


class Notifier:
  def send(self,msg):
    return '[기본] '+msg

class EmailNotifier(Notifier):
  def send(self,msg):
    return '[이메일] '+msg

class SmsNotifier(Notifier):
  def send(self,msg):
    return '[문자] '+msg

class PushNotifier(Notifier):
  pass


# item1 = EmailNotifier()
# item2 = SmsNotifier()
# item3 = PushNotifier()
notifiers = [EmailNotifier(),SmsNotifier(), PushNotifier()]

for n in notifiers :
  print(n.send('배송시작'))

class Library:
  def __init__(self):
        self.books = []

  def add_book(self, book):
        self.books.append(book)

  def find(self, title):
        for book in self.books:
            if book.name == title:
                return book
        return None

  def show_all(self):
        for book in self.books:
            book.show()

lib = Library()
lib.add_book(Book('파이썬 입문', 18000, '홍길동'))
lib.add_book(Book('웹 개발', 22000, '김철수'))

lib.show_all()

found = lib.find('웹 개발')
print(found.author)
print(lib.find('자바'))


print('-'*50)

class InsufficientBalanceError(Exception):
    pass

class Account:
  def __init__(self,balance):
    self.balance = balance

  def withdraw(self,amount):  
    if self.balance < amount:
      shortage = amount - self.balance
      raise InsufficientBalanceError(f'{shortage:,}원이 모자랍니다.')
    self.balance -= amount

acc = Account(10000)

for amount in [3000, 8000]:
    try:
        acc.withdraw(amount)
    except InsufficientBalanceError as e:
        print('잔액 부족:', e)
    else:
        print(f'잔액: {acc.balance}원')
    finally:
        print('거래 종료')