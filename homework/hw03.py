
# 문제3) 소수 찾기 [중첩 반복, break, for-else]
Num = int(input('숫자를 입력하세요 : '))
N_list = [i+1 for i in range(Num)]
prime_list = []

for prime in N_list :
  # count = len([i for i in range(1, 13) if 12 % i == 0])
  if len([i for i in range(1,prime+1) if prime%i == 0])==2 :
    prime_list.append(prime)
  else :
    continue  
print(prime_list)


print('-'* 50)

# break, for-else 사용버전

Num = int(input('숫자를 입력하세요 : '))
N_list = [i+1 for i in range(Num)]
prime_list = []
for prime in N_list:
    count = 0

    for i in range(1, prime + 1):
        if prime % i == 0:
            count += 1

            if count > 2:
                break

    if count == 2:
        prime_list.append(prime)

print(prime_list)        