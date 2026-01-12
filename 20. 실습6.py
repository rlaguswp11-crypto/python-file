# while문을 사용해서
#1 을 누르면 "게임 시작"
#2 를 누르면 "게임 종료"-> while 종료됨

while True:
    x= int(input("숫자를 넣어주세요:"))
    if x == 1:
        print("start")
    elif x == 2:
        print("end")
        break
    else:
        print("잘못된 입력값")