scores = [85, 92, 78, 95, 60, 88]

total = 0

for sc in scores :
  total = total + sc

print('총점 :',total)
print('평균 :',total/len(scores))

high_scores = []

for sc in scores :
  if sc >= total/len(scores) :
    high_scores.append(sc)

print('평균보다 높은 점수',high_scores)
