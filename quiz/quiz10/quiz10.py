# 문제 1
route = 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe'

words = route.split('\\')
print(words[-1])

# 문제 2

sentence = input('영문장을 입력하시오. :')
se_words = sentence.lower().split()
print('글자 수 :',len(sentence.replace(' ', '')))
print('단어 수',len(se_words))
print('the 의 개수 :', se_words.count('the'))


# 문제 3
phone = input('전화번호를 입력하시오 : ')
phone = phone[:4] + '****'  + phone[8:]
print(phone)

# 문제 4
sales = input('상품명과 가격을 입력하세요. : ')
sales_list = sales.split(',')
total = 0
for item in sales_list :
    name, price = item.split(':')
    print(f'{name:<10}  {price:>8,}원')
    total = total + int(price)
print('-'*50)
print(f'합계   {total:>8}원')    