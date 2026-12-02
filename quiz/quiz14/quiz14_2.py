#문제4)
products = [
    {'name': '노트북', 'price': 1200000, 'stock': 3},
    {'name': '마우스', 'price': 25000, 'stock': 0},
    {'name': '키보드', 'price': 89000, 'stock': 12},
    {'name': '모니터', 'price': 300000, 'stock': 5},
]
# - 재고가 있는 상품만 가격이 비싼 순서로 이름을 출력하세요.
# - 전체 재고 금액(가격 x 재고)의 합을 출력하세요.
print(sorted(filter(lambda x : x['stock']>0,products),key=lambda x: x['price'] , reverse=True))
total = 0
for item in products:
    total = total + item['price']*item['stock']
print(total)

total = sum(map(lambda x: x['price']*x['stock'],products))
print(f'{total:,}원')

