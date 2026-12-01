# lambda01.py

def plus_ten(x) :
    return x + 10

print(plus_ten(50))

# 람다 : 함수를 간단하게 선언

plus_ten2 = lambda x : x + 10
print(plus_ten2(90))

print((lambda x : x + 10)(5))

add = lambda x, y : x + y    # => a+b    return a+b
print(add(10, 20))

#lambda 함수는 하나의 식으로 간단하게 표현
# 변수선언X
#temp = lambda x: y=10; x+y 변수선언 불가

# 다른 함수의 세부 기능을 정의해서 전달할때 주로 사용
nums = [1, 2, 3, 4, 5]
print(list(map(lambda x: x + 10, nums)))  # map(함수, 리스트) => 리스트의 각 요소에 함수를 적용
print(list(map(lambda a: a **2, nums)))

strs = ['abc', 'def', 'ghi','hhhhhh']
print(list(map(len, strs)))  # map(len, strs) => 리스트의 각 요소에 len 함수를 적용

# 조건부 표현식         //else 를 무조건 넣어야됌 // lambda 함수 수행결과를 반환
print(list(map(lambda x: str(x) if x < 3 else x, nums)))

# 리스트 2개 사용
a = [1, 2, 3]
b = [20, 30, 40]

# def 함수(x, y) :

print(list(map(lambda x, y: x + y, a, b))) 
# map(함수, 리스트1, 리스트2) => 리스트의 각 요소에 함수를 적용

# filter(함수, 리스트) => 리스트의 각 요소에 함수를 적용하여 True인 요소만 반환
nums = [1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda n: n%2 !=0, nums)))  # filter(함수, 리스트) => 리스트의 각 요소에 함수를 적용하여 True인 요소만 반환

# 리스트 표현식 (컴프리헨션)
print([x for x in nums if x%2 == 0])  

# sorted 정렬시 정렬 기준 key= 람다함수
words = ['apple', 'banana', 'cherry', 'date']
print(sorted(words))
print(sorted(words, reverse=True))  
# sorted(리스트, reverse=True) => 리스트를 내림차순으로 정렬
print(sorted(words, key=lambda x: x[-1]))  
# sorted(리스트, key=람다함수) => 리스트를 람다함수의 결과를 기준으로 정렬
print(sorted(words, key=lambda x: len(x)))  
print(sorted(words, key=lambda x: len(x), reverse=True))  
# sorted(리스트, key=람다함수) => 리스트를 람다함수의 결과를 기준으로 정렬

print( max(words), min(words) )

print( max(words, key=len), min(words, key=lambda x: len(x)) )

students = [('Alice', 85), ('Bob', 92), ('Charlie', 78), ('David', 90)]

print(sorted(students))  
# sorted(리스트) => 리스트를 기본 정렬 기준으로 정렬
print(sorted(students, key=lambda x: x[1]))  
# 점수 기준 정렬
print(sorted(students, key=lambda x: x[1], reverse=True)) 

products = [
    {'name':'노트북','price':120000},
    {'name':'키보드','price':350000},
    {'name':'마우스','price':89000}
    ]
#print(sorted(products))
print(sorted(products, key=lambda p : p['price']))
print( min(products, key=lambda p : p['price']))


product = min(products, key=lambda p : p['price'])
print(product)
print(product['name'])
print(product['price'])

