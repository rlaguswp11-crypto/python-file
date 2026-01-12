#내장/외장 라이브러리
import random#내장 라이브러리
#업앤다운
ranking = []
while True:
    num = int(input("게임을 시작하시겠습니까? (1.게임시작/2.랭킹보기/3.도움말/4.관리자모드/5.게임종료): "))
    while True:
        if num == 1:
            print("게임 시작")
            y = input("난이도 선택 (a/b/c): ")

            if y == "a":
                z = random.randint(1, 50)
                print("쉬움 난이도")
            elif y == "b":
                z = random.randint(1, 100)
                print("보통 난이도")
            elif y == "c":
                z = random.randint(1, 500)
                print("어려움 난이도")
            else:
                print("난이도 오류")
                break

            print(z)
            count = 0
            while True:
                n = int(input("숫자를 입력하세요: "))
                count += 1

                if n > z:
                    print("더 낮게 설정해주세요")
                    hint = input("힌트 선택 (Y/N): ")
                    if hint == "Y":
                        hint_choose = input("힌트 선택 (1.각자리수/2.짝수홀수): ")
                        if hint_choose == "1":
                            숫자_sum = z//100 + (z//10)%10 + z%10
                            if 숫자_sum > 10:
                                print("힌트: 각 자리 숫자의 합은 10보다 큽니다.")
                            else:
                                print("힌트: 각 자리 숫자의 합은 10 이하입니다.")
                        elif hint_choose == 2:
                            if z % 2 == 0:
                                print("힌트: 정답은 짝수입니다.")
                            else:
                                print("힌트: 정답은 홀수입니다.")
                        else:
                            print("힌트 선택 오류")
                    else:
                        print("화이팅")
                elif n < z:
                    print("더 높게 설정해주세요")
                    hint = input("힌트 선택 (Y/N): ")
                    if hint == "Y":
                        hint_choose = input("힌트 선택 (1.각자리수/2.짝수홀수): ")
                        if hint_choose == "1":
                            숫자_sum = z//100 + (z//10)%10 + z%10
                            if 숫자_sum > 10:
                                print("힌트: 각 자리 숫자의 합은 10보다 큽니다.")
                            else:
                                print("힌트: 각 자리 숫자의 합은 10 이하입니다.")
                        elif hint_choose == 2:
                            if z % 2 == 0:
                                print("힌트: 정답은 짝수입니다.")
                            else:
                                print("힌트: 정답은 홀수입니다.")
                        else:
                            print("힌트 선택 오류")
                    else:
                        print("화이팅")
                else:
                    name = input("이름을 입력하세요: ")
                    print(f"정답입니다! {z}였고, 시도 횟수는 {count}번입니다.")
                    ranking.append((f"{name},{count}횟수,{y}난이도 입니다"))
                    o = input("다시시작 (Y or N): ")
                    break

            if o == "N":
                break
            
        elif num == 2:
            print("랭킹 보기")
            ranking.sort(reverse = False)
            if len(ranking) >= 5:
                for i  in range(5):
                    print(f"{i+1}위 {ranking[i]}")
            if len(ranking) < 5:
                for i  in range((len(ranking))):
                    print(f"{i+1}위 {ranking[i]}")

            break
        elif num == 3:
            print("도움말")
            도움말_모드_num = int(input("도움말 모드? (1/2/3): "))
            if 도움말_모드_num == 1:
                print("게임 설명")
                print("업앤다운 게임 설명")
            elif 도움말_모드_num == 2:
                print("난이도 설명")
                난이도_num = int(input("난이도 모드? (1/2/3): "))
                if 난이도_num == 1:
                    print("쉬운 난이도")
                elif 난이도_num == 2:
                    print("중간 난이도")
                elif 난이도_num == 3:
                    print("어려운 난이도")
                else:
                    print("오류")
                    break
            elif 도움말_모드_num == 3:
                print("힌트설명")
                힌트설명_num = int(input("힌트설명? (1 or 2): "))
                if 힌트설명_num == 1:
                    print("각자리수의 합 10이하 판단")
                if 힌트설명_num == 2:
                    print("짝수 홀수 판단")
            else:
                print("오류")
            break

        elif num == 4:
            print("관리자모드")
            관리자_모드_num = int(input("관리자 모드? (1 or 2): "))
            if 관리자_모드_num == 1:
                del ranking
                print("랭킹초기화")
                break
            elif 관리자_모드_num == 2:
                print("임의 기능")
                break
            break
        elif num == 5:
            print("종료하겠습니다.")
            break

        else:
            print("오류")
            break
    if num == 5:
        break