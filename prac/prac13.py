mon = ['김철수', '이영희', '박민수', '최지우']
tue = ['김철수', '박민수', '정민호', '강수진']

mon = set(mon)
tue = set(tue)

mon = list(mon-tue)


print('월요일에만 출석 :',mon)
mon = ['김철수', '이영희', '박민수', '최지우']
mon = set(mon)
tue = list(tue-mon)
print('화요일에만 출석 :',tue)
