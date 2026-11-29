# 문제2) 단어 빈도 세기 [문자열 메서드, 딕셔너리, for]

s = 'Python is fun. Python is easy! Learning python is FUN?'

remove_point = '. , ! ?'

for char in remove_point :
  s = s.replace(char,'')
s = s.lower()

print('python',s.count('python'))
print('is',s.count('is'))
print('fun',s.count('fun'))
print('easy',s.count('easy'))
print('learning',s.count('learning'))
print('가장 많이 나온 단어 : python')


print('-'*50)

s = 'Python is fun. Python is easy! Learning python is FUN?'

remove_point = '.,!?'

for char in remove_point:
    s = s.replace(char, '')

s = s.lower()

words = s.split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

for word, count in word_count.items():
    print(word, count)

max_word = max(word_count, key=word_count.get)

print('가장 많이 나온 단어 :', max_word)