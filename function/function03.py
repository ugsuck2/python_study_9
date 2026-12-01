# 재귀함수

# 함수안에서 자기 자신(함수)을 다시 호출하는 구조

# 재귀함수의 종료 조건(return)을 반드시 명시해야 한다.

def hello(count) :
    if count == 0 :
        return
    print('Hello, Python!',count)
    hello(count - 1)
hello(5)

def countdown(n) :
    if n == 0 :
        print('발사!')
        return
    print(n)
    countdown(n - 1)
countdown(5)


#팩토리얼 5!
def factorial(n) :
    if n == 1 :
        return 1
    return n * factorial(n - 1)
print(factorial(5))

# 리스트의 합계 재귀함수
def sum_list(nums) :
    if not nums :
        return 0
    return nums[0] + sum_list(nums[1:])

# 피보나치 수열 : 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
def fibonacci(n) :
    if n == 0 :
        return 0
    elif n == 1 :
        return 1
    else :
        return fibonacci(n - 1) + fibonacci(n - 2)
print([fibonacci(i) for i in range(10)])

# 회문 판단
def is_palindrome(word) :
    if len(word) <= 1 :
        return True
    elif word[0] != word[-1] :
        return False
    else :
        return is_palindrome(word[1:-1])
print(is_palindrome('level'))