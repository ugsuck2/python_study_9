scores = [
    ('철수', 85),
    ('영희', 95),
    ('민수', 70),
    ('지우', 90)
]
print(sorted(scores,key=lambda x: x[1],reverse=True))

numbers = [1, 4, 7, 10, 13, 16, 19, 22]

print(list(filter(lambda x: x%2 == 0,numbers)))

numbers = [2, 3, 4, 5, 6]

print(list(map(lambda x: x*x,numbers)))

def get_sum(*args) :
  total = 0
  for num in args :
    total = total + num
  return total
print(get_sum(10,20,30))

def print_info(name,age,city) :
  print({'name':name,'age':age,'city':city})
print_info(name='철수', age=20, city='서울')

def print_info2(**kwargs) :
  print(kwargs)
print_info2(name='철수', age=20, city='서울')

def greet(name='손님') :
  print(f'안녕하세요! {name}님!')
greet('철수')

def factorial(n) :
  if n == 1:
    return 1
  return n*factorial(n-1)

print(factorial(5))

products = [
    {'name': '사과', 'price': 3000},
    {'name': '바나나', 'price': 2000},
    {'name': '포도', 'price': 5000},
    {'name': '수박', 'price': 10000}
]
print(sorted(products, key=lambda x: x['price']))

numbers = ['10', '20', '30', '40', '50']

num_list = list(map(lambda x: x+10,map(int,numbers)))
print(num_list)

scores = [65, 90, 75, 88, 100, 72, 80]

print(list(filter(lambda x: x>=80,scores)))

products = [
    {'name': '사과', 'price': 3000},
    {'name': '바나나', 'price': 2000},
    {'name': '포도', 'price': 5000},
    {'name': '수박', 'price': 10000}
]

print(list(filter(lambda x: x['price']>=5000,products)))

files = [
    'font',
    '1.png',
    '10.jpg',
    '11.gif',
    '2.jpg',
    '3.png',
    'table.xlsx',
    'spec.docx'
]

print(list(filter(lambda x: x.endswith(('.jpg', '.png', '.gif')),files )))

students = [
    {'name': '철수', 'score': 85},
    {'name': '영희', 'score': 95},
    {'name': '민수', 'score': 70},
    {'name': '지우', 'score': 90},
    {'name': '수진', 'score': 60}
]

print(sorted(filter(lambda x: x['score']>=80,students),key=lambda x: x['score'] , reverse=True))