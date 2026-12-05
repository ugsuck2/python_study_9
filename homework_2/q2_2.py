import random
max_people = int(input('최대 정원을 입력하세요. :'))
max_kg = int(input('최대 중량을 입력하세요. :'))

stop_count = int(input('멈춤 횟수를 입력하시오. :'))
in_people = random.randint(1,15)
people_kg = []
stop_floors = []
total = 0
for _ in range(in_people):
  stop_floor = random.randint(2,100)
  person_kg = random.randint(40,150)
  total = total + person_kg
  if total<=max_kg:
    stop_floors.append(stop_floor)
    people_kg.append(person_kg)
  else :
    break
if len(stop_floors)>max_people:
  stop_floors = stop_floors[:max_people]
  people_kg = people_kg[:max_people]
stop_floors = sorted(stop_floors)
print(stop_floors)
print(people_kg)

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
      remain_floors = []
      for f in stop_floors:
        if f > floor:
          remain_floors.append(f)
      print(f'점검중 (도착못한 층 : {remain_floors})')
      break
  else :
    print(f'{floor}층')
  if floor == 100:
      for f in range(99,0,-1):
        print(f'{f}층')
      break  


