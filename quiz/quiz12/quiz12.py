#문제1) 회문 판별
#단어를 입력 받아서 회문(거꾸로 읽어도 같은 단어)인지 True / False 로 출력하세요.

input_text = input('영단어를 입력하시오 :')
if input_text == input_text[::-1] :
    print("True")
else :
    print('False')    
    
print('-'*50)        

word = input('영단어를 입력하시오 :')

result = True

for i in range(len(word)):
    if word[i] != word[-(i+1)]:
        result = False
        break
print(result)    

print('-'*50)

#옵션2
sentence = input('문장을 입력하세요 :')
result = True
sentence = sentence.lower().replace(' ','')
for i in range(len(sentence)):
    if sentence[i] != sentence[-(i+1)]:
        result = False
        break
print(result)   
