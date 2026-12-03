


# 모듈 가져오기
import square

print(square.base)
print(square.square(5))

#import person  이건 단지 파일에 접근하는것
from person import Person
p1 = Person('이름',60)
print(vars(p1))
print(p1.name)
p1.greeting()

import hello  # 모듈로 import 해서 활용

# 실행 main.py 실행
print(hello.add(20,30))
print(__name__) # __main__

# __main__ 실행된 주체 : main.py

import calcpkg

print(calcpkg.operation.add(30,44))
print(calcpkg.geometry.t_area(13,36))


import calcpkg.operation
print(calcpkg.operation.add(1,9))


from calcpkg.operation import add
print(add(34,55))

from calcpkg.geometry import t_area
print(t_area(5,36))
