# 문제 1
num = int(input('정수를 입력하시오 :'))
def is_even(num) :
    if num % 2 == 0 :
        return True
    else :
        return False

print(is_even(num))

# 문제 2
input_num = [int(x) for x in input('정수들을 입력하시오 :').split()]
def is_max_or_min_and_avg(input_num) :
    max_value = 0
    min_value = float('inf')
    total = 0
    for i in input_num :
        if max_value < i :
            max_value = i
        if min_value > i :
            min_value = i
        total += i

    avg_value = total / len(input_num)
    return max_value, min_value, avg_value
print(is_max_or_min_and_avg(input_num))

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
for h in range(0, 24) :
    print(f'{h}시 : {is_meal_time(h)}')

# 문제 4
def average(*args,digits=1) :
    total = 0
    for i in args :
        total += i
    return round(total / len(args), digits)
print(average(90, 85, 77, digits=2))