import random
c = ["가위", "바위", "보"]
a = random.choice(c)
while True:
    num = int(input("게임을 시작하시겠습니까? (1/2): "))
    while True:
        if num == 1:
            print("게임 시작")
            print(a)
            x = int(input("무엇을 선택하겠습니까? (1.가위/2.바위/3.보): "))
            if (x == 1 and a == "가위") or \
                (x == 2 and a == "바위") or \
                (x == 3 and a == "보"):
                print("비겼습니다. 다시!")
                continue
            elif (x == 1 and a == "보") or \
                (x == 2 and a == "가위") or \
                (x == 3 and a == "바위"):
                attacker = "user"
                print("당신이 공격권을 가졌습니다!")
            else:
                attacker = "com"
                print("컴퓨터가 공격권을 가졌습니다!")
            while True:
                user = input("1.묵/2.찌/3.빠 입력: ")
                if user not in ["1", "2", "3"]:
                    print("잘못된 입력!")
                    continue
                
        elif num == 2:
                print("종료하겠습니다.")
        else:
            print("오류")
            break
    if num == 2:
        break
