#내장/외장 라이브러리
import random #내장 라이브러리
a = random.randint(1, 100) #1부터 100까지 정수값 변환
#업앤다운
count=1
num = int(input("게임을 시작하시겠습니까? '(1 or 2)'"))
print(a)
while True:
    x = a
    n = int(input("숫자를 입력하세요:"))
    if num == 1:
        print("게임시작")
        if n>x:
            print(f"{n} 더 낮게 설정해주세요")
        elif n<x:
            print(f"{n} 더 높게 설정해주세요")
        else:
            print(f"{n} 정답입니다")
            break
    elif num == 2:
        print("종료하겠습니다.")
        break
    count+=1
print(f"정답입니다!{n}이였고, 시도횟수는 {count}번이였습니다.")