import random
lotto = []
memory = []
def 로또():
    lotto.clear()
    while len(lotto) < 6:
        선택 = input("수동으로 (Y or N): ")
        수동_자동(선택)
    lotto.sort()
    memory.append(lotto)
    for i in range(len(lotto)):
        print(lotto[i], end=" ")
    print()
def 수동_자동(선택):
    if 선택 == "Y":
        a = int(input("숫자를 입력하세요: "))
        if a not in lotto:
            lotto.append(a)
    elif 선택 == "N":
        while len(lotto) < 6:
            b = random.randint(1, 45)
            if b not in lotto:
                lotto.append(b)
    else:
        print("오류")
def memory_list():
    for i in range(len(memory)):
        print(f"{i+1}회:", end=" ")
        for j in range(len(memory[i])):
            print(memory[i][j], end=" ")
        print()         
def end():
    print("종료하겠습니다.")
def main():
    while True:
        num = int(input("추첨하겠습니까? (1.시작/2.기록/3.종료): "))
        if num == 1:
            로또()
        elif num == 2:
            memory_list()
        elif num == 3:
            end()
            break
        else:
            print("오류")
main()