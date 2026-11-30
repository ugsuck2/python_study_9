num = map(int,(input('정수를 입력하시오. :').split()))

even = []

for i in num :
  if i%2 == 0:
    even.append(i)
print(even)