import random #랜덤함수 생성
import os
import time
import pandas as pd

filename = "ranking_note" #파일생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()
#파일에서 랭킹 불러오기
ranking = [] #랭킹 기억
f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()
for line in lines:
    line = line.strip()
    if line == "":
        continue
def game():
    print("게임 시작")
    time.sleep(1)
    print(3)
    time.sleep(1)
    print(2)
    time.sleep(1)
    print(1)
    while True:
        try:
            난이도_선택 = input("난이도 선택 (a/b/c): ").lower() #난이도 선택시점
            z= 난이도_설정(난이도_선택)
            if z is None:
                print("a, b, c 중에서 선택하세요")
                continue
            # 시작 시간 기록
            start_time = time.perf_counter()
            count = 0 #횟수 초기값
            while True:
                try:
                    n = int(input("숫자를 입력하세요: ")) #숫자대입
                    count += 1 #횟수 세기
                    if n > z:
                        print("더 낮게 설정해주세요")
                        hint = input("힌트 선택 (y/n): ").lower() #힌트 선택유무
                        if hint == "y":
                            try:
                                hint_choose = input("힌트 선택 (1.각자리수/2.짝수홀수): ") #힌트 1,2 선택
                                if hint_choose == "1":
                                    힌트1(z) #힌트1
                                elif hint_choose == "2":
                                    힌트2(z) #힌트2
                            except ValueError:
                                print("숫자를 입력해야 합니다.")
                                continue
                        elif hint == "n":
                            print("화이팅") #힌트 선택X 
                        else:
                            print("해당 영어를 입력해주세요")
                    elif n < z:
                        print("더 높게 설정해주세요")
                        hint = input("힌트 선택 (y/n): ").lower()
                        if hint == "y":
                            try:
                                hint_choose = input("힌트 선택 (1.각자리수/2.짝수홀수): ") #힌트 1,2 선택
                                if hint_choose == "1":
                                    힌트1(z) #힌트1
                                elif hint_choose == "2":
                                    힌트2(z) #힌트2
                            except ValueError:
                                print("숫자를 입력해야 합니다.")
                                continue
                        elif hint == "n":
                            print("화이팅") #힌트 선택X 
                        else:
                            print("해당 영어를 입력해주세요")
                    else:
                        # 종료 시간 기록
                        end_time = time.perf_counter()
                        play_time=end_time-start_time
                        name = input("이름을 입력하세요: ") #이름 입력
                        print(f"정답입니다! {z}였고, 시도 횟수는 {count}번, {play_time}입니다.")
                        ranking.append((f"{name},{count}횟수,{난이도_선택}난이도,{play_time:.2f}초 입니다")) #랭킹 리스트 저장
                        o = input("다시시작 (y or n): ").lower()
                        if o == "n":
                            return
                        else:
                            break
                except ValueError:
                    print("숫자를 입력해야 합니다.")
                    continue
        except UnboundLocalError:
            print("영어를 입력해야 합니다.")
            continue
def 난이도_설정(난이도_선택):
    try:
        if 난이도_선택 == "a":
            z = random.randint(1, 50) #1~50
            print("쉬움 난이도")
        elif 난이도_선택 == "b":
            z = random.randint(1, 100) #1~100
            print("보통 난이도")
        elif 난이도_선택 == "c":
            z = random.randint(1, 500) #1~500
            print("어려움 난이도")
        else:
            return None
    except UnboundLocalError:
        print("영어를 입력해야 합니다.")
    print(z)
    return(z)
def 힌트1(z):
    숫자_sum = z//100 + (z//10)%10 + z%10 #힌트1: 각자리수의 합 10보다 큰지 비교
    if 숫자_sum > 10:
        print("힌트: 각 자리 숫자의 합은 10보다 큽니다.")
    else:
        print("힌트: 각 자리 숫자의 합은 10 이하입니다.")
    return 숫자_sum
def 힌트2(z):
    if z % 2 == 0: #힌트2: 홀짝
        print("힌트: 정답은 짝수입니다.")
    else:
        print("힌트: 정답은 홀수입니다.")
def ranking_list():
    print("랭킹 보기")
    ranking.sort(reverse = False) #순위 정리
    if len(ranking) >= 5: #조건을 통한 값 프린트(5위까지)
        for i  in range(5):
            print(f"{i+1}위 {ranking[i]}")
    if len(ranking) < 5:
        for i  in range((len(ranking))):
            print(f"{i+1}위 {ranking[i]}")
def help():
    print("도움말")
    try:
        도움말_모드_num = int(input("도움말 모드? (1.게임설명/2.난이도설명/3.힌트설명): "))
        if 도움말_모드_num == 1:
            print("게임 설명")
            print("업앤다운 게임 설명")
        elif 도움말_모드_num == 2:
            난이도_num = int(input("난이도 모드? (1/2/3): "))
            난이도(난이도_num)
        elif 도움말_모드_num == 3:
            print("힌트설명")
            힌트설명_num = int(input("힌트설명? (1 or 2): "))
            힌트설명(힌트설명_num)
    except ValueError:
        print("숫자를 입력해야 합니다.")
def 난이도(난이도_num):
    print("난이도")
    try:
        if 난이도_num == 1:
            print("쉬운 난이도")
        elif 난이도_num == 2:
            print("중간 난이도")
        elif 난이도_num == 3:
            print("어려운 난이도")
    except ValueError:
        print("숫자를 입력해야 합니다.")
def 힌트설명(힌트설명_num):
    print("힌트설명")
    try:
        if 힌트설명_num == 1:
            print("각자리수의 합 10이하 판단")
        if 힌트설명_num == 2:
            print("짝수 홀수 판단")
    except ValueError:
        print("숫자를 입력해야 합니다.")
def 관리자():
    print("관리자모드")
    관리자_모드_num = int(input("관리자 모드? (1.랭킹초기화 or 2.임의 기능): "))
    try:
        if 관리자_모드_num == 1:
            ranking.clear() #랭킹초기화
            if os.path.exists(filename):
                    os.remove(filename)
                    print("파일 삭제 완료:", filename)
            else:
                print("삭제할 파일이 없음:", filename)
            print("랭킹초기화")
        elif 관리자_모드_num == 2:
            print("임의 기능")
    except ValueError:
        print("숫자를 입력해야 합니다.")
def end():
        print("종료하겠습니다.")
def ranking_save():
    f = open(filename, "w", encoding="utf-8")
    for r in ranking:
        f.write(r + "\n")
    f.close()
def main():
    try:
        while True:
            num = int(input("게임을 시작하시겠습니까? (1.게임시작/2.랭킹보기/3.도움말/4.관리자모드/5.게임종료): "))
            if num == 1:
                game()
                ranking_save()
            elif num == 2:
                ranking_list()
            elif num == 3:
                help()
            elif num == 4:
                관리자()
            elif num == 5:
                end()
                break
    except ValueError:
        print("숫자를 입력해야 합니다.")
        return main()
main()