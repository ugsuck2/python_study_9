text = 'Python123 is456 fun789'
text = text.strip().replace(' ','')
result = ''
for alpha in text:
  if alpha.isdigit() == True :
    text = text.replace(alpha,'')

print(text)    