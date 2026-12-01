
# 함수

# 함수정의 def 함수명():
def hello():
    print('Hello Python')

# 함수호출
hello()   

#bye() 파이썬은 함수의 호이스팅이 안된다.
def bye() :
    print('Bye~ Python')
bye()

#빈함수
def empty() :
    pass

def add(a,b) :  # 매개변수(parameter) 있는 함수
    print(a+b)

add(10,20)   # 인수(argument)
add(1.5,2.5)
add('Hello','Python')
#add(50,'원')   숫자와 문자열은 더할 수 없다. TypeError

#docstring 함수 설명 (함수첫줄 문자열)
def mutiply(a,b) :
    '''a,b 두 수를 곱해서 출력하는 함수'''
    print(a*b)

mutiply(3,5)
print(mutiply.__doc__)  # 함수설명 출력
help(mutiply)  # 함수설명 출력



#return 존재하는 함수
def add(a,b) :
    return a+b
result = add(10,20)
print(result)
print(add(1.5,2.5)+50)

r2 = add(5,6)
print(r2) # None return이 없는 함수는 None을 반환한다.

# 함수 내부에서 return 은 바로 반환하고 함수를 종료.
def check(n):
    if n<0:
        return '음수'
    print(n)
    return '0 또는 양수'
    print(n,'return 이후 실행되지 않는다.')
print(check(-5),check(0),check(5))    

# 값 여러개 반환
def add_sub(a,b):
    return a+b, a-b

print(add_sub(10,5))  # 튜플로 반환
add, sub = add_sub(10,5)  # 튜플을 언패킹
print(add,sub)

# 함수 호출
# 해당 함수 실행으로 이동 -> 함수 실행이 모두 끝 
# -> 함수를 호출했던 위치로 돌아와서 이어서 실행

def mul(a,b):
    c = a*b
    return c

def add_mul(a,b):
    c = a+b
    d = mul(a,b)
    return c,d

print(add_mul(10,20))  # 튜플로 반환

# BMI 지수 계산 함수
def bmi(height, weight):
    return round(weight / (height/100)**2, 2)

print(bmi(179, 74))  