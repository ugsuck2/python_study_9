# 문제2) 2-gram
# 문자열 'Hello' 를 2글자씩 묶어 출력하세요.
# He
# el
# ll
# lo
hello = 'Hello'
for char in range(len(hello)) :
    if char == 4:
            break
    
    print(hello[char],hello[char+1],sep='')
    
# 문제3) 단어 N-gram
# 문장과 숫자 n 을 입력 받아서 단어 단위 n-gram 을 출력하세요.
# 입력 예) this is python script / 3
# 출력 예)
# this is python
# is python script

N_gram = input('문장과 숫자를 입력하시오 :').split('/')
words = N_gram[0].split()
for word in words[0:int(N_gram[1])] :
    print(word,end=' ')
print()    
for word in words[-int(N_gram[1]):] :
    print(word, end=' ')

