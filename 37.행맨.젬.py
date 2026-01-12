import random
import os
import time

filename = "ranking_note"

if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        pass

ranking = []
if os.path.exists(filename):
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                ranking.append(line)

WORDS = {
    "과일": ["apple", "pear", "banana", "orange", "grape", "strawberry", "pineapple"],
    "동물": ["cat", "dog", "tiger", "lion", "elephant", "hippopotamus", "crocodile"],
    "IT용어": ["pip", "python", "java", "linux", "database", "programming", "interface"]}

def game():
    while True:  # 1. 게임 전체를 무한 반복하는 루프 (y 누르면 여기로 돌아옴)
        print("\n" + "="*20)
        print("게임 시작")
        time.sleep(1)
        print(3)
        time.sleep(1)
        print(2)
        time.sleep(1)
        print(1)

        # 하트 개수 설정
        heart = 0
        while True:
            try:
                heart = int(input("하트 개수: "))
                if heart > 0: 
                    start_heart = heart # 랭킹 저장용 시작 하트 기록
                    break
                else: print("하트는 1개 이상이어야 합니다.")
            except: print("숫자를 입력하세요")

        # 카테고리 선택
        y = None
        while True:
            try:
                카테고리_선택 = int(input("카테고리 선택 (1.과일/2.동물/3.IT용어): "))
                y = 카테고리_설정(카테고리_선택)
                if y: break
                else: print("1, 2, 3 중에서 선택하세요")
            except: print("숫자를 입력하세요")

        word_list = WORDS[y]

        # 난이도 선택
        z = None
        while True:
            try:    
                난이도_선택 = int(input("난이도 선택 (1/2/3): "))
                z = 난이도_설정(난이도_선택, word_list)
                if z: break
                else: print("해당 난이도에 단어가 없습니다. 다시 선택하세요.")
            except: print("숫자를 입력하세요")
                
        word = random.choice(z)
        guessed = []
        display = ["_"] * len(word)
        count = 0
        
        # 실제 게임 플레이 루프 (알파벳 맞히기)
        while heart > 0:
            print(f"\n[단어] {' '.join(display)}")
            print(f"[남은 목숨] {heart}")
            print(f"[시도한 글자] {', '.join(guessed)}")
            
            n = input("글자 입력(1개) : ").lower()

            if not ('a' <= n <= 'z') or len(n) != 1:
                print("알파벳 한 글자만 입력해 주세요.")
                continue
            if n in guessed:
                print(f"이미 '{n}'을(를) 입력했습니다! 목숨은 깎이지 않습니다.")
                continue
            
            guessed.append(n)
            count += 1
            
            if n in word:
                print("맞았습니다")
                for i in range(len(word)):
                    if word[i] == n:
                        display[i] = n
            else:
                print("틀렸습니다")
                heart -= 1
            
            # 모든 글자를 맞췄을 때
            if "_" not in display:
                print(f"\n정답은 [ {word} ]였으며, 총 {count}번 시도했습니다.")
                name = input("이름을 입력하세요: ")
                ranking.append(f"{name},{count}횟수,{난이도_선택}난이도,{start_heart}시작하트 입니다")
                ranking_save()
                break # 플레이 루프 탈출 -> 다시 시작 물어보는 곳으로 이동

        # 목숨이 다했을 때
        if heart <= 0:
            print(f"\n실패... 정답은 [ {word} ]였습니다.")

        # 2. 게임 한 판이 완전히 끝난 후 물어봄
        o = input("\n다시 시작하시겠습니까? (y / n): ").lower()
        if o == 'y':
            continue # 다시 위로 올라가서 하트 개수 설정부터 시작
        else:
            print("메뉴로 돌아갑니다.")
            break # game() 함수 종료 -> main() 메뉴로 돌아감

def 카테고리_설정(카테고리_선택):
    if 카테고리_선택 == 1: return "과일"
    elif 카테고리_선택 == 2: return "동물"
    elif 카테고리_선택 == 3: return "IT용어"
    else: return
    
def 난이도_설정(난이도_선택, word_list):
    if 난이도_선택 == 1: return [w for w in word_list if 3 <= len(w) <= 4]
    elif 난이도_선택 == 2: return [w for w in word_list if 3 <= len(w) <= 6]
    elif 난이도_선택 == 3: return [w for w in word_list if len(w) >= 7]
    else: return

def ranking_list():
    print("\n--- 랭킹 보기 ---")
    if not ranking:
        print("등록된 랭킹이 없습니다.")
        return
    # 시도 횟수 순으로 정렬
    sorted_ranking = sorted(ranking, key=lambda x: int(x.split(":")[1]))
    limit = min(len(sorted_ranking), 5)
    for i in range(limit):
        r_name, r_score = sorted_ranking[i].split(":")
        print(f"{i+1}위 {r_name} ({r_score}회)")

def help():
    print("도움말")
    try:
        도움말_모드_num = int(input("도움말 모드? (1.게임설명/2.카테고리/3.난이도설명): "))
        if 도움말_모드_num == 1:
            print("게임 설명\n행맨다운 게임 설명")
        elif 도움말_모드_num == 2:
            print("카데고리 설명\n카테고리 게임 설명")
        elif 도움말_모드_num == 3:
            난이도_num = int(input("난이도 모드? (1/2/3): "))
            난이도(난이도_num)
    except ValueError:
        print("숫자를 입력해야 합니다.")

def 난이도(난이도_num):
    print("난이도")
    if 난이도_num == 1: print("쉬운 난이도")
    elif 난이도_num == 2: print("중간 난이도")
    elif 난이도_num == 3: print("어려운 난이도")

def 관리자():
    print("관리자모드")
    pw = input("비밀번호를 입력하세요: ")
    if pw == "1234":
        try:
            관리자_모드_num = int(input("관리자 모드? (1.랭킹초기화 or 2.임의 기능): "))
            if 관리자_모드_num == 1:
                ranking.clear()
                if os.path.exists(filename):
                    os.remove(filename)
                    print("파일 삭제 완료:", filename)
                print("랭킹초기화")
        except ValueError:
            print("숫자를 입력해야 합니다.")
    else:
        print("비밀번호가 틀렸습니다.")

def end():
    print("종료하겠습니다.")

def ranking_save():
    with open(filename, "w", encoding="utf-8") as f:
        for r in ranking:
            f.write(str(r) + "\n")

def main():
    while True:
        try:
            num = int(input("\n게임을 시작하시겠습니까? (1.게임시작/2.랭킹보기/3.도움말/4.관리자모드/5.게임종료): "))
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

main()