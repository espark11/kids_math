import pandas as pd
import numpy as np
import time
from datetime import datetime
import os

# 곱셈 문제 풀이
#

N = 10  # 문제 개수
save_directory = "./RESULTS/"  # 로그 파일 저장 위치
qtype = [21, 21, 22, 31, 32]  # 자릿수

MS = [
    [11, 100],
    [11, 100],
    [11, 100],
    [101, 999],
    [101, 999],
]  # 곱해지는 수의 범위 : 시작, 끝
NS = [[2, 10], [2, 10], [11, 100], [2, 10], [11, 100]]  # 곱하는 수의 범위 : 시작, 끝

menus = [
    "1: 두 자리 x 한 자리",
    "2: 두 자리 x 두 자리",
    "3: 세 자리 x 한 자리",
    "4: 세 자리 x 두 자리",
]

print("*" * 33)
print("문제종류")

for menu in menus:
    print(menu)

while True:
    try:
        QTYPE_input = input("문제 종류 고르기 : ")
        QTYPE = int(QTYPE_input)
        break

    except ValueError:
        print("숫자를 입력하기")

print(f"\n선택: {menus[QTYPE-1]}")

ms = np.random.randint(MS[QTYPE][0], MS[QTYPE][1], size=N)
ns = np.random.randint(NS[QTYPE][0], NS[QTYPE][1], size=N)
solutions = ms * ns

answer = []
s_time = []
result = []
ox = ["X", "O"]

print("\n")

for i in range(N):
    current_time = time.time()
    print(f"[{i+1}번 문제]")

    while True:
        try:
            ans_input = input(f"{ms[i]} x {ns[i]} = ")
            ans = int(ans_input)
            break

        except ValueError:
            print("숫자를 입력하기")

    solve_time = time.time() - current_time
    sol = int(ans)
    answer.append(sol)
    res = 1 if (sol == solutions[i]) else 0
    result.append(res)
    s_time.append(solve_time)
    print(f"{ox[res]}, 정답: {solutions[i]}\n\n")


print(f"정답/문제수 : {sum(result)}/{N}")
print("*" * 33)
print("틀린 문제:")
for i, r in enumerate(result):
    if r < 1:
        print(f"{ms[i]} x {ns[i]} = {solutions[i]}, 입력한 답: {answer[i]}")


df = pd.DataFrame(
    data=np.vstack((ms, ns, answer, solutions, result)).transpose(),
    columns=["m", "n", "answer", "solution", "point"],
)

df["dtime"] = s_time  # 얘만 따로 해야 앞의 것들을 정수로 걍 받는다.
df["QTYPE"] = int(qtype[QTYPE])
avg_time = df[df["point"] > 0]["dtime"].mean()

if avg_time > 0:
    print(f"\n정답 맞춘 문제 푸는 데 걸린 평균 시간: {avg_time:.1f}  초")

today = datetime.now()
df["Date"] = today.strftime("%Y%m%d")
df["Time"] = today.strftime("%H%M")

filename = today.strftime("%Y%m%d%H%M%S") + "_" + str(QTYPE) + ".csv"
df.to_csv(save_directory + filename, index=False)

RESULT_FILENAME = (
    save_directory + "Results_Math.csv"
)  # 현재까지의 결과를 모두 정리하는 파일

if os.path.exists(RESULT_FILENAME):
    rdf = pd.read_csv(RESULT_FILENAME, index_col=False)
    acc_df = pd.concat([df, rdf])
    acc_df.to_csv(RESULT_FILENAME, index=False)

else:
    df.to_csv(RESULT_FILENAME, index=False)  # 이번 결과만 정리하는 파일
