

# 매개변수
def print_numbers(a,b,c) :
    print(a)
    print(b)
    print(c)

print_numbers(10,20,30)

# a,b,c = 10,20,30
list1 = [10,20,30]
print_numbers(list1[0],list1[1],list1[2])
print(*list1)  # 리스트 언패킹 : 리스트 포장을 푼다 *
print_numbers(*list1)  

def print_all(*args) :  # 가변인수 : 인수갯수를 모를때
    print(args, type(args))  # 튜플로 반환
    for i in args :
        print(i, end=' ')
    print()    
print_all(10)
print_all(10,20,30)       
print_all(10,20,30,40,50)    
print_all(*list1)  

# 매개변수로 넘어온 모든 숫자의 총합
def total(*nums) :
    total = 0
    for i in nums :
        total = total + i
    return total

print(total(10,20,30))

# 키워드 인수
def person_info(name, age, address) :
    print('이름 :', name)
    print('나이 :', age)
    print('주소 :', address)

person_info(name='유광석', age=30, address='천안')  
person_info('김태준',30,'잠실')  
person_info(address='서울', name='우가영', age=30)  #지정한 이름의 매개변수로 전달

# 딕셔너리 언패킹 ** 포장 풀기
x = {'name':'유광석', 'age':30, 'address':'천안'}
#print(**x)  사용불가
person_info(**x)  # 딕셔너리 언패킹 : ** 포장

def person_info2(**kwargs) :  # 가변인수로 전달받아 딕셔너리 형태로 활용
    for k,v in kwargs.items() :
        print(k,':',v)
person_info2(name='유광석', age=30, address='천안')
person_info2(**x)
person_info2(age=30)


# 매개변수 기본값 지정
def greet(name, msg='안녕하세요') :  # msg 기본값 지정
    print(name, msg)

greet('유광석','반갑습니다')
greet('유광석')  # msg의 기본값 사용

# 기본값 매개변수를 뒤로

#def greet2(msg='안녕하세요', name) :  # 기본값 매개변수는 뒤로
    #print(name, msg)
#greet2('이지영') # 오류 발생


#       가변인수    키워드지정인수 sep,end 기본값이 설정된 상태
print(1,2,3,4,5, sep='|', end='\t')  
print()

# 할인 가격 계산
def discount(price, rate=0.1, coupon=0) :  # rate 기본값 0.1
    return price - int(price * rate) - coupon
print(discount(10000, 0.2, 500))  # 할인율 20%, 쿠폰 500원
print(discount(10000, 0.2))  # 할인율 20%, 쿠폰 0원
print(discount(10000))  # 할인율 10%, 쿠폰 0원
print(discount(10000, coupon=500))  # 할인율 10%, 쿠폰 500원
