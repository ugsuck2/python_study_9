# 문제 1
input_text = input('영어 문장을 입력하시오. :')
input_text = input_text.replace(' ','').lower()
remove_point = '. , ! ?'
alphabet = {}

for char in remove_point :
    input_text = input_text.replace(char,'')


for alpha in input_text :
    if alpha in alphabet :
        alphabet[alpha] += 1
    else :
        alphabet[alpha] = 1

sorted_alpha = sorted(alphabet.items(), key=lambda x: x[1], reverse=True)

for alpha, count in sorted_alpha[:3]:
    print(f'{alpha} : {count}개')

# 문제 2
maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
avg = sum(maria.values())/len(maria)
print('평균 :', avg)

a_class = {}
for subject, score in maria.items():
    if score >= 90:
        a_class[subject] = score
print(a_class)

maria_90 = {k:v for k,v in maria.items() if v >= 90}

# 문제 3
a_inter = set(input('a의 관심사 :').split(','))
b_inter = set(input('b의 관심사 :').split(','))
print('공통 관심사',sorted(a_inter&b_inter))
print('전체 관심사',sorted(a_inter|b_inter))

# 문제 4
words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
while True :
    input_text_eng = input('영어 단어를 입력하시오. :')

    if input_text_eng == 'q' :
            break   
    
    
    if input_text_eng in words :
        print(f'{input_text_eng} 뜻 : {words[input_text_eng]}')
    else :
        input_mean = input('뜻을 입력해주세요. :')
        words[input_text_eng] = input_mean 

print(words)
