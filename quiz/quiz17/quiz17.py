# 문제1
def calc(a,b,op):
    if op == '+':
        return a+b
    elif op == '-':
        return a-b
    elif op == '*':
        return a*b
    elif op == '/':
        return a/b
    else :
        raise ValueError('지원하지 않는 연산자')

while True:
    line = input('숫자 두개와 연산자를 입력하시오. (종료 : q)')
    if line == 'q':
        break
    try :
        x,y,oper = line.split()
        print(calc(int(x),int(y),oper))

    except ZeroDivisionError:
        print('0으로는 나눌수 없다.')
    except ValueError as e:
        print('정확히 입력하라.',e)