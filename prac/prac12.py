prices = {
    '사과': 3000,
    '바나나': 2000,
    '포도': 5000,
    '수박': 10000,
    '딸기': 7000
}

five = {item:price for item,price in prices.items() if price>=5000}
print(five)