import lotto

win = sorted(lotto.make_numbers.make_numbers(6))
print('당첨번호:',win)
my_number1 = [1,2,3,4,5,6]
my_number2 = [2,3,5,6,45,26]
my_number3 = [10,20,3,40,5,6]
my_number4 = [1,22,33,44,5,6]
my_number5 = [14,21,3,4,35,26]

my_numbers = [my_number1,my_number2,my_number3,my_number4,my_number5]

for i, nums in enumerate(my_numbers, start=1):
    count, rank = lotto.check.check(nums, win)
    print(f'{i}번 {nums} → 일치 {count}개, {rank}')