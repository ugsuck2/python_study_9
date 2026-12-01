
# 문제4
# 문제4) 파일에서 회문만 골라내기
# words.txt 파일에 단어를 한 줄에 하나씩 저장한 뒤
# 파일을 읽어서 회문인 단어만 출력하세요.

# words.txt 파일은 아래 코드를 실행하여 생성하세요.
# with open('words.txt', 'w', encoding='utf-8') as f:
#     f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')
with open('words.txt', 'w', encoding='utf-8') as f:
    f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')

with open('words.txt', 'r', encoding='utf-8') as f:
    for line in f:
        word = line.strip()
        if word == word[::-1]:
            print(word)