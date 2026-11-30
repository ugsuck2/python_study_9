products = [
    {'name': '사과', 'price': 3000, 'stock': 5},
    {'name': '바나나', 'price': 2000, 'stock': 0},
    {'name': '포도', 'price': 5000, 'stock': 3},
    {'name': '수박', 'price': 10000, 'stock': 0}
]
up = []
for item in products :
  if item['stock'] > 0 :
    up.append(item['name'])
print(up)    