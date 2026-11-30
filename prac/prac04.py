text = 'apple banana apple orange banana apple'

words = text.split()
count = {}
for word in words :
  if word not in count :
    count[word] = 1 
  else :
    count[word] += 1
print(count)    

# count[word] = count.get(word,0)+1