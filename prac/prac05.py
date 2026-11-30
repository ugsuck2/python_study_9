with open('score.txt','r',encoding='utf-8') as file1 :
  high = []
  for line in file1 :         #한줄씩 읽어오기
    data = line.strip('\n').split(',')
    if int(data[1]) >= 80:
      high.append(data[0])
    
print(high)
  
