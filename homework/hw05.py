
# 문제5) 출석부 비교 [리스트, in / not in]
mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
tue = ['이영희', '최지우', '한별', '김철수', '오세훈']

# - 이틀 모두 출석한 학생
two_day = []
for name_mon in mon :
  for name_tue in tue :
    if name_mon == name_tue :
      two_day.append(name_tue)
print('이틀 모두 :',two_day)      

# - 월요일에만 출석한 학생
mon_only = []

for name in mon:
    if name not in tue:
        mon_only.append(name)

print('월요일에만 출석 :', mon_only)

# - 화요일에만 출석한 학생
tue_only = []

for name in tue:
    if name not in mon:
        tue_only.append(name)

print('화요일에만 출석 :', tue_only)

# - 한 번이라도 출석한 학생 수

all_students = []

for name in mon + tue:
    if name not in all_students:
        all_students.append(name)

print('출석한 학생 수 :',len(all_students))
