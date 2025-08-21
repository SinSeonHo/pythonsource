# word.txt 파일을 읽어서 단어문제 출제하기
# word.txt 읽어와서 리스트에 담아서 출력하기

# word.py 가 실행되고 있는 경로 가져오기
import os
import random
import time
import sqlite3
from datetime import datetime

#  C:\SOURCE\pythonsource
print("현재경로 ", os.getcwd())

conn = sqlite3.connect("./basic/test.db", isolation_level=None)

wordlist = []
correct_answer = 0
with open("./basic/data/word.txt", "r") as f:
    for w in f:
        wordlist.append(w.strip())

# print("\n".join(wordlist))
# print(wordlist)

# 5문제 출제 :
# 리스트 랜덤으로 섞기
# for quiz in range(0, 5):
n = 1

input("게임을 시작합니다!! 엔터 입력")
start = time.time()  # 시작시간

while n <= 5:
    # 임의로 하나 추출
    q = random.choice(wordlist)
    print(f"* Question {n}")
    print(q)
    # user 는 문제를 타이핑 치기
    answer = input("정답입력 : ")
    # 문제와 user 가 입력한 값이 일치하는지 확인
    if q.strip() == answer.strip():
        # 정답 개수 count 처리
        correct_answer += 1
        print("정답!!\n")
    else:
        correct_answer += 0
        print("오답!!\n")
    n += 1

end = time.time()  # 종료시간
et = format(end - start, ".3f")
print(f"총 소요시간 : {et}, 정답개수 : {correct_answer}")

# 정답 개수가 3개 이상이면 합격 / 그렇지않으면 불합격
if correct_answer >= 3:
    print("합격")
else:
    print("불합격")

# DB저장
# records 테이블 생성 - 정답개수(integer), 기록(et), regdate
cursor = conn.cursor()

sql = "create table if not exists records(correct_answer integer, record text, regdate text)"
cursor.execute(sql)

sql = "insert into records(correct_answer, record, regdate) values(?, ?, ?)"

now = datetime.now()
# 날짜 원하는 포맷으로 변경
nowDateTime = now.strftime("%Y-%m-%d %H:%M:%S")

cursor.execute(sql, (correct_answer, et, nowDateTime))

conn.close()
