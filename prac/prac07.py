sentence = 'Python programming is very interesting'
sentence = sentence.split()
longest = ''
for char in sentence :
  if len(char) > len(longest) :
    longest = char
print('가장 긴 단어',longest)
print('단어 길이',len(longest))