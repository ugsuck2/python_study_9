menus = {'아메리카노':3500,'카페라떼':4100,'바닐라라떼':4300}
menu_names = list(menus)
cart = {}


while True:
    print("=============메뉴=============")
    for menu_number,(menu,price) in enumerate(menus.items(),start=1):
        print(f'{menu_number:-3}.   {menu.ljust(6,'\u3000')}  {price:>5,}원')
    print("==============================")
    while True:
        order_menu = input('메뉴 번호를 입력하세요. :')  
        if order_menu.isdigit() and 1 <= int(order_menu) <= len(menus):
            break
        print('메뉴 번호를 다시 입력하세요. ')
    name = menu_names[int(order_menu)-1]

    while True:
        quantity = input('수량을 입력하세요. :')
        if quantity.isdigit() and int(quantity) >0 :
            quantity = int(quantity)
            break
        print('수량은 1이상의 숫자로 입력해주세요.')
    cart[name] = cart.get(name,0) +quantity

    while True:
        plus_order = input('추가 주문 하시겠습니까? (y/n):')
        if plus_order in ('y','n'):
            break
        print('y 또는 n으로 입력하세요.')
    if plus_order == 'n':
        break
print('==============================')
total = 0
for menu,qty in cart.items():
    
    print(f'{menu}  {qty} 잔 : {qty*menus[menu]:,}원')
    total = total + qty*menus[menu]
print('==============================')
print(f'총액 : {total:,}원')
