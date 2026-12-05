stop_count = int(input('멈춤 횟수를 입력하시오. :'))


in_people = int(input('탑승인원을 입력하시오. : '))
stop_floors = []
for floor in range(in_people):
  stop_floor = int(input('내릴 층을 입력하시오. : '))
  stop_floors.append(stop_floor)
stop_floors = sorted(stop_floors)
print(stop_floors)

max_stop = stop_count

for floor in range(1,101):
  if floor in stop_floors:
    if stop_count>1:
      print(f'{floor}층')
      print(' >>> 도착 (승객하차)')
      stop_count -= 1
      
    elif stop_count == 1:
      
      print(f'{floor}층')
      print(' >>> 도착 (승객하차)')
      print(f'점검중 (도착못한 층 : {stop_floors[max_stop:]})')
      break
  else :
    print(f'{floor}층')
  if floor == 100:
      for f in range(99,0,-1):
        print(f'{f}층')
      break  
    

