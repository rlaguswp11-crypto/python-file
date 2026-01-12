import random
an=[]
while len(an) < 4:
    a = random.randint(1, 9)
    if a not in an:
        an.append(a)
print(an)
result = 0
for i in range (0, 4):
    result += an[i] * (10 ** (3 - i))
print(result)
    

while True:
    num = int(input("숫자를 넣어주세요: "))