# 문제 1
num = int(input('정수를 입력하시오 :'))
def is_even(num) :
    if num % 2 == 0 :
        return True
    else :
        return False

print(is_even(num))

# 문제 2
def is_max_or_min_and_avg(**args) :
    max_value = 0
    min_value = float('inf')
    total = 0
    for i in args :
        if max_value < args[i] :
            max_value = args[i]
        if min_value > args[i] :
            min_value = args[i]
        total += args[i]

    avg_value = total / len(args)
    return max_value, min_value, avg_value
print(is_max_or_min_and_avg(a=10, b=20, c=30, d=40, e=50, f=60, g=70, h=80, i=90, j=100))

# 문제 3
def is_meal_time(hour) :
    if hour >= 6 and hour <= 10 :
        return '아침식사 시간입니다.'
    elif hour >= 11 and hour <= 14 :
        return '점심식사 시간입니다.'
    elif hour >= 17 and hour <= 20 :
        return '저녁식사 시간입니다.'
    elif hour >= 21 and hour <= 23 :
        return '야식 시간입니다.'
    else :
        return '금식.'
print(is_meal_time(9))

# 문제 4
def average(*args,digit=1) :
    total = 0
    for i in args :
        total += i
    return round(total / len(args), digit)
print(average(90, 85, 77, digit=2))