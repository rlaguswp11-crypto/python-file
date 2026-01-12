#사용자가 입력을 하면 입력한 값과 랜덤으로 나온 값과 비교해서
#승/패를 만듭니다.
#1. 게임 시작
# 1.3판 2선승제
# 2. 단일 게임
#심화 3. 묵찌빠
#2. 게임 종료
import random
while True:
    num = int(input("게임을 시작하시겠습니까? (1/2): "))
    me=[]
    com=[]
    while True:
        if num == 1:
            print("게임 시작")
            me_count = me.count("win")
            com_count = com.count("win")
            while me_count < 2 and com_count < 2:
                c = ["가위", "바위", "보"]
                a = random.choice(c)
                print(a)
                x = int(input("무엇을 선택하겠습니까? (1.가위/2.바위/3.보): "))
                if x == 1:
                    if a == "가위":
                        print("draw")
                    elif a == "바위":
                        print("lose")
                        com.append("win")
                    elif a == "보":
                        print("win")
                        me.append("win")
                elif x == 2:
                    if a == "가위":
                        print("win")
                        com.append("win")
                    elif a == "바위":
                        print("draw")
                    elif a == "보":
                        print("lose")
                        me.append("win")
                elif x == 3:
                    if a == "가위":
                        print("lose")
                        com.append("win")
                    elif a == "바위":
                        print("win")
                        me.append("win")
                    elif a == "보":
                        print("draw")
                else:
                    print("오류")
                    break
                break
            if me_count == 2:
               print("전체게임 승리")
               break
            elif com_count == 2:
               print("전체게임 패배")
               break
        elif num == 2:
            print("종료하겠습니다.")
            break

        else:
            print("오류")
            break
    if num == 2:
        break