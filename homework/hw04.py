
#문제4) 좌석 예약 [2차원 리스트, while, 조건문]
seat = []
info = 0
for w in range(3) :
  row = []
  for h in range(5) :
    
    info += 1
    row.append('O')
  seat.append(row)


seats = 15

while True :
  for row in seat:
    for value in row:
        print(value, end=' ')
    print()

  input_message = input('예약할 좌석을 선택하세요. (종료 : q )')

  if input_message.lower() == 'q':
    print('즐거운 영화 감상 되세요!')
    
    break

  w,h = map(int,input_message.split())

  if w >3 or h >5 :
      print('없는 좌석 입니다.')  
  elif seat[w-1][h-1] == 'O':
    seat[w-1][h-1] = 'X'
    print(f'{w}행 {h}열 예약 완료 입니다!')
    seats -= 1
    print(f'남은 좌석 : {seats}')

  
  else:
    print('이미 예약된 좌석입니다.')

  print(seat)