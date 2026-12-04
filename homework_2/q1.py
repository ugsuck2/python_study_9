menus = {'아메리카노':3500,'카페라떼':4100,'바닐라라떼':4300}


while True:
    print("==========메뉴==========")
    for menu,price in menus.items():
        menu_number = 1
        print(f'{menu_number}. {menu}    {price:,}원')
        menu_number += 1
    print("========================")

    cart = []
    order_menu = input('메뉴 번호를 입력하세요. :')
    
    quantity = input('수량을 입력하세요. :')
    plus_order = input('추가 주문 하시겠습니까? (y/n):')
    total = 0
    if plus_order == 'y':
        continue
    elif plus_order == 'n':

