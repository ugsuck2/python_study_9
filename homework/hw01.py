
# 문제 1 비밀번호 검사기 [문자열 메서드, 조건문, while]

while True :
  input_password = input('비밀번호를 입력하세요 :')
  if len(input_password.strip()) < 8 :
    print('8자 이상이어야 합니다.')
    continue
  elif any(char.isspace() for char in input_password):
    print('공백을 포함할 수 없습니다.')
    continue
  elif any(char.isdigit() for char in input_password) == False :
    print('숫자를 1개 이상 포함해야 합니다')
    continue
  elif any(char.isalpha() for char in input_password) == False :
    print('영문자 1개 이상 포함해야 합니다')
    continue
  print('사용 가능한 비밀번호 입니다.')
  break

