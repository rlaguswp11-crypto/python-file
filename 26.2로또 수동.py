import random
memory = []
while True:
    num = int(input("숫자를 고르시오 (1/2/3): "))
    while True:
        if num == 1:
            lotto = []
            while len(lotto) < 6:
                a = int(input("숫자를 입력하세요: "))
                if a not in lotto:
                    lotto.append(a)
            lotto.sort()
            memory.append(lotto)
            for i in range(len(lotto)):
                print(lotto[i], end=" ")
            print()
            break
        elif num == 2:
            for i in range(len(memory)):
                print(f"{i+1}회:", end=" ")
                for j in range(len(memory[i])):
                    print(memory[i][j], end=" ")
                print()
            break

        elif num == 3:
            print("종료하겠습니다.")
            break
    if num==3:
        break