
class Student:
  def __init__(self,name,kor,eng):
    self.name = name
    self.kor = kor
    self.eng = eng

  def total(self):
    return self.eng+self.kor

  def average(self):   # 물어보기
    return self.total()/2

s1 = Student('철수', 90, 80)

print(s1.total())    # 170
print(s1.average())  # 85.0

print('-'*50)

class Bank_account :
  bank_name = '파이썬은행'
  def __init__(self,owner,balance=0):
    self.owner = owner
    self.balance = balance
    

  def deposit(self,amount):
    self.balance = self.balance + amount

  def withdraw(self,amount):
    if amount>self.balance:
      print('잔액이 부족합니다')
      return
    self.balance = self.balance - amount

  def show_balance(self):
    print(f'{self.owner}님의 계좌 잔액은 {self.balance:,}원 입니다.')

account = Bank_account('철수', 10000)

account.deposit(5000)
account.withdraw(3000)
account.show_balance()