import random
memory = []
def 로또():
    while True:
        lotto = []
        while len(lotto) < 6:
            a = random.randint(1, 45)
            if a not in lotto:
                lotto.append(a)
        lotto.sort()
        memory.append(lotto)
        for i in range(len(lotto)):
            print(lotto[i], end=" ")
        print()
        break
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